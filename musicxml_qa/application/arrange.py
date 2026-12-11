"""Application service: mechanical arrangement (Phase 2 derivative).

This is the arrangement branch of the project, kept strictly separate
from restoration: the input score (the canonical/restoration file) is
NEVER modified — arrange_file refuses to write over its input, and the
output is a new, clearly-labelled derivative file.

What "arrangement" means here, honestly: a mechanical transposition
mapping. Each source part is assigned to a target instrument; every
pitch is transposed by the instrument's declared DCT transposition
with exact respelling (domain.transpose), the key signature is
transposed by the same interval, the clef is replaced by the
instrument's written clef, a MusicXML <transpose> element is written,
and displayed accidentals are recomputed against the new key. Ties,
slurs, durations, dynamics and articulations are carried over
unchanged (a tie's endpoints transpose together, so ties stay valid).

What it is NOT: artistic arranging. There is no re-voicing, no
idiomatic rewriting, no octave displacement. Every written pitch is
validated against the instrument's written range (domain.instruments);
a note outside the range is reported as a two-axis issue
(arrange_out_of_range, RED/MANUAL) for a human arranger — it is never
silently octave-shifted, and a pitch that cannot be spelled at all is
reported (arrange_unplaceable_pitch) and left at its concert pitch.
"""

from __future__ import annotations

import xml.etree.ElementTree as ET
from fractions import Fraction
from pathlib import Path

from ..adapters.musicxml_source import child_text as _text, parse_score
from ..domain.instruments import TARGETS, resolve_mapping
from ..domain.issues import make_issue
from ..domain.transpose import (
    ACCIDENTAL_BY_ALTER,
    interval_from_dct,
    key_signature_alter,
    pitch_label,
    pitch_to_midi,
    transpose_fifths,
    transpose_pitch,
)

# <note> children that must come AFTER <accidental> (MusicXML order).
_AFTER_ACCIDENTAL = ("stem", "notehead", "staff", "beam", "notations", "lyric")


def _set_text(parent: ET.Element, tag: str, value: str) -> ET.Element:
    el = parent.find(tag)
    if el is None:
        el = ET.SubElement(parent, tag)
    el.text = value
    return el


def _set_pitch(pitch_el: ET.Element, step: str, alter: int, octave: int) -> None:
    """Rewrite a <pitch> keeping MusicXML child order step/alter/octave."""
    _set_text(pitch_el, "step", step)
    alter_el = pitch_el.find("alter")
    if alter == 0:
        if alter_el is not None:
            pitch_el.remove(alter_el)
    else:
        if alter_el is None:
            alter_el = ET.Element("alter")
            step_el = pitch_el.find("step")
            pitch_el.insert(list(pitch_el).index(step_el) + 1, alter_el)
        alter_el.text = str(alter)
    _set_text(pitch_el, "octave", str(octave))


def _insert_accidental(note: ET.Element, alter: int) -> None:
    acc = ET.Element("accidental")
    acc.text = ACCIDENTAL_BY_ALTER[alter]
    for idx, child in enumerate(note):
        if child.tag in _AFTER_ACCIDENTAL:
            note.insert(idx, acc)
            return
    note.append(acc)


def _has_tie_stop(note: ET.Element) -> bool:
    if any(t.get("type") == "stop" for t in note.findall("tie")):
        return True
    notations = note.find("notations")
    return notations is not None and any(
        t.get("type") == "stop" for t in notations.findall("tied"))


def _rename_part(score_part: ET.Element, inst: dict) -> None:
    _set_text(score_part, "part-name", inst["name"])
    abbr = score_part.find("part-abbreviation")
    if abbr is None:
        abbr = ET.Element("part-abbreviation")
        name_el = score_part.find("part-name")
        score_part.insert(list(score_part).index(name_el) + 1, abbr)
    abbr.text = inst["abbreviation"]
    si = score_part.find("score-instrument")
    if si is not None:
        _set_text(si, "instrument-name", inst["name"])
    mi = score_part.find("midi-instrument")
    if mi is not None:
        _set_text(mi, "midi-program", str(inst["midi_program"]))


def _insert_transpose(attrs: ET.Element, inst: dict) -> None:
    for old in attrs.findall("transpose"):
        attrs.remove(old)
    tr = ET.Element("transpose")
    _set_text(tr, "diatonic", str(inst["dct"]["diatonic"]))
    _set_text(tr, "chromatic", str(inst["dct"]["chromatic"]))
    if inst["dct"]["octave_change"]:
        _set_text(tr, "octave-change", str(inst["dct"]["octave_change"]))
    clefs = [i for i, c in enumerate(attrs) if c.tag == "clef"]
    attrs.insert(clefs[-1] + 1 if clefs else len(attrs), tr)


