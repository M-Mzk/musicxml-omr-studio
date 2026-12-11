# MusicXML OMR Studio

High-accuracy score-scan OMR → faithful MusicXML restoration → human-reviewed
correction → (separately) arrangement. Built from the AI-powered MusicXML
Project dossiers (Ver.4.0.1): `01 Master` (WHAT/WHY), `02 Engineering`
(HOW — Stage 0 Contract Freeze is the locked implementation contract),
`03 Research & Evidence` (decision records and experiment reports TC01–TC04).

## Vision

**OMR-agnostic × Agent-agnostic × MusicXML-native.**

We do not build an OMR engine. We build the common, deterministic ground
that any recognition engine and any AI agent can plug into:

```
scan / PDF
  → recognition adapters (immutable raw output, full provenance)
  → normalize + align
  → deterministic local QA (Stage 1: read-only analyze)   ← implemented here
  → evidence + AI/human review (two axes: priority × repair_mode)
  → policy gate + approved apply (Stage 2/3, gated — not yet)
  → re-QA + semantic diff + render + Finale round-trip
  → Canonical MusicXML (movement-level Music Lock, Stage 4, gated — not yet)
  → arrangement branch (Phase 2 — always a separate derivative)
```

Locked principles (do not relitigate without a decision record):
OMR output is a draft, AI structure is a hypothesis, the human is the final
arbiter · analyze and apply are separate · the AUTO whitelist starts **empty**
· never auto-fill a measure gap with rests · never shift pitches wholesale
after a clef misread · never repair from audio alone · music21-style parsing
is for analysis, local patches only · Phase 1 (faithful restoration) and
Phase 2 (arrangement) are separate branches — arrangement never flows back
into the canonical score.

## Recognition adapters (targets, not bundled models)

| Adapter | Status / notes |
|---|---|
| **LEGATO** | Adapter target. Transformer OMR presented as arXiv:2506.19065 (ICLR 2026 per project research); outputs **ABC notation** (needs conversion to MusicXML), needs ~20 GB GPU and the gated Llama-3.2-11B-Vision model. **Not runnable in the browser or in this CPU demo** — integrating it means a GPU worker behind the adapter interface, with raw output + hashes preserved like every other adapter. |
| homr 1.0.0 | **Primary, actually integrated** (`adapters/omr_homr.py`, pinned `homr[cpu]==1.0.0`, rollback 0.7.1). EXP-001: F1 0.871 on Op.18 No.1 m.1–8; perfect on Vn1/Vn2/Va, weak on the cello's dotted figures. Code AGPL-3.0, weights CC BY-SA 4.0 — see License. |
| Audiveris 5.11.0 | Engine v0.1 cross-check (page-wise). Weak on dropped measures, key-signature application. |
| copisteria 1.3.4 | Difficult-spot evidence only; audit its hidden rests / `forward` filling. |
| SMT and future engines | Same adapter contract: pinned version, immutable raw, settings/config hash, timing, warnings, known limitations. |
| **Legato2** (audio lane, *not* LEGATO) | External-sensor candidate, not an image-OMR engine. Winkler et al., arXiv:2403.11850 (ISMIR 2024 LBD), github.com/rogerwinkler/legato2 @9d3e7ff: combines Piano Transcription Inference + MT3 + Basic Pitch to turn **audio into MIDI only** — no MusicXML output, no notation symbols (slurs, articulation, transposing-instrument declarations). Per DR-010, audio is an anomaly detector / candidate ranker only and never authorises a patch by itself. Feasibility was surveyed 2026-12-05 (performance not yet measured); acceptance gates E-LEGATO-01…07: piano F1 ≥ 0.80, multi-instrument F1 ≥ 0.70, orchestra F1 ≥ 0.60, MIDI→MusicXML pitch/rhythm errors ≤ 5% and openable in Finale, RTF ≤ 1.0, and licence re-check (stated GPL-3.0 but no LICENSE file in the repo — verify before use). CPU-runnable but slow; VRAM requirement unknown. |

An adapter has no QA, judgement, or write authority. A majority vote between
engines never by itself authorises a patch.

## Measured result — EXP-001 (2026-12-11, real OMR run)

homr 1.0.0 (CPU) on Beethoven Op.18 No.1, movement I, measures 1–8
(OpenScore CC0; PDF and reference MusicXML from the same source file):

