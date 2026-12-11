"""Application service: constraint-based correction (NOT approval flow).

Method — Type-Anchored Duration Repair (TADR). See
experiments/EXP-001 report and docs/ARCHITECTURE.md for the full
Mission/Solution/Evaluation statement.

Two channels inside every MusicXML file describe the same rhythm:
  (a) the numeric channel: <duration> integers over <divisions>;
  (b) the notational channel: <type> + <dot/> (what the glyph looks like).
OMR engines estimate both from the image, and they can disagree.
A third, global constraint binds them: for each staff/voice, a
measure's total duration must equal the time signature exactly
(exact Fraction arithmetic).

TADR repairs a voice-measure only when ALL of the following hold:
  1. its current fill != expected fill (constraint violated);
  2. it contains notes whose numeric duration != type-implied duration
     (the two channels disagree — these are the only repair candidates);
  3. setting the candidates' durations to their type-implied values
     (all of them, or exactly one of them) makes the fill EXACTLY equal
     to the expected fill.
Otherwise it changes nothing and reports the measure as unresolved.

It never invents notes or rests (DR-007), never changes a pitch,
never touches tie/slur endpoints, and writes to a NEW file: the raw
OMR output stays immutable. Every change is logged with provenance
(rule, location, before/after, the constraint it satisfies).
"""

from __future__ import annotations

import xml.etree.ElementTree as ET
from fractions import Fraction
from pathlib import Path

from ..adapters.musicxml_source import child_text as _text, parse_score
from ..domain.issues import frac_str
from ..domain.rules import _TYPE_QUARTERS


def _type_implied_quarters(note) -> Fraction | None:
    ntype = _text(note, "type")
    if ntype not in _TYPE_QUARTERS:
        return None
    dots = len(note.findall("dot"))
    factor = sum(Fraction(1, 2 ** i) for i in range(dots + 1))
    return _TYPE_QUARTERS[ntype] * factor


def correct_tree(root: ET.Element) -> dict:
    changes: list[dict] = []
    unresolved: list[dict] = []

    for part in root.findall("part"):
        part_id = part.get("id") or "P?"
        divisions = None
        time_sig = None
        for m_idx, measure in enumerate(part.findall("measure"), start=1):
            mnum = measure.get("number") or str(m_idx)
            attrs = measure.find("attributes")
            if attrs is not None:
                if attrs.find("divisions") is not None:
                    divisions = int(_text(attrs, "divisions"))
                t = attrs.find("time")
                if t is not None:
                    time_sig = (int(_text(t, "beats", "0")), int(_text(t, "beat-type", "0")))
            if not divisions or not time_sig or not time_sig[1]:
                continue
            expected = Fraction(time_sig[0] * 4, time_sig[1])

            # Group sounding slots by (staff, voice), mirroring the
            # analyzer's cursor model: chord notes share the onset and
            # do not advance the cursor; grace notes have no duration.
            groups: dict[tuple, list[dict]] = {}
            cursors: dict[tuple, Fraction] = {}
            last_onset: dict[tuple, Fraction] = {}
            for note in measure.findall("note"):
                if note.find("grace") is not None:
                    continue
                staff = _text(note, "staff", "1")
                voice = _text(note, "voice", "1")
                key = (staff, voice)
                is_chord = note.find("chord") is not None
                raw = _text(note, "duration")
                if raw is None:
                    continue
                dur = Fraction(int(raw), divisions)
                onset = last_onset.get(key, Fraction(0)) if is_chord else cursors.get(key, Fraction(0))
                if not is_chord:
                    cursors[key] = onset + dur
                    last_onset[key] = onset
                groups.setdefault(key, []).append(
                    {"el": note, "dur": dur, "onset": onset, "is_chord": is_chord})

            for (staff, voice), slots in sorted(groups.items()):
                fill = max((s["onset"] + s["dur"]) for s in slots) if slots else Fraction(0)
                # Advance-by amounts: non-chord slots in order.
                seq = [s for s in slots if not s["is_chord"]]
                fill_seq = sum(s["dur"] for s in seq)
                fill = max(fill, fill_seq) if slots else fill
                if fill == expected:
                    continue
                candidates = []
                for s in slots:
                    implied = _type_implied_quarters(s["el"])
                    if implied is not None and implied != s["dur"]:
                        candidates.append((s, implied))
                if not candidates:
                    unresolved.append({"part": part_id, "measure": mnum, "staff": staff,
                                       "voice": voice, "fill": frac_str(fill),
                                       "expected": frac_str(expected),
                                       "reason": "fill violated but no type/duration disagreement"})
                    continue

                def fill_with(fixes: dict) -> Fraction:
                    total = Fraction(0)
                    onset = Fraction(0)
                    end = Fraction(0)
                    for s in slots:
                        d = fixes.get(id(s["el"]), s["dur"])
                        if not s["is_chord"]:
                            onset = total
                            total += d
                        end = max(end, onset + d)
                    return max(end, total)

                fix_sets = []
                all_fix = {id(s["el"]): imp for s, imp in candidates}
                if fill_with(all_fix) == expected:
                    fix_sets = [all_fix]
                else:
                    for s, imp in candidates:
                        single = {id(s["el"]): imp}
                        if fill_with(single) == expected:
                            fix_sets = [single]
                            break
                if not fix_sets:
                    unresolved.append({"part": part_id, "measure": mnum, "staff": staff,
                                       "voice": voice, "fill": frac_str(fill),
                                       "expected": frac_str(expected),
                                       "reason": "type-anchored fixes do not restore exact fill"})
                    continue
                fixes = fix_sets[0]
                for s, implied in candidates:
                    if id(s["el"]) not in fixes:
                        continue
                    new_int = implied * divisions
                    if new_int.denominator != 1:
                        continue
                    dur_el = s["el"].find("duration")
                    before = dur_el.text
                    dur_el.text = str(new_int.numerator)
                    changes.append({
                        "rule": "type_anchored_duration_repair",
                        "part": part_id, "measure": mnum, "staff": staff, "voice": voice,
                        "onset": frac_str(s["onset"]),
                        "type": _text(s["el"], "type"),
                        "duration_before": before, "duration_after": str(new_int.numerator),
                        "divisions": divisions,
                        "constraint": f"measure fill restored to exactly {frac_str(expected)} quarters",
                    })
    return {"method": "TADR (type-anchored duration repair)",
            "changes": changes, "change_count": len(changes), "unresolved": unresolved}


def correct_file(in_path, out_path) -> dict:
    data = Path(in_path).read_bytes()
    root = parse_score(data)
    report = correct_tree(root)
    tree = ET.ElementTree(root)
    tree.write(out_path, encoding="UTF-8", xml_declaration=True)
    report["input"] = Path(in_path).name
    report["output"] = Path(out_path).name
    return report