def arrange_tree(root: ET.Element, target_name: str = "sax-quartet") -> dict:
    """Transform a parsed score tree in place into the target
    ensemble's written parts; return the arrangement report."""
    if target_name not in TARGETS:
        raise ValueError(f"unknown arrangement target: {target_name!r} "
                         f"(known: {', '.join(sorted(TARGETS))})")
    target = TARGETS[target_name]

    score_parts = {sp.get("id"): sp for sp in root.findall("./part-list/score-part")}
    parts = root.findall("part")
    source_names = [_text(score_parts[p.get("id")], "part-name", p.get("id"))
                    if p.get("id") in score_parts else p.get("id") for p in parts]
    mapping = resolve_mapping(source_names, target)

    issues: list[dict] = []
    mapping_report: list[dict] = []

    for part_idx, (part, inst) in enumerate(zip(parts, mapping)):
        part_id = part.get("id") or "P?"
        dct = inst["dct"]
        steps, semis = interval_from_dct(
            dct["diatonic"], dct["chromatic"], dct["octave_change"])
        low_midi = pitch_to_midi(*inst["written_range"]["low"])
        high_midi = pitch_to_midi(*inst["written_range"]["high"])

        sp = score_parts.get(part_id)
        if sp is not None:
            _rename_part(sp, inst)

        divisions = None
        cur_fifths: int | None = None        # written fifths in effect
        first_concert_fifths: int | None = None
        first_written_fifths: int | None = None
        transpose_done = False
        pitched = 0
        part_flags = 0

        for m_idx, measure in enumerate(part.findall("measure"), start=1):
            mnum = measure.get("number") or str(m_idx)
            cursors: dict[tuple, Fraction] = {}
            last_onset: dict[tuple, Fraction] = {}
            acc_state: dict[tuple, int] = {}   # (step, octave) -> alter in effect

            for child in measure:
                if child.tag == "attributes":
                    if child.find("divisions") is not None:
                        divisions = int(_text(child, "divisions"))
                    for key_el in child.findall("key"):
                        fifths_el = key_el.find("fifths")
                        if fifths_el is None or fifths_el.text is None:
                            continue
                        old_fifths = int(fifths_el.text)
                        new_fifths = transpose_fifths(old_fifths, steps, semis)
                        fifths_el.text = str(new_fifths)
                        cur_fifths = new_fifths
                        if first_concert_fifths is None:
                            first_concert_fifths, first_written_fifths = old_fifths, new_fifths
                        if not -7 <= new_fifths <= 7:
                            issues.append(make_issue(
                                "arrange_key_signature_out_of_range",
                                part_id, mnum, None, None, Fraction(0),
                                {"instrument": inst["id"], "concert_fifths": old_fifths,
                                 "written_fifths": new_fifths},
                                f"Transposed key signature for {inst['name']} has "
                                f"{new_fifths} fifths, outside the standard -7..7. "
                                "A human arranger must respell the key."))
                            part_flags += 1
                    for clef_el in child.findall("clef"):
                        _set_text(clef_el, "sign", inst["clef"]["sign"])
                        _set_text(clef_el, "line", str(inst["clef"]["line"]))
                        oc = clef_el.find("clef-octave-change")
                        if oc is not None:
                            clef_el.remove(oc)
                    for old in child.findall("transpose"):
                        child.remove(old)
                    if not transpose_done:
                        _insert_transpose(child, inst)
                        transpose_done = True
                    continue
                if child.tag == "backup":
                    dur = Fraction(int(_text(child, "duration", "0")), divisions) if divisions else Fraction(0)
                    for k in cursors:
                        cursors[k] = max(Fraction(0), cursors[k] - dur)
                    continue
                if child.tag == "forward":
                    dur = Fraction(int(_text(child, "duration", "0")), divisions) if divisions else Fraction(0)
                    key = (_text(child, "staff", "1"), _text(child, "voice", "1"))
                    cursors[key] = cursors.get(key, Fraction(0)) + dur
                    continue
                if child.tag != "note":
                    continue

                note = child
                staff = _text(note, "staff", "1")
                voice = _text(note, "voice", "1")
                key = (staff, voice)
                is_chord = note.find("chord") is not None
                is_grace = note.find("grace") is not None
                raw_dur = _text(note, "duration")
                dur = Fraction(int(raw_dur), divisions) if raw_dur and divisions else Fraction(0)
                onset = last_onset.get(key, Fraction(0)) if is_chord else cursors.get(key, Fraction(0))
                if not is_chord and not is_grace:
                    cursors[key] = onset + dur
                    last_onset[key] = onset

                pitch_el = note.find("pitch")
                if pitch_el is None:
                    continue
                pitched += 1
                old = (_text(pitch_el, "step"), int(_text(pitch_el, "alter", "0")),
                       int(_text(pitch_el, "octave")))
                # Displayed accidentals are recomputed below against the
                # new key; the source's are stripped whatever happens.
                for acc in note.findall("accidental"):
                    note.remove(acc)
                try:
                    new = transpose_pitch(*old, steps, semis)
                except ValueError:
                    issues.append(make_issue(
                        "arrange_unplaceable_pitch", part_id, mnum, staff, voice, onset,
                        {"instrument": inst["id"],
                         "concert_pitch": pitch_label(*old),
                         "interval": {"diatonic_steps": steps, "semitones": semis}},
                        f"Concert pitch {pitch_label(*old)} cannot be spelled for "
                        f"{inst['name']} with |alter| <= 2; left at concert pitch "
                        "for a human arranger."))
                    part_flags += 1
                    continue
                _set_pitch(pitch_el, *new)

                midi = pitch_to_midi(*new)
                if midi < low_midi or midi > high_midi:
                    direction = "below" if midi < low_midi else "above"
                    bound = inst["written_range"]["low"] if direction == "below" else inst["written_range"]["high"]
                    issues.append(make_issue(
                        "arrange_out_of_range", part_id, mnum, staff, voice, onset,
                        {"instrument": inst["id"],
                         "concert_pitch": pitch_label(*old),
                         "written_pitch": pitch_label(*new),
                         "direction": direction,
                         "range_low": pitch_label(*inst["written_range"]["low"]),
                         "range_high": pitch_label(*inst["written_range"]["high"]),
                         "semitones_outside": (low_midi - midi) if direction == "below" else (midi - high_midi)},
                        f"Written pitch {pitch_label(*new)} is {direction} the "
                        f"{inst['name']} written range "
                        f"{pitch_label(*inst['written_range']['low'])}-"
                        f"{pitch_label(*inst['written_range']['high'])} "
                        f"(limit {pitch_label(*bound)}). Not octave-shifted: "
                        "a human arranger must decide."))
                    part_flags += 1

                # Accidental respelling against the written key. A tie
                # continuation never re-displays an accidental, but its
                # alter still governs the rest of the measure.
                state_key = (new[0], new[2])
                if _has_tie_stop(note):
                    acc_state[state_key] = new[1]
                else:
                    effective = acc_state.get(
                        state_key,
                        key_signature_alter(new[0], cur_fifths if cur_fifths is not None else 0))
                    if new[1] != effective:
                        _insert_accidental(note, new[1])
                        acc_state[state_key] = new[1]

        mapping_report.append({
            "source_part": part_id,
            "source_name": source_names[part_idx],
            "instrument": inst["id"],
            "instrument_name": inst["name"],
            "dct": dict(dct),
            "interval": {"diatonic_steps": steps, "semitones": semis},
            "concert_key_fifths": first_concert_fifths,
            "written_key_fifths": first_written_fifths,
            "clef": dict(inst["clef"]),
            "written_range": {
                "low": pitch_label(*inst["written_range"]["low"]),
                "high": pitch_label(*inst["written_range"]["high"]),
            },
            "pitched_notes": pitched,
            "out_of_range": part_flags,
        })

    title_el = root.find("./work/work-title")
    if title_el is not None and title_el.text:
        title_el.text = f"{title_el.text} [arranged for {target['label']} — derivative]"

    return {
        "method": "mechanical transposition mapping (Phase 2 derivative branch)",
        "honesty": "This is mechanical transposition + range validation, "
                   "not artistic arranging: no re-voicing, no octave displacement.",
        "branch": "derivative — the canonical/restoration input file is never modified",
        "target": target_name,
        "target_label": target["label"],
        "mapping": mapping_report,
        "pitched_notes_total": sum(m["pitched_notes"] for m in mapping_report),
        "issues": issues,
        "issue_count": len(issues),
    }


def arrange_file(in_path, out_path, target_name: str = "sax-quartet") -> dict:
    """Arrange a MusicXML file into a NEW derivative file.

    Refuses to write over the input: the restoration/canonical file is
    not an arrangement scratchpad (dossier Phase 1 / Phase 2 split).
    """
    if Path(in_path).resolve() == Path(out_path).resolve():
        raise ValueError(
            "arrange writes a derivative file: --out must differ from the "
            "input (the canonical/restoration file is never overwritten)")
    root = parse_score(Path(in_path).read_bytes())
    report = arrange_tree(root, target_name)
    ET.ElementTree(root).write(out_path, encoding="UTF-8", xml_declaration=True)
    report["input"] = Path(in_path).name
    report["output"] = Path(out_path).name
    return report
