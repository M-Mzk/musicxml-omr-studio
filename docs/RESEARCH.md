# Research core — claims in Mission / Solution / Evaluation form

Core thesis: **the bottleneck in OMR is no longer recognition alone —
it is adjudicability.** Engines produce drafts whose errors are
*structured* (coherent, musically plausible, internally consistent).
A research-grade correction system must therefore (1) localise damage
with deterministic, falsifiable checks, (2) repair only what it can
*prove*, and (3) route the rest to the cheapest sufficient evidence —
a second engine, the source image, or a human. Each claim below is
stated so a reviewer can check that Mission, Solution and Evaluation
measure the same thing. (This file is the integration point for the
RESEARCH_CLAIMS v2 panel output; claims are added only in this format.)

---

## Claim 1 — TADR: proof-gated repair of channel-disagreement errors

- **Mission:** OMR files contain a mechanically checkable error class
  — the numeric duration channel contradicting the notational type
  channel in the same file — that no tool repairs today, while
  heuristic rewriters that "fix" scores without a proof obligation
  are unsafe to run unattended. Users: anyone post-processing OMR
  output at scale, where human review of every measure is the cost
  bottleneck.
- **Solution:** Type-Anchored Duration Repair: repair a measure only
  when (a) its exact fill violates the time signature, (b) candidate
  notes' durations disagree with their type-implied durations, and
  (c) the type-anchored values restore the fill *exactly*. Provenance
  logged per change; raw immutable. Advantage over alternatives:
  safety comes from an exactness proof, not from a human approver
  (approval flow) and not from a confidence score (ML repair); it
  cannot fabricate content, unlike rest-filling.
- **Evaluation:** Exactly the Mission's class, two ways. (i) Seeded
  numeric-channel corruption of a clean reference (EXP-001 excerpt):
  F1 1.000 → 0.936 after corruption → **1.000 after TADR (3/3
  repaired, 0 unresolved)**. (ii) Real homr output (EXP-001): TADR
  changed nothing and marked all 4 violated measures unresolved —
  confirming the method does not fire outside its class. Baseline
  comparison: "do nothing" leaves (i) at 0.936; blind rest-filling is
  prohibited by contract (DR-007) and would not address wrong
  durations at all.

## Claim 2 — Error coherence: internal consistency cannot certify OMR output

- **Mission:** Practitioners assume a score that passes structural QA
  (fills add up, ties pair, types match durations) is nearly correct.
  EXP-001 shows this is false in a specific, measurable way, and the
  field lacks a published error-coherence profile for a current
  transformer OMR engine on a standard test piece.
- **Solution:** A two-instrument measurement protocol — deterministic
  QA (internal consistency) *and* reference-based event evaluation
  (external correctness) on the same output, reported per part and
  per measure — which separates "internally consistent" from
  "correct" and classifies errors as channel-disagreement vs coherent
  misreads.
- **Evaluation:** EXP-001 (Beethoven Op.18 No.1 m.1–8, homr 1.0.0):
  overall F1 0.871, but the cello part (F1 0.400) contained 12 wrong
  events whose durations and types *agree with each other*; fill QA
  flagged 4 of the 6 damaged cello measures (m.3–6) and was blind to
  m.1–2, where wrong rhythms still sum to the correct total. Both
  instruments' numbers are reported in the EXP-001 report; the claim
  is falsified if a future engine's errors turn out to be mostly
  channel disagreements instead.

## Claim 3 — Cross-engine disagreement as the repair signal for coherent misreads (design; next experiment)

- **Mission:** Coherent misreads (Claim 2) are invisible to every
  internal check, yet they are exactly the errors that survive into
  "finished" scores. A second, independent recognition of the same
  image is the cheapest external signal available without a human.
- **Solution:** Run a second engine with a different model family
  (copisteria, Apache-2.0, detector+evidence architecture) on the
  same systems; where the two engines disagree at event level,
  localise a *contested region*; where they agree, raise confidence.
  Repairs are proposed only inside contested regions and only when a
  music constraint (exact fill, voice leading range, parallel-part
  rhythmic template) selects one candidate — otherwise the region is
  routed to human review with both candidates as evidence.
- **Evaluation:** Same EXP-001 protocol, extended: (a) does the
  disagreement map cover the cello's 12 wrong events (coverage), and
  at what false-alarm rate on the 73 correct events? (b) F1 after
  constraint-selected repair vs raw homr (0.871) and vs per-staff
  re-recognition (cello 0.450) baselines. Not yet run — this is the
  EXP-002 plan, stated here so the claim is on record before the
  experiment.

## Standing design commitments (from the HCI prior-work survey)

- Priority (how carefully to look) and repair mode (how a fix may be
  applied) are separate axes, never one score.
- Evidence display can *increase* false acceptance (Bansal et al.,
  CHI 2021) — so evidence is treated as a testable risk, not a virtue.
- Direct manipulation on the notation itself (not on lists) is the
  correction surface; the list is an index into the score.
- Anything the system cannot prove or evidence stays visibly
  *unresolved* — the absence of a flag is never presented as a
  guarantee.
