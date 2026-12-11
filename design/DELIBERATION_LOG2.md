# DELIBERATION LOG 2 — Research Round 2, MusicXML OMR Studio

*Four literature tracks + one adversarial skeptic round, 2026-12-11.
Chair integration. Final integrated output: `RESEARCH_ROUND2.md`.
Round-1 record: `DELIBERATION_LOG.md`; Round-1 claims:
`RESEARCH_CLAIMS.md` (amended, not replaced, by Round 2).*

## Inputs

- Round-1 outputs: `RESEARCH_CLAIMS.md` (philosophy, 6 claims,
  P1–P3, kills K1–K13), `DELIBERATION_LOG.md`, the 44-paper HCI
  report, `docs/RESEARCH.md` (TADR / error-coherence / cross-engine
  claims), `design/PRD.md`, EXP-001 (homr 1.0.0, Op.18 No.1 mm.1–8,
  F1 0.871, cello 0.40, coherent misreads, TADR = 0 changes).
- User's Round-2 charge: quality of research ideas first; sweep
  many conferences/fields; import engraving/music-editing expert
  knowledge; take the internal model seriously as a research object;
  devices in scope only where Round-1 kill reasons can be answered.

## The four tracks (parallel)

| Track | Brief | Headline result |
|---|---|---|
| 1. Conference sweep | ISMIR/TENOR/MEC/DLfM/WoRMS/ICMC/NIME/CHI-UIST-CSCW/VIS + IPSJ/SIGMUS・ヒューマンインタフェース学会， EN + JA | Gap survives everywhere; Thomae 2022 and Rizo 2021 force citation/framing changes; MCR + OSSQ-OMR (both ISMIR 2026) date our metric stack; MuRET DLfM 2025 poster = priority risk; Songle is the domestic precedent (audio) |
| 2. Engraving / editing expertise | Gould, Ross, Stone/Read (bibliography corrected), Henle & Bärenreiter practice, MOLA, practitioner taxonomies | 29-category expert taxonomy in 6 groups; Henle's typed multi-pass workflow (≥6 external proofreadings + parts ≥3 + play-through + errata loop); MOLA errata format & independence rule; Ross-layer/Gould-layer QA split; R1–R13 design requirements |
| 3. Internal model | Representations, probabilistic scorers, constraint repair, licence-verified corpora | PLAUSIBLE: event graph + hard-constraint gate + viewpoint-ensemble scorer (long-term + short-term) + MaxSAT minimal-edit proposer with image-confusability gate; corpora verified per-licence (PDMX subset only; DCMLab/WiR research-only; Lakh excluded); the Urtext problem named as central risk |
| 4. Devices | Other domains' verification rituals; NIME/tangible; modality evidence | One survivor and it is not a device: persistent reference co-visibility (A−). Pedal transport conditionally revived (B). Pen B−. Jog C+. E-ink/gaze/haptics stay dead; voice dictation newly killed on anti-evidence |

Track notes (full sourcing, verification status per source):
`round2/track1_conferences.md` (~38 KB, ~35 sources, 2 UNVERIFIED),
`round2/track2_engraving.md` (~58 KB, 30 sources),
`round2/track3_internal_model.md` (~40 KB, 34 sources),
`round2/track4_devices.md` (~41 KB, 30 sources).

## The skeptic round

One skeptic, armed with Round-1 kills K1–K13 and the standing rules
(novelty = measurements, never mechanisms; real-output corpora only;
EXP-001 is a pilot; audio is a plausibility cue, never evidence),
attacked seven candidates (full memo: `round2/skeptic_round2.md`).
**Nothing survived as stated.** Verdicts:

