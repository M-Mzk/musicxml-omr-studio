"""Domain: pitched-note event extraction (pure functions).

An event is (part_index, measure_ordinal, onset, pitch, duration) with
onset/duration as exact Fractions in quarter-note units and pitch as
(step, alter, octave). Rests and grace notes are not events.
"""

from __future__ import annotations

import xml.etree.ElementTree as ET
from fractions import Fraction

from ..adapters.musicxml_source import child_text as _text


def _events_from_root(root: ET.Element) -> list[tuple]:
    events: list[tuple] = []
    for part_index, part in enumerate(root.findall("part")):
        divisions = None
        for m_ord, measure in enumerate(part.findall("measure"), start=1):
            attrs = measure.find("attributes")
            if attrs is not None and attrs.find("divisions") is not None:
                divisions = int(_text(attrs, "divisions"))
            cursors: dict[tuple, Fraction] = {}
            last_onset: dict[tuple, Fraction] = {}
            for child in measure:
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
                if note.find("grace") is not None or note.find("rest") is not None:
                    continue
                staff = _text(note, "staff", "1")
                voice = _text(note, "voice", "1")
                key = (staff, voice)
                is_chord = note.find("chord") is not None
                raw_dur = _text(note, "duration")
                dur = Fraction(int(raw_dur), divisions) if raw_dur and divisions else Fraction(0)
                onset = last_onset.get(key, Fraction(0)) if is_chord else cursors.get(key, Fraction(0))
                if not is_chord:
                    cursors[key] = onset + dur
                    last_onset[key] = onset
                pitch_el = note.find("pitch")
                if pitch_el is None:
                    continue
                pitch = (_text(pitch_el, "step"), int(_text(pitch_el, "alter", "0")),
                         int(_text(pitch_el, "octave")))
                events.append((part_index, m_ord, onset, pitch, dur))
    return events
