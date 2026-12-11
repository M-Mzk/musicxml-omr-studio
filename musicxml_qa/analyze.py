"""Stage 1 read-only MusicXML analysis.

Design notes (dossier §§5-8):
- Time is exact rational arithmetic: every onset / duration is a
  ``fractions.Fraction`` in quarter-note units. No float time axis.
- ``analyze`` is read-only: it produces an issue list and nothing else.
- Two independent axes are kept separate on every issue:
  ``review_priority`` (GREEN / AMBER / RED — how closely a human must
  look) and ``repair_mode`` (AUTO / APPROVAL / MANUAL / UNCLASSIFIED —
  how a fix, if any, would be made). They are never collapsed.
- The AUTO whitelist is EMPTY. No issue is ever assigned repair_mode
  AUTO by this Stage 1 tool. Known rules are classified APPROVAL
  (a concrete candidate fix exists but needs a human decision) or
  MANUAL (a human must supply the missing musical content — e.g. a
  measure-fill gap is never auto-filled with rests, DR-007).
  Anything unrecognised defaults to UNCLASSIFIED and is not hidden.
- Secure parsing: DOCTYPE / ENTITY declarations are rejected outright,
  so no external entity can ever be resolved.
"""

from __future__ import annotations

import hashlib
import json
import xml.etree.ElementTree as ET
from fractions import Fraction
from pathlib import Path

AUTO_WHITELIST: list[str] = []  # Stage 1/2 contract: empty by design.

_TYPE_QUARTERS = {
    "long": Fraction(16), "breve": Fraction(8), "whole": Fraction(4),
    "half": Fraction(2), "quarter": Fraction(1), "eighth": Fraction(1, 2),
    "16th": Fraction(1, 4), "32nd": Fraction(1, 8), "64th": Fraction(1, 16),
    "128th": Fraction(1, 32),
}

# Rule -> (review_priority, repair_mode). AUTO never appears here.
_RULE_CLASS = {
    "measure_fill_gap": ("RED", "MANUAL"),
    "measure_fill_overlap": ("RED", "MANUAL"),
    "dangling_tie": ("AMBER", "APPROVAL"),
    "tie_stop_without_start": ("AMBER", "APPROVAL"),
    "unclosed_slur": ("AMBER", "APPROVAL"),
    "slur_stop_without_start": ("AMBER", "APPROVAL"),
    "duration_type_mismatch": ("AMBER", "UNCLASSIFIED"),
    "missing_time_signature": ("RED", "UNCLASSIFIED"),
    "missing_key_signature": ("AMBER", "UNCLASSIFIED"),
    "missing_clef": ("AMBER", "UNCLASSIFIED"),
    "missing_divisions": ("RED", "UNCLASSIFIED"),
}


