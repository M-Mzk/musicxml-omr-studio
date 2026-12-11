"""Domain: instrument specifications and arrangement targets (data).

Transpositions are the DCT triples of the project dossiers, stored in
MusicXML <transpose> form (diatonic, chromatic, octave-change): what is
added to a written pitch to get the concert pitch. Ranges are WRITTEN
pitches (what the player reads), standard range with altissimo
excluded. The saxophone family's written range is uniform across
soprano/alto/tenor — that uniformity is a real property of saxophone
notation, not a shortcut. The baritone's low A3 assumes the low-A key
fitted to most modern baritones; it is data, and ARR-001 reports it.

Ranges are validation data only: a note outside the range is FLAGGED
as an issue for a human arranger. Nothing here ever licenses an
automatic octave shift.
"""

from __future__ import annotations

INSTRUMENTS = {
    "soprano-saxophone": {
        "id": "soprano-saxophone",
        "name": "Soprano Saxophone",
        "abbreviation": "S. Sx.",
        "dct": {"diatonic": -1, "chromatic": -2, "octave_change": 0},
        "clef": {"sign": "G", "line": 2},
        "written_range": {"low": ("B", -1, 3), "high": ("F", 0, 6)},
        "midi_program": 64,  # General MIDI: soprano sax
    },
    "alto-saxophone": {
        "id": "alto-saxophone",
        "name": "Alto Saxophone",
        "abbreviation": "A. Sx.",
        "dct": {"diatonic": -5, "chromatic": -9, "octave_change": 0},
        "clef": {"sign": "G", "line": 2},
        "written_range": {"low": ("B", -1, 3), "high": ("F", 0, 6)},
        "midi_program": 65,  # General MIDI: alto sax
    },
    "tenor-saxophone": {
        "id": "tenor-saxophone",
        "name": "Tenor Saxophone",
        "abbreviation": "T. Sx.",
        "dct": {"diatonic": -1, "chromatic": -2, "octave_change": -1},
        "clef": {"sign": "G", "line": 2},
        "written_range": {"low": ("B", -1, 3), "high": ("F", 0, 6)},
        "midi_program": 66,  # General MIDI: tenor sax
    },
    "baritone-saxophone": {
        "id": "baritone-saxophone",
        "name": "Baritone Saxophone",
        "abbreviation": "B. Sx.",
        "dct": {"diatonic": -5, "chromatic": -9, "octave_change": -1},
        "clef": {"sign": "G", "line": 2},
        "written_range": {"low": ("A", 0, 3), "high": ("F", 0, 6)},
        "range_note": "low A3 assumes a low-A key (standard on modern baritones)",
        "midi_program": 67,  # General MIDI: baritone sax
    },
}

# Arrangement targets. Each slot names the instrument and the source
# part names it prefers; resolution falls back to score order, so a
# 4-part score maps positionally (Vn1, Vn2, Va, Vc for the defaults).
TARGETS = {
    "sax-quartet": {
        "label": "Saxophone Quartet (SATB)",
        "parts": [
            {"instrument": "soprano-saxophone",
             "source_names": ["Violin 1", "Violin I", "Soprano"]},
            {"instrument": "alto-saxophone",
             "source_names": ["Violin 2", "Violin II", "Alto"]},
            {"instrument": "tenor-saxophone",
             "source_names": ["Viola", "Tenor"]},
            {"instrument": "baritone-saxophone",
             "source_names": ["Violoncello", "Cello", "Baritone", "Bass"]},
        ],
    },
}


def resolve_mapping(source_names: list[str], target: dict) -> list[dict]:
    """Resolve target slots to instrument specs, one per source part.

    Returns a list parallel to `source_names`. Each slot first claims
    an unused source part whose name it lists; remaining slots take
    the remaining source parts in score order. Raises ValueError when
    the part counts differ (a quartet target needs a 4-part source).
    """
    slots = target["parts"]
    if len(slots) != len(source_names):
        raise ValueError(
            f"target has {len(slots)} parts but the source score has "
            f"{len(source_names)}; no default mapping exists")
    assigned: list[dict | None] = [None] * len(source_names)
    used: set[int] = set()
    for slot in slots:
        for idx, name in enumerate(source_names):
            if idx not in used and name in slot["source_names"]:
                assigned[idx] = INSTRUMENTS[slot["instrument"]]
                used.add(idx)
                break
    remaining = [INSTRUMENTS[s["instrument"]] for s in slots
                 if INSTRUMENTS[s["instrument"]] not in assigned]
    for idx in range(len(source_names)):
        if assigned[idx] is None:
            assigned[idx] = remaining.pop(0)
    return assigned  # type: ignore[return-value]
