# EXP-001 — Real OMR experiment: homr 1.0.0 on Beethoven Op.18 No.1 (OpenScore, CC0)

Date: 2026-12-11. Environment: Ubuntu 24.04, Python 3.12.3, CPU only
(shared vCPUs), no GPU. Everything below was actually run in this
repository; commands and artifacts are listed for reproduction.
Numbers that were not measured are labelled as such — none are invented.

## Test case (licence-clean, same-source ground truth)

- Piece: Beethoven, String Quartet No.1 in F major, Op.18 No.1, movement I,
  system 1 = measures 1–8, all 4 staves (Vn1, Vn2, Va, Vc), 3/4, F major.
- Source: OpenScore String Quartets, CC0 1.0. The score PDF and the
  reference MusicXML are both exported from the same MuseScore source
  file, so image and ground truth match by construction.
  Full provenance, URLs, and SHA-256 hashes: `data/exp001/SOURCES.md`.
- Input image: page 1 rendered at 300 dpi, cropped to system 1
  (`data/exp001/system1_m1-8_300dpi.png`, 2369×456).
- Reference: full OpenScore MusicXML trimmed verbatim to measures 1–8
  (`data/exp001/reference_m1-8.musicxml`, 93 pitched-note events).

## Engine

- homr 1.0.0 (PyPI `homr[cpu]==1.0.0`, released 2026-12-10; code
  AGPL-3.0, weights CC BY-SA 4.0), ONNX Runtime CPU, isolated venv
  `.venv-homr/`. Rollback candidate 0.7.1 was not needed.
- Runtime: 22.3 s for the system image with model checkpoints cached;
  the first-ever run (including ~129 MB checkpoint download) took
  ≈95 s end-to-end. A re-run produced event-identical output
  (deterministic on this input: compare of run 1 vs run 2 = F1 1.000).
- Integration note: homr writes its `.musicxml` next to the input
  image, not into the working directory. `HomrAdapter`
  (`musicxml_qa/adapters/omr_homr.py`) therefore stages a copy of the
  input inside the output directory. (The first version of this
  experiment reported a false "OMR produced no MusicXML" failure for
  exactly this reason; the log proved the run had succeeded.)

## Results — event-level evaluation

Match key: (part index, measure ordinal, onset, pitch, duration),
onset/duration exact Fractions; multiset TP/FP/FN
(`python -m musicxml_qa compare`).

| Scope | Candidate | Reference | TP | FP | FN | P | R | F1 |
|---|---|---|---|---|---|---|---|---|
| **All parts** | 93 | 93 | 81 | 12 | 12 | **0.871** | **0.871** | **0.871** |
| Violin 1 | 27 | 27 | 27 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| Violin 2 | 22 | 22 | 22 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| Viola | 24 | 24 | 24 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| Violoncello | 20 | 20 | 8 | 12 | 12 | 0.400 | 0.400 | 0.400 |

Stage 1 QA on the raw output (`musicxml_qa analyze`): **4 issues, all
RED measure-fill violations, all in the Violoncello part** — m.3 fill
7/2 vs expected 3, m.4 fill 2 vs 3, m.5 fill 7/2 vs 3, m.6 fill 2 vs 3.
No issues in the three perfect parts. The deterministic QA and the
reference-based evaluation agree on where the damage is.

### What the cello errors actually are

Event diff (FP vs FN) shows a coherent rhythmic misread, not random
noise: homr flattened the cello's dotted/uneven figures into even
eighth notes (duration 1/2 almost everywhere), e.g. m.1 reference
(quarter, eighth, 16th, 16th) became four even eighths with shifted
onsets; in m.4–m.6 whole-measure notes (D3) were read as other pitches
(C3/E3) with wrong durations. Pitches in m.1–m.3 are mostly right;
durations and onsets are wrong, and each wrong duration shifts every
following onset in the measure, multiplying FP/FN.

### Follow-up probe: per-staff re-recognition

