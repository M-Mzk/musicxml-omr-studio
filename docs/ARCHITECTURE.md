# Architecture — Clean Architecture for musicxml_qa

Status: implemented 2026-12-11 (refactor of the Stage 1 analyzer).
The locked contracts from the Engineering Dossier Ver.4.0.1 are
unchanged: analyze/apply separation, AUTO whitelist empty, exact
Fraction time axis, no invented rests or slur endpoints, raw OMR
output immutable, Phase 1 canonical separate from Phase 2 arrangement.

## Layers and dependency rule

Dependencies point inward only. The domain knows nothing about files,
subprocesses, or the web. Adapters depend on ports. Application
services orchestrate. Interfaces (CLI, web demo) call services only.

```
interfaces/   CLI (python -m musicxml_qa), web demo (docs/, JS port)
    |
application/  services.py (analyze, compare), correction.py (TADR)
    |
ports/        omr_engine.py, renderer.py, storage.py  (Protocols)
    |
adapters/     musicxml_source.py (secure parsing),
              omr_homr.py (homr subprocess, isolated venv)
    |
domain/       issues.py (issue records, two-axis classification),
              rules.py (deterministic QA rules, pure),
              events.py (pitched-note events, pure)
```

Package layout (`musicxml_qa/`):

| Path | Layer | Responsibility |
|---|---|---|
| `domain/issues.py` | domain | Issue dict shape, `RULE_CLASS` (priority × repair_mode), stable issue ids, `frac_str` |
| `domain/rules.py` | domain | `_analyze_root`: measure fill (exact), tie/slur pairing, duration/type consistency, signature presence. Pure: parsed tree in, issues out, no I/O, no mutation |
| `domain/events.py` | domain | Event extraction `(part_index, measure_ordinal, onset, pitch, duration)`, all Fractions |
| `ports/omr_engine.py` | port | `OMREnginePort` protocol + `OMRResult` (raw path, version, elapsed, status, log). Engines never raise for engine failure — they return `status="fail"` |
| `ports/renderer.py` | port | `RendererPort` — rendering is a visual/interop check, never a correctness proof |
| `ports/storage.py` | port | `StoragePort.put_immutable` — raw artifacts are write-once |
| `adapters/musicxml_source.py` | adapter | Secure MusicXML parsing (DOCTYPE/ENTITY rejected, XXE-safe), `load_score_root` |
| `adapters/omr_homr.py` | adapter | homr CLI in its own venv via subprocess; the QA core stays stdlib-only |
| `application/services.py` | application | `analyze_file`, `analyze_string`, `render_json`, `compare_scores`, `extract_events` |
| `application/correction.py` | application | TADR constraint-based correction (below); writes a NEW file, raw untouched |
| `analyze.py`, `compare.py` | facades | Backward-compatible re-exports; old imports keep working |
| `__main__.py` | interface | CLI: `analyze` (read-only), `compare` (evaluation) |

## Data flow

```
image/PDF ──OMR adapter──> raw.musicxml (immutable)
raw.musicxml ──score-source adapter──> parsed tree
parsed tree ──domain rules──> issues.json (analyze, read-only)
candidate + reference ──domain events──> TP/FP/FN, P/R/F1 (compare)
raw.musicxml ──TADR──> corrected.musicxml (new file, change log with provenance)
```

## The correction method (TADR) in this architecture

TADR lives in the application layer because it *uses* domain
constraints (exact measure fill, type-implied durations) but *performs*
a write — and the write path is deliberately separate from analyze
(dossier: analyze and apply are separate commands/processes). Its
safety rails are domain-level invariants: it may only change a
`<duration>` integer, only when the notational channel (type+dots)
disagrees with it, and only when the change restores a measure's fill
to exactly the time-signature value. Every change is logged; measures
it cannot repair exactly are reported unresolved, never approximated.

## What is deliberately NOT here yet

- Stage 2 AUTO application and Stage 3 approval-apply (gated; the
  AUTO whitelist is empty and `analyze` has no write path at all).
- A Verovio/OSMD renderer adapter (the web demo renders client-side
  with VexFlow; a Python-side renderer port exists but has no adapter).
- File-storage adapter implementing `StoragePort` (the experiment
  scripts use plain directories under `experiments/exp001_out/`).
- Multi-engine adapters beyond homr (Audiveris/copisteria ports are
  defined by `OMREnginePort`; adapters are future work).

## Testing

`tests/` — 16 tests: seeded-defect detection, clean-score silence,
determinism, XXE rejection, two-axis/AUTO invariants (Stage 1);
compare identity/zero-recall/Fraction typing, port/adapter shape
(layers); TADR repair, TADR no-op on clean input, TADR refusal when
channels agree but fill is short (correction).
