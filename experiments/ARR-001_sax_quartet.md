# ARR-001 — Mechanical arrangement: Beethoven Op.18 No.1 (mm.1–8) for saxophone quartet

**Date:** 2026-12-11 · **Code:** `musicxml_qa/application/arrange.py` (+ `domain/transpose.py`, `domain/instruments.py`) · **Reproduce:** `python3 experiments/run_arr001.py` or `python -m musicxml_qa arrange data/exp001/reference_m1-8.musicxml --target sax-quartet --out <file>`

## What this is — and what it is not

This is the project's Phase 2 **derivative branch**: the EXP-001 reference
score (Beethoven, String Quartet No.1 Op.18 No.1, 1st movement, mm.1–8;
OpenScore, CC0) is mapped onto a saxophone quartet. The input file is the
restoration-side reference and is **never modified** — `arrange_file`
refuses to write over its input, and the output is a new file whose work
title is suffixed `[arranged for Saxophone Quartet (SATB) — derivative]`.

**Honesty statement:** this is *mechanical transposition mapping*, not
artistic arranging. There is no re-voicing, no idiomatic rewriting, no
octave displacement, no redistribution of material between parts. A human
arranger would do all of those; this tool does none of them, on purpose —
its job is the verifiable 90%: correct transposition, correct spelling,
correct key, and a complete list of the places where the mechanical result
needs a human decision.

## Method

Per source part, resolved by name (fallback: score order):

| Source part | Instrument | DCT (diatonic, chromatic, octave) | Concert→written interval | Key (concert F major, −1) | Written clef |
|---|---|---|---|---|---|
| Violin 1 (P1) | Soprano Saxophone | (−1, −2, 0) | major 2nd up | G major (+1) | treble |
| Violin 2 (P2) | Alto Saxophone | (−5, −9, 0) | major 6th up | D major (+2) | treble |
| Viola (P3) | Tenor Saxophone | (−1, −2, −1) | major 9th up | G major (+1) | treble (was alto clef) |
| Violoncello (P4) | Baritone Saxophone | (−5, −9, −1) | major 13th up | D major (+2) | treble (was bass clef) |

The DCT triples are the project dossiers' declared concert transpositions,
stored in MusicXML `<transpose>` form and written into the output as
`<transpose>` elements. Pitch respelling is exact interval arithmetic
(letter from the diatonic component, alter from the chromatic component) —
the same mapping as the v2 demo panel (`docs/app.js writtenFromConcert`),
whose four worked examples (Soprano G4→A4, Alto E4→C♯5, Tenor C4→D5,
Baritone G3→E5) are pinned as unit tests. Displayed accidentals are
recomputed from scratch against the written key (standard
measure-local accidental rules; tie continuations never re-display).
Ties, slurs, durations, dynamics and articulations are carried over
unchanged. Every written pitch is then validated against the instrument's
written range (saxophone family Bb3–F6, baritone low A3 with low-A key;
altissimo excluded). Out-of-range notes are **flagged, never shifted**.

## Results (measured, this run)

- 93 pitched notes transposed (Vn1 27, Vn2 22, Va 24, Vc 20) — the full
  event inventory of the reference; an end-to-end unit test proves every
  output event equals the source event with pitch replaced by its DCT
  transposition (part/measure/onset/duration identical).
- **Out-of-range flags: 0.** This excerpt sits comfortably inside all four
  written ranges (written spans: soprano D4–A5, alto A4–G5, tenor D4–E5,
  baritone G4–E5, against ranges of ≥ A3/Bb3–F6). The flagging path itself
  is covered by unit tests with synthetic extremes (violin E7 → soprano
  F♯7 flagged *above*; cello B1 → baritone G♯3 flagged *below* by 1
  semitone), where the pitches are verified to remain unshifted in the
  output file.
- **Stage 1 QA of the arranged file: 0 issues** (`analyze` on the output —
  no fill, tie, slur, duration/type or missing-signature findings).
- Accidental respelling on real data: the source contains exactly one
  displayed accidental — viola m.8, B♮ (cancelling F major's B♭). It maps
  to tenor C♯5 in G major and is correctly re-displayed as a sharp; the
  arranged file contains exactly that one accidental.

Outputs: `experiments/arr001_out/beethoven_op18no1_sax_quartet.musicxml`,
`arrangement_report.json`, `analyze_arranged.json`; demo copies in
`docs/data/` (`arranged_sax_quartet.musicxml`, `arrangement_summary.json`).

## Limits

- **Mechanical only.** String figuration (e.g. cello lines written an
  octave-plus below the violins) is transposed literally; playability
  beyond range (breathing, fingering, balance) is not assessed.
- **Range model is coarse:** one written range per instrument, altissimo
  excluded, baritone low A assumed. A note inside the range can still be
  impractical in context; a note outside it is a flag for a human, not a
  verdict.
- **Single-staff, single-voice parts** are what the transposer's onset
  model mirrors (the same cursor model as the analyzer); divisi staves
  and mid-score instrument changes are out of scope for this experiment.
- Key signatures beyond ±7 fifths after transposition are flagged
  (`arrange_key_signature_out_of_range`), not respelled.