Re-running homr on a crop containing only the cello staff:
cello F1 0.400 → **0.450** (TP 8→9 of 20). A marginal gain only —
the flattening persists at staff level, so it is a model behaviour on
this figure type, not primarily a resolution/scale problem.

## Correction method — TADR

### Mission
OMR post-processing today either does nothing or rewrites scores with
unverifiable heuristics. A specific, frequent, mechanically checkable
failure is *internal channel disagreement*: an engine's numeric
durations (`<duration>`/`<divisions>`) contradict its own notational
types (`<type>`/dots) in the same file. No existing tool in this
project's survey repairs exactly that class, with a proof obligation,
while guaranteeing it cannot damage anything else.

### Solution
**Type-Anchored Duration Repair (TADR)** — implemented in
`musicxml_qa/application/correction.py`. For each staff/voice measure
whose exact fill violates the time signature, TADR considers only
notes whose numeric duration disagrees with their type-implied
duration, and applies a fix only if setting those durations to the
type-implied values restores the fill to *exactly* the expected
value. It never invents notes/rests, never changes pitch, never
touches ties/slurs, writes a new file (raw stays immutable), and logs
every change with provenance. Advantage over alternatives: unlike
approval-flow repair it needs no human in the loop to be *safe*
(safety comes from the exactness proof, not from review); unlike
blind rest-filling (prohibited, DR-007) it cannot fabricate content;
unlike re-recognition it is deterministic and free.

### Evaluation (measures exactly the Mission's claim)
1. **Controlled (seeded corruption), ground truth known:** the clean
   reference excerpt (F1 1.000) was corrupted in the numeric channel
   only (3 note durations altered, types untouched): F1 fell to
   0.936. TADR repaired all 3 (3 changes, 0 unresolved) and F1
   returned to **1.000**. Unit tests (`tests/test_correction.py`)
   additionally pin: clean input untouched; a fill gap where the two
   channels *agree* is refused (no invented fix).
2. **Real OMR output (EXP-001 raw):** TADR made **0 changes** and
   reported all 4 cello measures *unresolved* ("fill violated but no
   type/duration disagreement"). Corrected-vs-reference F1 therefore
   stays 0.871. This is a true negative result, and it is informative:
   homr's real errors are *coherent* misreads — its two channels agree
   with each other and are jointly wrong against the image — so no
   internal-consistency method can repair them. They require an
   external signal: a second engine (cross-engine disagreement), the
   source image, or a human. TADR's refusal behaviour is the safety
   property working as designed; its repair scope is the
   channel-disagreement class only, which this engine/input pair did
   not produce.

## Reproduction

```bash
python3 -m venv .venv-homr
.venv-homr/bin/pip install "homr[cpu]==1.0.0"
python3 experiments/extract_excerpt.py data/exp001/sq8071278.musicxml \
        data/exp001/reference_m1-8.musicxml 8
.venv-homr/bin/python experiments/run_exp001.py   # OMR + QA + compare + TADR
python3 -m musicxml_qa compare experiments/exp001_out/raw/homr_raw.musicxml \
        data/exp001/reference_m1-8.musicxml
```
Artifacts: `experiments/exp001_out/results.json` (full machine-readable
results incl. QA issues and correction report),
`experiments/exp001_out/raw/homr_raw.musicxml` (immutable raw),
`experiments/exp001_out/corrected.musicxml` (TADR output; identical
events here), `experiments/exp001_out/cello_only.musicxml` (per-staff probe).

## Limitations

- One system (8 measures), one engine, one clean digital typeset —
  results will be worse on historical scans; do not generalise the
  0.871 beyond this input. TC02 in the earlier dossier measured a
  different pipeline on the same piece; numbers are not comparable.
- Alignment is by part index + measure ordinal; homr happened to emit
  exactly 4 parts × 8 measures here, so alignment is not a confound
  in this experiment — in general it must be checked, not assumed.
- homr's licence stack (AGPL-3.0 code, CC BY-SA 4.0 weights) matters
  for product use; see the engine research notes in the final report.