| Candidate | Verdict | Strongest objection (one line) |
|---|---|---|
| C-A PLAUSIBLE (internal model) | **WOUND** | Its injected benchmark trains and tests on the same confusion-template family (works held out, templates held in) — the Just et al. failure in exact form; coherent-misread *prevalence* is unknown beyond the 8-bar pilot |
| C-B Expert taxonomy as a claim | **WOUND** | A codebook is not a claim: no kappa, no coverage test, no incremental prediction over OMR-NED; A7 double-counted as a row; F1–F3 are workflow states; the brief's "21 categories" was wrong — the table has 29 |
| C-C Henle multi-pass protocol | **WOUND** | As stated it confounds dose with kind (unfalsifiable); Henle's active ingredients (independent external proofreaders, editor adjudication) are the unaffordable parts; collides with P2's time targets and borrows publisher evidence for the librarian persona |
| C-D Persistent reference display | **WOUND** | Krupinski does not falsify it — but both her conditions were co-visible (bezel was the variable; accuracy null), so it supports no accuracy prediction; the draft's "second errors" prediction welded it to satisfaction-of-search with no cited link — the smuggling Track 4 itself warned against |
| C-E Pedal transport | **KILL** (standalone; K12 reaffirmed) | Track 4's own audit executes it: no independent pedal-vs-keyboard study exists; Marky is page-turning-while-playing (n = 10, adjunct); desk verification has no hands-busy constraint to relieve |
| C-F MCR / OSSQ-OMR adoption | **WOUND** | MCR is author-validated on 46 samples of *estimated* effort, by the authors holding the SOTA claim on it, and its own §3.3 admits it ignores notational elements our taxonomy cares about; OSSQ-OMR is quartets-only and built partly on homr's training corpora (leakage) |
| C-G Thomae vs. Claim 2 | **WOUND** (framing; Claim 2 survives) | Primary-source spot-check: Thomae is n = 1, no counterbalancing, self-reported times, accuracy vs. a non-ground-truth reference under a circular criterion, post-hoc outlier removal — it tests flag-display vs. nothing, no gate/crop/false-acceptance endpoint |

**Citation spot-checks run by the skeptic (§8 of the memo):**
Thomae — bibliographically exact, evidentiary gloss materially
overstated by Track 1 (corrected in RESEARCH_ROUND2 §1.2). MCR —
verified incl. 46 samples; Track 1 omitted the "weak accept" review
and the ignored-elements list. OSSQ-OMR (arXiv:2608.10978) — looks
future-dated, is real (submitted 11 Aug 2026); Track 1's numbers
match exactly. Krupinski 2017 — verified to the decimal; Track 4
reports it accurately and misuses it in its Mission (corrected).
de Reuse & Fujinaga — minor mis-gloss (training substantially
synthetic-augmented; evaluation real). Stone/Read correction stands.
Kim et al. CHI 2025 numbers **not** independently re-verified this
round — flagged in RESEARCH_ROUND2 §7 for checking before the next
revision.

## What changed because of Round 2 (Chair's integration)

1. **Sequencing is the real output.** C-A, C-B, C-C all tried to
   spend evidence only Claim 1 can mint (coherent-misread
   prevalence; category-level detection rates; class-targeted pass
   effects). All three were cut to forms that *depend on* Claim 1
   explicitly. No new claim ranks ahead of Claim 1.
2. **Claim 1 got a professional instrument.** The expert taxonomy
   (29 categories; detection mode recorded per trial; mirrored
   against OMR-NED; kappa/coverage/incremental-variance validation
   built into the method) replaces Round 1's ad-hoc error-type list.
   "Human detection rate" without a stated mode (collation /
   intelligent reading / listening) is now treated as meaningless in
   this programme.
3. **Claim 2's control arm moved, and its best support arrived.**
   Thomae-style flag display is the control (cited at n = 1
   strength); Kim CHI 2025 supplies the non-consultation evidence
   for gating; Thomae's false-positive chase was reassigned to
   Claim 3's harm cell and to house-style parameterisation (R7).
