"""Domain: pitch transposition arithmetic (pure functions, no I/O).

A pitch is (step, alter, octave) with step in CDEFGAB. A transposition
interval is (diatonic_steps, semitones): the letter name moves by
diatonic_steps staff positions, the sounding pitch by semitones.
Spelling is therefore exact — the written letter is derived from the
interval, never guessed enharmonically from a pitch class.

Transposing instruments declare their transposition the way MusicXML
does, with a <transpose> triple (diatonic, chromatic, octave-change):
the values that must be ADDED to a written pitch to obtain the concert
(sounding) pitch. The concert->written interval is the negation, with
the octave-change folded in:

    steps     = -(diatonic + 7 * octave_change)
    semitones = -(chromatic + 12 * octave_change)

These are exactly the DCT triples used by the v2 demo's arrangement
panel (docs/app.js, writtenFromConcert: S(-1,-2,0), A(-5,-9,0),
T(-1,-2,-1), B(-5,-9,-1)); its four worked examples
(G4->A4, E4->C#5, C4->D5, G3->E5) are pinned by tests/test_arrange.py.
"""

from __future__ import annotations

STEPS = ["C", "D", "E", "F", "G", "A", "B"]
STEP_INDEX = {s: i for i, s in enumerate(STEPS)}
NATURAL = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}

ACCIDENTAL_BY_ALTER = {
    -2: "flat-flat", -1: "flat", 0: "natural", 1: "sharp", 2: "double-sharp",
}

_SHARP_ORDER = "FCGDAEB"   # steps sharpened, in order, as fifths rises
_FLAT_ORDER = "BEADGCF"    # steps flattened, in order, as fifths falls


def pitch_to_midi(step: str, alter: int, octave: int) -> int:
    return (octave + 1) * 12 + NATURAL[step] + alter


def pitch_label(step: str, alter: int, octave: int) -> str:
    """ASCII label, e.g. 'C#5', 'Bb3' (matches the demo's pitchLabel)."""
    acc = "#" * alter if alter > 0 else "b" * (-alter) if alter < 0 else ""
    return f"{step}{acc}{octave}"


def _position(step: str, octave: int) -> int:
    """Diatonic staff position: consecutive integers over letter names."""
    return octave * 7 + STEP_INDEX[step]


def transpose_pitch(step: str, alter: int, octave: int,
                    diatonic_steps: int, semitones: int) -> tuple[str, int, int]:
    """Transpose one pitch by an interval, with exact respelling.

    The target letter comes from the diatonic component; the alter is
    whatever the chromatic component then requires. Raises ValueError
    when no spelling with |alter| <= 2 exists (the caller reports the
    note as unplaceable instead of guessing).
    """
    new_midi = pitch_to_midi(step, alter, octave) + semitones
    pos = _position(step, octave) + diatonic_steps
    new_step = STEPS[pos % 7]
    base_octave = pos // 7
    for cand_octave in (base_octave, base_octave + 1, base_octave - 1):
        cand_alter = new_midi - pitch_to_midi(new_step, 0, cand_octave)
        if -2 <= cand_alter <= 2:
            return (new_step, cand_alter, cand_octave)
    raise ValueError(
        f"no spelling with |alter| <= 2 for {pitch_label(step, alter, octave)} "
        f"transposed by ({diatonic_steps}, {semitones})")


def interval_from_dct(diatonic: int, chromatic: int, octave_change: int) -> tuple[int, int]:
    """MusicXML <transpose> triple -> concert->written interval."""
    return (-(diatonic + 7 * octave_change), -(chromatic + 12 * octave_change))


def fifths_delta(diatonic_steps: int, semitones: int) -> int:
    """Change in key-signature fifths for a transposition interval.

    Any interval decomposes as a perfect fifths + b octaves, with
    fifth = (4 steps, 7 semitones) and octave = (7 steps, 12
    semitones); solving for a gives a = 7*semitones - 12*steps.
    """
    return 7 * semitones - 12 * diatonic_steps


def transpose_fifths(fifths: int, diatonic_steps: int, semitones: int) -> int:
    return fifths + fifths_delta(diatonic_steps, semitones)


def key_signature_alter(step: str, fifths: int) -> int:
    """Alter a key signature of `fifths` imposes on `step` (all octaves)."""
    if fifths > 0:
        return 1 if step in _SHARP_ORDER[:fifths] else 0
    if fifths < 0:
        return -1 if step in _FLAT_ORDER[:-fifths] else 0
    return 0