| Scope | P | R | F1 |
|---|---|---|---|
| All 4 parts (93 events) | 0.871 | 0.871 | **0.871** |
| Violin 1 / Violin 2 / Viola | 1.000 | 1.000 | 1.000 |
| Violoncello | 0.400 | 0.400 | 0.400 |

Stage 1 QA independently located the damage: 4 RED measure-fill issues,
all in the cello part. Full report with reproduction steps:
[`experiments/EXP-001_homr_op18no1.md`](experiments/EXP-001_homr_op18no1.md).

## What works today vs roadmap (honest status)

| Capability | Status |
|---|---|
| Clean-architecture Python core (`domain / ports / adapters / application`) | ✅ Implemented — see [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) |
| Stage 1 read-only QA (`musicxml_qa analyze`) | ✅ Implemented, 16 unit tests |
| Event-level evaluator (`musicxml_qa compare`, exact Fraction multiset P/R/F1) | ✅ Implemented and used in EXP-001 |
| homr adapter — a real OMR engine, run end-to-end | ✅ EXP-001 (homr 1.0.0, CPU, 22 s/system, deterministic) |
| TADR constraint-based correction (no human in the loop, proof-gated) | ✅ Implemented — repairs channel-disagreement errors (seeded test: F1 0.936 → 1.000); correctly refuses coherent misreads (EXP-001: 0 changes, all 4 cello measures reported unresolved) |
| Demo v3 on the real EXP-001 data (score image + OMR staff + reference, direct edit) | ✅ `docs/` (GitHub Pages) |
| Arrangement panel (Phase 2.1 divisi/transposition, in-browser) | ✅ Demo only, derivative branch, never edits the canonical score |
| Cross-engine correction (homr × copisteria/Audiveris disagreement) | ❌ Next experiment — EXP-001 showed coherent misreads need an external signal |
| Stage 2 AUTO patches / Stage 3 approval-apply | ❌ Gated by the dossier; AUTO whitelist is empty |
| Stage 4 Canonical release / Music Lock | ❌ Not implemented |
| Historical-scan test case (independent paper gold) | ❌ Planned (E07) — OpenScore is a clean digital typeset, results are optimistic vs real scans |

## Run it

### Demo (no build step)

Open `docs/index.html` in a browser, or serve it:

```bash
python3 -m http.server --directory docs 8000   # then http://localhost:8000
```

It also works from `file://` — the sample and the analyzer's issues are
embedded as fallback data. Design rationale: [`docs/DESIGN.md`](docs/DESIGN.md).

### Python QA (Stage 1, stdlib only, Python ≥ 3.10)

```bash
python3 -m musicxml_qa analyze samples/sample.musicxml   # writes ./issues.json, prints a summary
python3 -m unittest discover -s tests -v
```

The sample is an original, self-composed 2-part score with three seeded
defects, and the analyzer finds exactly those three:

| Priority | Mode | Rule | Location |
|---|---|---|---|
| RED | MANUAL | `measure_fill_gap` | P1 m.2 — fill 3 vs expected 4 quarters (printed rest counted; never auto-filled) |
| AMBER | APPROVAL | `unclosed_slur` | P1 m.1 — slur 1 starts, never stops (boundary slur reported, endpoint never invented) |
| AMBER | APPROVAL | `dangling_tie` | P1 m.3 — A4 tie start, never stopped |

Checks implemented: per part/staff/voice measure fill vs time signature in
exact `Fraction` quarter-note units (gap/overlap; printed vs hidden rests
distinguished), tie start/stop pairing, slur start/stop pairing,
`divisions`/duration/type/dot consistency, key/clef/time-signature presence.
Parsing is secure: DOCTYPE/ENTITY declarations are rejected. Output is
deterministic (sorted; stable ids are a hash of rule + location + evidence).
Issue records carry `id, rule, review_priority, repair_mode, location
(part, measure, staff, voice, onset as a fraction string), evidence, message`.

## Repository map

```
musicxml_qa/     Stage 1 analyzer (stdlib only)
samples/         seeded sample MusicXML (original composition)
tests/           unittest suite (seeded defects, clean score, determinism, XXE rejection)
docs/            GitHub Pages demo (plain HTML/CSS/JS, no build, no CDN)
docs/DESIGN.md   HCI rationale, principle → UI decision mapping
docs/ROADMAP.md  Engineering backlog E00–E09 → milestones
```

## License

Original code and the sample score in this repository: **MIT** (see `LICENSE`).
That does **not** extend to OMR models, model weights, third-party software,
or any scanned score: model/score/software rights are separate and must be
checked per adapter and per work before use or redistribution.