4. **The internal model survived as a measurement, not a machine.**
   PLAUSIBLE's architecture stands as engineering (event graph,
   viewpoint ensemble, MaxSAT proposer, image gate), but its claim
   is now: the no-short-term-model ablation on *real* engine pairs,
   with reviewer false-acceptance of proposals as the harm endpoint
   and a prevalence precondition (≥5% of residual errors in ≥2
   engines) below which the line retires. The injected benchmark is
   a regression suite, never evidence. Repair language stays behind
   the Stage-2 gate (K11 — the nearest miss of the round).
5. **A publisher's workflow became a falsifiable protocol claim**
   only after the dose/kind confound was removed: equal total time,
   pass-type × error-class interaction, registered null region,
   per-page cost reported against P2 (Claim R2-2). Henle's
   independence rule (R1) and the Kritischer-Bericht / MOLA-format
   outputs (R8/R9) entered the product spec as practice, not claims.
6. **The device track's survivor is a layout guarantee.** Claim
   R2-4 claims efficiency/workload with accuracy as
   non-inferiority; the satisfaction-of-search prediction was struck
   from it. Pedal transport was killed as a standalone for the
   second time and absorbed as a pre-registered secondary variant
   inside Claim 4, with a stated revival condition (pilot
   eye-tracking showing keyboard transport breaks the listening
   condition). E-ink, gaze, haptics remain dead — haptics now on
   premise grounds (approval here is reversible); voice dictation
   was added to the kill list on anti-evidence from radiology ASR.
7. **Evaluation infrastructure was modernised, under guard.**
   Four-metric reporting (F1 / OMR-NED / TEDn / MCR-secondary),
   canonicalisation pinned and published, E07 rebuilt on an
   OSSQ-OMR docking subset (leakage disclosed) + SMB overlap + our
   own multi-engine outputs. The moment any of this is phrased as a
   *finding*, it re-enters the skeptic's jurisdiction.
8. **Round 1's factual record was corrected in two places** (Rizo
   2021 against the K-record's "vendor assumptions" line; the
   Stone/Read attribution in this round's own brief) — recorded in
   RESEARCH_ROUND2 §1 so the corrections are citable, not silent.

## Kills this round (additions to the K-record)

| # | Killed | Killed by |
|---|---|---|
| K14 | Pedal transport as a standalone claim (second kill) | No independent pedal-vs-keyboard evidence exists; desk verification has no hands-busy constraint; absorbed into Claim 4 as a secondary variant with a revival condition |
| K15 | Voice dictation for corrections | Anti-evidence: radiology ASR manufactures verification burden (Quint; Pezzullo 2008) — the device creates the error class the product exists to catch |
| K16 | Injected/synthetic coherent-misread benchmarks as *evidence* for detection claims | Train/test template-family overlap = Just et al. mutation-validity failure in exact form; demoted to regression suite + training aid |
| K17 | "More passes = better review" as a claim | Dose/kind confound; survives only as the equal-time interaction design of Claim R2-2 |
| K18 | MCR as a primary endpoint (for this programme) | Author-validated on 46 estimated-effort samples; ignores notational elements the taxonomy exists to catch; secondary reporting only |

*No Round-1 kill (K1–K13) was resurrected. K11 and K12 were the
nearest misses and both were re-affirmed under pressure.*

## Open items Round 2 leaves behind

- Re-verify Kim et al. CHI 2025's headline numbers against the
  primary paper before the next claims revision (RESEARCH_ROUND2 §7).
- OmniScore-Bench and MusiCorpus remain UNVERIFIED (aggregator-only
  sightings) — if real, MusiCorpus is a useful handwritten complement
  to OSSQ-OMR.
- Claim 1's coherent-misread prevalence number is the single most
  decision-relevant unknown in the programme: it gates R2-1, sizes
  §4's engineering, and prices the internal-model line.
- PRD wording: check demo/PRD copy for any residual "first
  multi-part dataset" phrasing (OSSQ-OMR) and for the corrected
  Rizo baseline (§1.1) — owned by the product team.
- Systematic pre-submission search (ACM DL / ISMIR / NIME full-text)
  is still owed before any submission; all gap statements remain
  keyword-search-grade, now over a wider venue set.

*— Chair, Research Round 2.*