def _frac_str(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def parse_score(xml_bytes: bytes) -> ET.Element:
    """Parse MusicXML bytes, rejecting DTDs / entities (XXE-safe)."""
    head = xml_bytes[:8192].upper()
    if b"<!DOCTYPE" in head or b"<!ENTITY" in head:
        raise ValueError("DOCTYPE/ENTITY declarations are rejected (secure parsing policy)")
    root = ET.fromstring(xml_bytes)  # ElementTree does not fetch external entities.
    if root.tag not in ("score-partwise", "score-timewise"):
        raise ValueError(f"not a MusicXML score (root element: {root.tag!r})")
    if root.tag != "score-partwise":
        raise ValueError("only score-partwise MusicXML is supported in Stage 1")
    return root


def _text(el, path, default=None):
    node = el.find(path) if el is not None else None
    return node.text.strip() if node is not None and node.text else default


def _make_issue(rule, part_id, measure, staff, voice, onset, evidence, message):
    priority, mode = _RULE_CLASS.get(rule, ("AMBER", "UNCLASSIFIED"))
    location = {
        "part": part_id, "measure": measure, "staff": staff, "voice": voice,
        "onset": _frac_str(onset) if onset is not None else None,
    }
    raw = json.dumps({"rule": rule, "location": location, "evidence": evidence},
                     sort_keys=True, ensure_ascii=False)
    issue_id = "iss-" + hashlib.sha256(raw.encode("utf-8")).hexdigest()[:12]
    return {
        "id": issue_id, "rule": rule,
        "review_priority": priority, "repair_mode": mode,
        "location": location, "evidence": evidence, "message": message,
    }


def _pitch_key(note_el):
    pitch = note_el.find("pitch")
    if pitch is None:
        return None
    return (_text(pitch, "step"), _text(pitch, "octave"), _text(pitch, "alter", "0"))


def analyze_string(xml_text: str) -> dict:
    return _analyze_root(parse_score(xml_text.encode("utf-8")))


def analyze_file(path) -> dict:
    data = Path(path).read_bytes()
    result = _analyze_root(parse_score(data))
    result["source"] = Path(path).name
    return result


def _analyze_root(root: ET.Element) -> dict:
    issues: list[dict] = []
    part_names = {}
    for sp in root.findall("./part-list/score-part"):
        part_names[sp.get("id")] = _text(sp, "part-name", sp.get("id"))

    for part in root.findall("part"):
        part_id = part.get("id") or "P?"
        divisions = None
        time_sig: tuple[int, int] | None = None
        seen_key = seen_clef = False
        pending_ties: dict = {}   # pitch_key+(staff,voice) -> location dict
        open_slurs: dict = {}     # number -> location dict

        for m_idx, measure in enumerate(part.findall("measure"), start=1):
            mnum = measure.get("number") or str(m_idx)
            attrs = measure.find("attributes")
            if attrs is not None:
                if attrs.find("divisions") is not None:
                    divisions = int(_text(attrs, "divisions"))
                t = attrs.find("time")
                if t is not None:
                    time_sig = (int(_text(t, "beats", "0")), int(_text(t, "beat-type", "0")))
                if attrs.find("key") is not None:
                    seen_key = True
                if attrs.find("clef") is not None:
                    seen_clef = True

            if m_idx == 1:
                base = dict(part_id=part_id, measure=mnum, staff=None, voice=None, onset=Fraction(0))
                if time_sig is None:
                    issues.append(_make_issue("missing_time_signature", **base,
                        evidence={"expected": "time signature in first measure", "actual": None},
                        message="No time signature found for this part."))
                if not seen_key:
                    issues.append(_make_issue("missing_key_signature", **base,
                        evidence={"expected": "key signature in first measure", "actual": None},
                        message="No key signature found for this part."))
                if not seen_clef:
                    issues.append(_make_issue("missing_clef", **base,
                        evidence={"expected": "clef in first measure", "actual": None},
                        message="No clef found for this part."))

            cursors: dict[tuple, Fraction] = {}
            ends: dict[tuple, Fraction] = {}
            last_onset: dict[tuple, Fraction] = {}
            last_key = None

            def cursor_for(key):
                return cursors.setdefault(key, Fraction(0))

            for child in measure:
                if child.tag == "attributes":
                    continue
                if child.tag == "forward":
                    dur = Fraction(int(_text(child, "duration", "0")), divisions) if divisions else Fraction(0)
                    key = (_text(child, "staff", "1"), _text(child, "voice", "1"))
                    cur = cursor_for(key) + dur
                    cursors[key] = cur
                    ends[key] = max(ends.get(key, Fraction(0)), cur)
                    continue
                if child.tag == "backup":
                    dur = Fraction(int(_text(child, "duration", "0")), divisions) if divisions else Fraction(0)
                    if last_key is not None:
                        cursors[last_key] = max(Fraction(0), cursor_for(last_key) - dur)
                    continue
                if child.tag != "note":
                    continue

                note = child
                staff = _text(note, "staff", "1")
                voice = _text(note, "voice", "1")
                key = (staff, voice)
                is_chord = note.find("chord") is not None
                is_grace = note.find("grace") is not None
                is_rest = note.find("rest") is not None
                hidden = note.get("print-object") == "no"

                if divisions is None and not is_grace:
                    issues.append(_make_issue("missing_divisions", part_id, mnum, staff, voice,
                        Fraction(0), {"expected": "<divisions> before notes", "actual": None},
                        "Notes appear before any <divisions> declaration."))
                    divisions = 1  # avoid a cascade; the issue above is the report.

                raw_dur = _text(note, "duration")
                dur = Fraction(int(raw_dur), divisions) if raw_dur and not is_grace else Fraction(0)
                onset = last_onset.get(key, Fraction(0)) if is_chord else cursor_for(key)

                # duration vs notated type/dot consistency (exact rationals)
                ntype = _text(note, "type")
                if raw_dur and ntype in _TYPE_QUARTERS and not is_grace:
                    dots = len(note.findall("dot"))
                    factor = sum(Fraction(1, 2 ** i) for i in range(dots + 1))
                    expected_dur = _TYPE_QUARTERS[ntype] * factor
                    if dur != expected_dur:
                        issues.append(_make_issue("duration_type_mismatch", part_id, mnum, staff,
                            voice, onset,
                            {"duration_quarters": _frac_str(dur), "type": ntype, "dots": dots,
                             "expected_quarters": _frac_str(expected_dur)},
                            f"Duration { _frac_str(dur) } quarters does not match type "
                            f"'{ntype}' with {dots} dot(s) (expected {_frac_str(expected_dur)})."))

                if not is_chord:
                    cursors[key] = onset + dur
                    last_onset[key] = onset
                    ends[key] = max(ends.get(key, Fraction(0)), onset + dur)
                    last_key = key

                # ties: <tie> (playback) and <tied> (notation) — either counts.
                tie_types = [t.get("type") for t in note.findall("tie")]
                notations = note.find("notations")
                if notations is not None:
                    tie_types += [t.get("type") for t in notations.findall("tied")]
                    for slur in notations.findall("slur"):
                        num = slur.get("number", "1")
                        stype = slur.get("type")
                        loc = (part_id, mnum, staff, voice, onset)
                        if stype == "start":
                            open_slurs[num] = loc
                        elif stype == "stop":
                            if num in open_slurs:
                                del open_slurs[num]
                            else:
                                issues.append(_make_issue("slur_stop_without_start", *loc,
                                    {"slur_number": num},
                                    f"Slur stop (number {num}) has no matching start."))
                pkey = (_pitch_key(note), staff, voice)
                if "stop" in tie_types:
                    if pkey in pending_ties:
                        del pending_ties[pkey]
                    elif not is_rest:
                        issues.append(_make_issue("tie_stop_without_start", part_id, mnum, staff,
                            voice, onset, {"pitch": list(pkey[0]) if pkey[0] else None},
                            "Tie stop has no matching tie start on the same pitch."))
                if "start" in tie_types and not is_rest:
                    pending_ties[pkey] = (part_id, mnum, staff, voice, onset)

            # measure fill per staff/voice (exact); rests counted, never invented.
            if time_sig and time_sig[1]:
                expected = Fraction(time_sig[0] * 4, time_sig[1])
                for (staff, voice) in sorted(ends):
                    fill = ends[(staff, voice)]
                    if fill == expected:
                        continue
                    printed = sum(1 for n in measure.findall("note")
                                  if n.find("rest") is not None
                                  and _text(n, "staff", "1") == staff
                                  and _text(n, "voice", "1") == voice
                                  and n.get("print-object") != "no")
                    hidden_rests = sum(1 for n in measure.findall("note")
                                       if n.find("rest") is not None
                                       and _text(n, "staff", "1") == staff
                                       and _text(n, "voice", "1") == voice
                                       and n.get("print-object") == "no")
                    rule = "measure_fill_gap" if fill < expected else "measure_fill_overlap"
                    issues.append(_make_issue(rule, part_id, mnum, staff, voice, fill,
                        {"expected_fill": _frac_str(expected), "actual_fill": _frac_str(fill),
                         "difference": _frac_str(fill - expected),
                         "printed_rests": printed, "hidden_rests": hidden_rests},
                        f"Measure fill is {_frac_str(fill)} quarters, expected "
                        f"{_frac_str(expected)} ({'gap' if fill < expected else 'overlap'} of "
                        f"{_frac_str(abs(fill - expected))}). Printed rests: {printed}; "
                        f"hidden rests: {hidden_rests}. Not auto-filled (DR-007)."))

        for pkey, loc in sorted(pending_ties.items(), key=lambda kv: str(kv[1])):
            issues.append(_make_issue("dangling_tie", *loc,
                {"pitch": list(pkey[0]) if pkey[0] else None},
                "Tie start is never closed by a tie stop on the same pitch "
                "(dangling tie; possibly a boundary tie into an unprocessed range)."))
        for num, loc in sorted(open_slurs.items()):
            issues.append(_make_issue("unclosed_slur", *loc, {"slur_number": num},
                f"Slur start (number {num}) is never closed "
                "(dangling/boundary slur — endpoint is reported, never invented)."))

    order = {"RED": 0, "AMBER": 1, "GREEN": 2}
    issues.sort(key=lambda i: (order.get(i["review_priority"], 3),
                               str(i["location"]["part"]), int(str(i["location"]["measure"]).split()[0])
                               if str(i["location"]["measure"]).isdigit() else 0,
                               str(i["location"]["staff"]), str(i["location"]["voice"]),
                               str(i["location"]["onset"]), i["rule"], i["id"]))
    return {
        "tool": "musicxml_qa", "version": __import__("musicxml_qa").__version__,
        "stage": 1, "mode": "analyze (read-only)", "auto_whitelist": AUTO_WHITELIST,
        "parts": part_names, "issue_count": len(issues), "issues": issues,
    }


def render_json(result: dict) -> str:
    return json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
