# RESEARCH ROUND 2 — Revised & New Claims

*Output of Research Round 2 (four literature tracks + adversarial
skeptic round), 2026-12-11. Companions: `RESEARCH_CLAIMS.md` (Round 1 —
still the base document; this file amends it, it does not replace it),
`DELIBERATION_LOG2.md` (process record), track notes in `round2/`
(`track1_conferences.md`, `track2_engraving.md`,
`track3_internal_model.md`, `track4_devices.md`,
`skeptic_round2.md`).*

**Headline of Round 2.** Round 1's gap survives a much wider sweep —
no controlled study of patch-approval review exists in ISMIR, TENOR,
MEC, DLfM, WoRMS, ICMC, NIME, CHI/UIST/CSCW, IEEE VIS, or the Japanese
venues (IPSJ/SIGMUS, Human Interface Society), in English or Japanese.
But Round 2 changed the programme in four ways: (1) Round 1's nearest
neighbour (Thomae et al.) is weaker than first reported, yet still
relocates Claim 2's control arm; (2) the engraving/editorial tradition
supplies a professional error taxonomy and a multi-pass workflow that
generate two new claims; (3) the internal-model direction survives
only as a *detection measurement* on real engine outputs, with its
injected benchmark demoted to a regression suite; (4) the device
track's one survivor is not a device — it is a layout guarantee. The
skeptic's cross-cutting ruling stands over everything below:
**sequencing is the real Round-2 output — Claims R2-1/R2-3 and the
taxonomy validation all spend evidence that only Round-1 Claim 1,
run on real multi-engine outputs, can mint. Nothing new ranks ahead
of Claim 1.**

---

## 1. What Round 1 got wrong or missed

*Required honesty section. Each item names the Round-1 text it amends.*

1. **"The only existing figures are vendor assumptions" — FALSE as
   written.** Rizo, Iñesta & Calvo-Zaragoza (ISMIR 2021) *measured*
   time-per-page for OMR-assisted vs. manual transcription (mensural
   early prints). The K-record statement now holds only for CWMN
   ensemble repertoire. P2's baseline section must cite Rizo et al.
2. **Thomae et al. (ISMIR 2022) was missed entirely — and then
   over-glossed by Track 1.** The Round-2 skeptic's primary-source
   spot-check: the "controlled comparison" is **n = 1** (a BMus
   student), different pieces per condition (no counterbalancing),
   self-reported times, accuracy adjudicated against CPDL — which the
   authors state is *not* ground truth — using a rule favouring
   readings that removed the tool's own labels, headline effect
   improved by post-hoc outlier removal. It tests flag-display vs.
   nothing in mensural editorial correction: no gate, no crop, no
   false-acceptance endpoint. It therefore does **not** threaten
   Claim 2's existence — but Claim 2's display arm must now be
   Thomae-style flag display (the known-good baseline), and Thomae
   must be cited at its true strength (n = 1 attached) wherever it
   appears. Bonus reassignment: Thomae's false-positive experience
   (editors chasing legal dissonances; the tool failing on
   18th-century style) is better evidence for **Claim 3's harm cell
   and for house-style parameterisation** than for Claim 2.
3. **The aural-skills / pedagogy literature was under-searched in a
   second place.** Round 1 found Nápoles; Round 2 adds the
   practitioner-side confirmation that *playing* is one of the three
   professional detection modes (Henle's play-through pass) — which
   makes Claim 4's split (listening helps / self-playing hurts) a
   question professionals will recognise as real, not a lab artefact.
4. **Round 1 treated "human detection rate" as mode-free. The expert
   literature says that is meaningless.** Professional proofreaders
   catch errors in three distinct modes — **collation** (against the
   source), **intelligent reading** (musical sense, parallel
   passages), **playing/rehearsal** — and error classes differ
   radically in which mode catches them (§3). Every detection claim
   in this programme must now state the reviewer's mode. Round-1
   Claim 1's design is amended accordingly (§2.0).
5. **Round 1 missed the strongest external support for Claim 2.**
   Kim et al. (CHI 2025, N = 308, pre-registered): explanations
   *raise* reliance on wrong answers (accuracy 21.8% → 17.2%);
   sources help (→ 31.8%) but are mostly never clicked. This is the
   best published evidence that display-without-gate fails by
   non-consultation — and it simultaneously hardens Claim 3:
   warrant labels are explanation-like, so the literature-expected
   outcome for at least some label classes is *increased* false
   acceptance. Claim 3's two-sided pre-registration stays verbatim.
6. **Round 1's metric stack is already dated.** MCR (Hornbogen &
   Valentin, ISMIR 2026) — a note-localised metric validated against
   correction effort — and OSSQ-OMR (Kim et al., ISMIR 2026) — the
   first multi-part benchmark, in our exact genre (string quartets) —
   both exist now. Any 2026–27 submission reporting only
   TEDn/OMR-NED/F1 will draw a "why not MCR?" review. Adoption is
   bounded by the skeptic's ruling (§6): MCR is reported
   *secondarily* (author-validated on 46 samples of *estimated*
   effort; its own §3.3 admits it ignores notational elements our
   taxonomy cares about); OSSQ-OMR is a *docking subset* with
   per-excerpt training-overlap disclosure (it is built partly on
   homr's training corpora — leakage must be declared, and Beethoven
   Op.18 stays fully held out for our own runs).
7. **Round 1 missed in-domain prior art for its own concessions.**
   Multi-engine voting/disagreement in OMR dates to ISMIR 2011 /
   DLfM 2014 — older than the query-by-committee citation Round 1
   used. Claim 5's concession citations are swapped to the in-domain
   ones. Also: de Reuse & Fujinaga's Transformer "spellchecker"
   (ISMIR 2022) already trained a learned "musically unlikely"
   flagger on OMR output — it pre-empts the *detector* half of any
   internal-model novelty (§4) and supplies our corpus-labelling
   recipe (alignment-derived labels from real corrections) plus an
   empirical warning: flag precision collapses (~99% recall at ~50%
   precision → ~10% at low prevalence), which is now a registered
   covariate in Claim 5 (precision degrades across a review session).
8. **Priority risk Round 1 did not know about.** MuRET's DLfM 2025
   poster publicly states our exact motivation ("users spend most
   time *finding* errors"; confidence-guided correction) with user
   tests "ongoing". Not prior art — but it argues for speed on
   Claim 1, and for citing the poster as concurrent motivation.
9. **A bibliographic error in this round's own brief, corrected by
   Track 2:** *Music Notation in the Twentieth Century* is by **Kurt
   Stone** (Norton, 1980), not Gardner Read. Read's notation book is
   *Music Notation: A Manual of Modern Practice* (1964; 2nd ed.
   1979); his 1978 book is *Modern Rhythmic Notation*.
10. **Domestic gap confirmed.** No Japanese-language work on OMR
    correction/verification was found in SIGMUS/IPSJ/Human Interface
    Society venues. The domestic precedent for user-correction
    interface design is Goto et al.'s Songle (情報処理学会論文誌
    54(4), 2013; Interaction 2012 best paper) — audio, not notation.
    A domestic Claim 1 paper faces no local prior art.

---

## 2. Claims — revisions and new claims

*Strict Mission / Solution / Evaluation throughout. §2.0 amends
Round-1 claims; §2.1–§2.4 are new. Ranking within Round 2 follows the
skeptic's sequencing ruling: all of these sit behind Round-1 Claim 1
except where noted.*

### 2.0 Amendments to Round-1 claims (binding)

- **Claim 1 (detection profile)** is re-instrumented: error coding
  uses the expert taxonomy of §3 *mirrored against OMR-NED
  categories* (so engine-failure and human-miss maps share cells and
  their non-overlap is computable); every trial records the
  reviewer's **detection mode** (collation / intelligent reading /
  listening); and the profile must report the **prevalence of
  coherent misreads** (errors whose channels agree with each other
  but not the source) in real multi-engine output — the number that
  decides whether §4's internal-model programme is a research line
  or a footnote. Taxonomy validation (inter-coder kappa, coverage
  test against OMR-NED-coded corpora, incremental variance in
  detection rates over OMR-NED categories alone) is part of Claim
  1's method, not a separate claim (§3, skeptic C-B).
- **Claim 2 (verification gating)** relocates: arms are now
  (a) Thomae-style flag display (control — the known-good baseline),
  (b) flag + evidence crop displayed, (c) flag + gate. False
  acceptance stays co-primary with time. Process measures added from
  Kim et al. CHI 2025: log whether the source was actually
  *consulted* (not merely gate compliance), and pre-register
  Vasconcelos et al.'s verification-cost interaction — gating is
  predicted to help only where crop-checking is cheaper than
  re-derivation, so crops must be designed to make it so.
- **Claim 3 (warrant labels)** unchanged in design; its harm cell is
  now the literature-expected outcome for at least some classes
  (Kim CHI 2025; Thomae's false-positive dissonance chase). The
  two-sided pre-registration is not negotiable.
- **Claim 4 (listening vs. playing)** absorbs the foot-pedal
  transport as a **pre-registered secondary variant** (pedal =
  play/pause/rewind-one-measure only; never approval) — see §5. It
  is not a standalone claim (K12 reaffirmed, §5).
- **Claim 5 (disagreement ordering)** gains a registered covariate:
  flag precision degrades across a session at low prevalence
  (de Reuse & Fujinaga's collapse), so position effects are modelled
  against measured precision, not assumed constant.

### 2.1 Claim R2-1 — The within-piece short-term model detects coherent misreads (internal model, narrowed)

- **Mission:** EXP-001's one observed failure class — coherent
  misreads (a cello part's dotted figures flattened to even eighths;
  durations and types agree with each other, jointly wrong against
  the image) — is invisible to every internal-consistency check and
  to TADR, and no published measurement says how prevalent the class
  is in real engine output, or whether any scorer can detect it.
  Users: anyone who must trust an OMR draft without collating every
  note — the librarian persona first.
- **Solution:** A plausibility scorer over a canonical event graph
  (§4) whose distinguishing component is a **short-term
  (within-piece) model** — IDyOM-style variable-order viewpoints
  (melodic, rhythmic/metrical, vertical) trained on the work
  itself-so-far, fused with long-term style-conditioned models. The
  mechanism is conceded prior art end-to-end (IDyOM/Conklin
  viewpoints; de Reuse & Fujinaga's learned OMR flagger; DeepBach
  resampling; GER-style LM rescoring). The claim is the measurement:
  whether the short-term component — the part that can know "this
  movement's figure inventory says dotted–short" — detects the class
  the long-term models and internal QA cannot.
- **Evaluation:** On **real multi-engine outputs only** (OLiMPiC gold
  pairs; alignment-derived labels from real corrections, de Reuse
  recipe; OSSQ-OMR docking subset with leakage disclosed): recall of
  coherent misreads for (i) full scorer vs. (ii) long-term-only
  IDyOM vs. (iii) an unconstrained deep-LM corrector, at a
  false-proposal rate on gold-clean passages below a pre-registered
  bound. **Headline falsifiable prediction (the ablation IS the
  hypothesis): removing the short-term model collapses
  coherent-misread recall toward the long-term baseline; if it does
  not, the short-term story is false and the claim dies.** Second
  endpoint, per the skeptic: **reviewer false-acceptance of the
  scorer's proposals**, measured in a Claim 2/3-style arm — because a
  proposal shown to a reviewer is an anchoring device (Bansal; Kim
  CHI 2025), machine proposal rate on clean scores is *not* the harm
  metric. The injected dot-flattening benchmark is demoted to an
  engineering regression suite (EXP-001 must never regress) and a
  training aid; if reported at all, its template families must be
  disjoint from training families. Repair *application* stays behind
  the Stage-2 gate (K11): this claim is about detection and
  proposal-ranking only. **Precondition:** Claim 1's profile must
  first show coherent misreads are a material share (panel's working
  threshold: ≥5% of residual errors in ≥2 engines); below that, this
  claim is retired to a footnote and §4 becomes engineering notes.

### 2.2 Claim R2-2 — Typed multi-pass review beats single-pass review at equal total time (the Henle protocol, made falsifiable)

- **Mission:** Professional music publishing does not proofread in
  one pass: Henle's documented workflow runs ≥6 proofreadings by
  *external* proofreaders doing typed passes (collation; "intelligent
  reading" of parallel and doubtful passages), extracts parts only
  from the proofed score, then proofreads parts ≥3 more times, plus
  a play-through pass and a reprint errata loop. OMR sign-off today
  is a single undifferentiated pass. Whether pass *type* — not just
  pass *count* — buys detection, per error class, is unmeasured.
- **Solution:** A typed multi-pass protocol for OMR review, adapted
  from Henle/MOLA practice (§3, R2): Pass 1 collation (pitch/rhythm
  vs. source image); Pass 2 markings (the silent-omission class —
  dynamics, articulations, slurs, text); Pass 3 intelligent reading
  (parallel passages, doubtful passages, house style); parts/derived
  exports get their own Pass 1–2. The play-through pass is *not*
  part of this claim — it belongs to Claim 4's modality design.
  Independence of reviewer from producer (MOLA's rule) is adopted as
  a workflow rule (R1), not claimed as an effect.
- **Evaluation:** The skeptic's condition, verbatim in spirit:
  **equal total time.** Typed multi-pass vs. single-pass review of
  the same real engine outputs, total reviewer minutes held equal.
  Primary endpoint: detection rate by error class (taxonomy §3),
  with the pre-registered interaction prediction — the markings pass
  raises C-class (omission) detection specifically, the
  intelligent-reading pass raises A7/C3-class detection, and neither
  raises B1 (already QA-caught) — plus a registered **null region**:
  if the interaction is absent and only a uniform dose effect
  appears, the claim is dead and the protocol ships (if at all) as
  practice, not science. Cost realism is part of the evaluation, not
  an afterthought: the protocol's per-page time is reported against
  P2's end-to-end targets, and a protocol the librarian persona
  cannot afford is a negative result however it detects. Publisher
  evidence (Henle) motivates the design; it is never cited as
  evidence about the librarian persona (persona discipline).

### 2.3 Claim R2-3 — Parallel-passage inconsistency is a computable QA signal (deterministic, measured)

- **Mission:** Henle's proofreaders catch errors by comparing
  parallel passages; OMR engines, recognising each system
  independently, treat repetitions inconsistently (articulation,
  dynamics, beaming, spelling) — and a *consistent* reading of a
  repeated figure is evidence about the *inconsistent* one. No
  deterministic QA in our survey checks repetition consistency over
  MusicXML.
- **Solution:** A repetition-consistency check in the deterministic
  QA layer: detect repeated figures (exact and transposed
  repetition) within a part and across parts, diff their notation
  attributes, and flag divergences with both passages as evidence.
  Conceded: pattern-diff is a standard technique; the claim is its
  measured value on real OMR output, in this error ecology.
- **Evaluation:** Precision and recall of the check against
  gold-labelled divergences in real multi-engine outputs (Claim 1
  corpus), reported per attribute class. **Registered risk:**
  varied repetition is a compositional norm (sequence, development,
  orchestration change) — the false-positive rate on *intentional*
  variation is a co-primary endpoint, and the check ships only for
  attribute classes where precision clears a pre-registered bar.
  This is a measurement claim about a QA rule, sized to a workshop
  paper (WoRMS/DLfM), not a CHI claim.

### 2.4 Claim R2-4 — Persistent reference co-visibility (a layout guarantee, not a device)

- **Mission:** OMR verification is a comparison task whose
  bottleneck is working memory: every window switch, tab change, or
  scroll that hides the source image forces re-acquisition of the
  passage in both artefacts. The cost is measured in adjacent
  expert work — translators' tool/task switching (Teich et al.,
  eye-tracking + keystroke logging, n = 10 professionals); the
  screen-vs-paper meta-analytic penalty, worse under time pressure
  and scrolling (Delgado et al. 2018, 54 studies, N = 171,055,
  g = −0.21).
- **Solution:** A layout guarantee in the review UI: the source
  system and its transcription co-visible in fixed positions, paged
  never scrolled, for the whole session (radiology's
  hanging-protocol idea, honestly labelled: the active ingredient
  is arguably software, the hardware is commodity). No new device
  is claimed.
- **Evaluation:** Against the same software with a toggle/scroll
  reference view: primary endpoints are **efficiency/workload** —
  artefact switches per corrected error, time per corrected error,
  NASA-TLX — with accuracy as a **non-inferiority co-primary**, per
  the skeptic: Krupinski 2017 (dual vs. single display: accuracy
  null, Az 0.823 vs. 0.849, p = .089; ~10% time cost of the bezel
  split) does not falsify this claim but does not support an
  accuracy prediction either, so none is made. The earlier draft's
  "fewer second errors" prediction is **struck**: it welded the
  claim to satisfaction-of-search with no cited link — the exact
  smuggling Track 4 warned against. Satisfaction-of-search
  countermeasures (forced full-coverage pass, per-measure sign-off)
  are protocol/software matters and are evaluated, if at all, under
  Claim 5's omission design — not here. Tested on one surface;
  e-ink enters only as a display variant A/B inside this claim
  (§5). **Demotion clause (from Track 4, adopted):** if accuracy is
  inferior or efficiency does not move, the direction is comfort,
  and it is demoted to product polish.

---

## 3. The engraving-expert error taxonomy

*Source: Track 2 (`round2/track2_engraving.md` §5), built from Gould,
*Behind Bars* (Faber, 2011); Ross, *The Art of Music Engraving &
Processing* (Hansen, 1970); Stone, *Music Notation in the Twentieth
Century* (Norton, 1980); Read, *Music Notation: A Manual of Modern
Practice* (1964/1979); Henle's published proofreading workflow (blog,
"No error in the system", 2018 — the best-documented multi-pass
system found); MOLA *Guidelines for Music Preparation* and real MOLA
errata lists (Previn; Sibelius Op. 47); Wulfhorst, *The Orchestral
Violinist's Companion* ch. 9.24. Full sourcing and verification
status in Track 2 §7.*

**Reading the table.** 29 categories in 6 groups. **Rule QA?** = can
deterministic checks catch it. **OMR?** = do engines plausibly
produce it (judgement from failure-mode analogy, *not* measured —
Claim 1 measures it). **Pro catch** = the professional detection
mode: C collation, R intelligent reading, P playing/rehearsal,
G geometry inspection. Two Round-2 corrections to the table as first
drafted (skeptic C-B): **A7 is a cross-cutting stealth property**
(any pitch error that remains musically plausible), not a disjoint
row — it is retained as a row because professionals name it, but
coding rules must not double-count it against A1/A2; and **group F
are workflow states, not error types** — they belong to the product
spec (P1's provenance discipline), not to detection-rate cells.
**A6 is a house-style disagreement coded as a finding** — authorities
verifiably disagree on courtesy accidentals and accidental scope;
it may only ever be a warning under a declared house-style profile
(R7), never a hard error.

### A. Pitch content
| # | Category | Example / note | Rule QA? | OMR? | Pro catch |
|---|---|---|---|---|---|
| A1 | Staff-position displacement (classically by a 3rd) | Wulfhorst: copyists' commonest error; C5 emitted as E5 | No | High | C, P |
| A2 | Clef-context error (missed clef change; all pitches shifted) | Debussy viola note a step high after C-clef lapse | Partial (range/parallel) | High | C, R |
| A3 | Octave / transposition error (written↔sounding; 8va missed/invented) | Henle extraction: "wrong transpositions" | Partial (range) | High | C, R, P |
| A4 | Accidental omission (functional) | Missing ♮ cancelling last bar's ♯ | Partial (source/parallel only) | High | C, P |
| A5 | Accidental misspelling (E♯ vs F) | Wulfhorst: copyists "misspell accidentals" | Partial | Med | C, R |
| A6 | Courtesy-accidental absence | Pitch right by rule; players carry the ♯ over | Partial — warning only, per house profile | High | R, P |
| A7 | **Plausible-but-wrong note** (cross-cutting stealth property) | Third-displaced note inside the chord | **No** | High | C only (P if it clashes) |
| A8 | Source error faithfully reproduced | Kalmus reprints preserving original engraving errors | No | Med (inherited) | R, P + editorial adjudication |

### B. Rhythm / metre
| # | Category | Note | Rule QA? | OMR? | Pro catch |
|---|---|---|---|---|---|
| B1 | Bar-arithmetic error | Wulfhorst's worked example | **Yes** | High | QA, C |
| B2 | Rhythm distortion (dot missed, tie↔dot, tuplet misread; sums may pass) | The EXP-001 cello class lives here | Partial | High | C, P |
| B3 | Beaming that lies about the beat | 6/8 beamed 2+2+2 reads as 3/4 | Partial (per-metre rules) | High | R, G |
| B4 | Rest errors in parts / multi-bar rests | MOLA extraction failures | Partial | High | C |
| B5 | Tie/slur confusion & extent | ASMAC flaw #1; MOLA Previn "Add slur" errata | Partial | High | C, R |

### C. Markings / expression — the silent-omission class
| # | Category | Note | Rule QA? | OMR? | Pro catch |
|---|---|---|---|---|---|
| C1 | **Omitted dynamics/articulations/expression** | Absence is invisible internally; Wulfhorst's list | **No** | High | C only |
| C2 | Misplaced / misassociated marks | Henle parts: "lost or misplaced indications" | Partial | High | C, R, G |
| C3 | **Inconsistent parallel passages** | Henle proofreaders specifically flag these | Partial — computable (→ Claim R2-3) | High | R (+QA assist) |
| C4 | Structural-marker errors (rehearsal letters, repeats, ottava) | Must match between score and parts | Partial | Med | C, R |
| C5 | Text / lyrics errors | Gould word-division rules; Honegger *King David* copyist's misspelt English | Partial | High | C, R |

### D. Score↔part derivation
| # | Category | Note | Rule QA? | OMR? | Pro catch |
|---|---|---|---|---|---|
| D1 | Extraction divergence (part ≠ verified score) | The entire MOLA Sibelius-list genre | **Yes, if** score is ground truth (diff) | High | C (diff) |
| D2 | Cue errors | Henle: "erroneous cues" | Partial | Med–High | C, P |
| D3 | Page-turn / layout failure | MOLA 2020: bad page turns *are* errata | Partial | Med | G, P |
| D4 | Version mismatch ("Frankenstein set") | MOLA's term for mixed-version sets | Partial (hashes) | Med | C |
| D5 | Clef/key presentation in parts | MOLA cautionary-warning rule | Partial | Med | G, R |

### E. Engraving geometry (the Ross layer)
| # | Category | Note | Rule QA? | OMR? | Pro catch |
|---|---|---|---|---|---|
| E1 | Spacing distortion | Ross spacing tables | Partial (rendered output only) | Med | G |
| E2 | Beam angle / stem geometry faults | Henle: "even wrong beam angles do not remain undetected" | Partial | Med | G |
| E3 | Wrong notation for the idiom | Tremolo slashes vs. trills (ASMAC) | Partial (idiom packs) | Med | R, P |

### F. Editorial-status (workflow states — product spec, not detection cells)
F1 unmarked editorial intervention (prevented by provenance data model;
NMA convention marks emendations visibly) · F2 undecided reading signed
off by default (MOLA `?` items must reach a named human; a blocking
"questionable" state) · F3 lost errata knowledge (corrections must live
in a versioned errata record — the Poulenc *Gloria* lesson).

**Design requirements a professional would recognise** (Track 2 §6,
R1–R13; the load-bearing ones): independence of reviewer from producer
(R1); typed multi-pass protocol (R2 → Claim R2-2); a named editor
adjudicates doubtful passages, with a blocking "questionable" state
(R3); **collation view as the primary review surface** (R4 — a UI
without tight image↔XML alignment forces the weakest detection mode);
changed-surface re-render to break familiarity (R5); house-style
profiles grading findings error / warning / house-style note (R7);
**errata-list export in MOLA format** — status codes `*` stops
rehearsal / `X` fix before performance / `?` authority decision,
"s/r (should read)" vocabulary (R8); **Kritischer-Bericht-style
decision log** shipped with the edition (R9); visible intervention
marking (R10); version integrity / anti-Frankenstein checks (R11);
living errata (R12); **severity by rehearsal consequence**, not error
type (R13). Two-layer QA follows from the canonical texts: a **Ross
layer** (measurable geometry — automate fully) and a **Gould layer**
(judgement tradition — flag, never auto-fail), parameterised by the
declared house-style profile, because the authorities verifiably
disagree.

**Analogy caution (Track 2 §4, labelled):** the text-proofreading
transfer (Daneman & Stainton 1993; Burgoyne et al. 2022,
doi:10.1007/s00426-022-01699-3) supports the word-error < non-word-
error detection gap — the verbal twin of A7 — but the self-generation
effect failed to replicate robustly in 2022. Cite the gap, not the
self-generation effect.

---

## 4. The internal model — PLAUSIBLE, in its narrowed form

*Source: Track 3 (`round2/track3_internal_model.md`), as cut down by
the skeptic (C-A). The architecture stands as engineering; the claim
is Claim R2-1 (§2.1) and nothing more.*

**Representation verdict.** MusicXML is interchange, not a model
(MIDI-legacy durations, semantic ambiguity, ~51× verbosity — W3C
Music Notation Community Group materials; Kainhofer, LAC 2010).
**kern/Humdrum is the best *training view* (spelling-aware, voices
time-aligned in rows; KernScores; Sapp, ISMIR 2005). MNX is still a
pre-1.0 W3C draft as of Dec 2026 — track it, do not build on it.
MEI's apparatus/variant model is worth borrowing (a repair adds a
*reading* with provenance; it never overwrites). Canonical internal
form: a **partitura-style typed event graph** (Cancino-Chacón et
al.; Simonetta et al., doi:10.1145/3243274.3243301) — spelled pitch,
written duration as rationals, voice/staff/part, rational metrical
position, tie/slur/beam edges, and a link from every node to its
image evidence — projected into kern-like per-voice views and
vertical-sonority views for scoring. No established LM over raw
MusicXML/MEI tokens exists; notation LMs (ChatMusician, NotaGen) are
ABC-based, and ABC handles classical polyphony badly — a gap, but
not one this project should claim to fill by assertion.

**Architecture (four layers).** (0) The event graph above, with
MEI-style alternative readings. (1) **Hard-constraint gate** — exact
rational fill, range, tie/beam integrity, duration↔type coherence:
the checks EXP-001 *passed*; necessary, recognised as insufficient.
(2) **Plausibility scorer** — a calibrated ensemble of viewpoints
(Conklin multiple-viewpoint systems; Pearce's IDyOM): melodic
(interval ⊗ scale-degree), rhythmic/metrical (position, written
duration, dot, tuplet), vertical/harmony (Rohrmeier-style PCFG
functional grammar; Lieck/Harasim/Rohrmeier intersection grammar for
joint harmony × voice-leading), each with a **long-term**
style-conditioned model and a **short-term within-piece** model
(Sauvé & Pearce 2019, doi:10.1525/MP.2019.37.2.165). Output: per-event
information content *and the named driving viewpoint* ("flagged by
rhythm viewpoint + short-term model", never "AI says so"). A deep
notation-token Transformer is at most one fused viewpoint — Music
Transformer's MIDI-event tokens erase dots, spelling, and voice,
which are exactly what this programme cares about. (3) **Constrained
minimal-edit proposer** — Weighted Partial MaxSAT / CP-SAT per
phrase-sized window (harmonisation-as-CSP lineage: Ebcioğlu; Van
Cauwelaert et al. 2013; MaxSAT: Li & Manyà 2021): hard clauses =
Layer 1; soft weights = ΔScore − λ·EditCost; candidates from real
OMR-confusion templates and DeepBach-style masked resampling;
**image-confusability gate** — a repair is admissible only if its
notation is confusable with the observed glyphs. The LM proposes
and ranks; the solver proves; the image vetoes; the user confirms.
Proposals are never silently applied (K11; Stage-2 gate).

**Corpora — availability and licence verified in Track 3 §3.**
Shippable core: OpenScore Lieder (~1,356 works, CC0) + OpenScore
String Quartets (CC0); PDMX (254,077 scores, ICASSP 2025,
arXiv:2409.10831, CC BY — **only the 222,856-file
`no_license_conflict` subset**; 12.29% carry licence conflicts);
KernScores PD-filtered (per-file licences; some gated).
Research-only: DCMLab (CC BY-NC-SA 4.0) and When in Rome
(CC BY-SA 4.0) — harmony supervision and evaluation, never shipped
models. PrIMuS (87,678; licence unspecified — do not train shipped
models on it), DeepScoresV2 (CC BY 4.0, image side only). Lakh is
excluded for notation (no spelling; documented copyrighted content
despite its dataset licence). **Circularity warning:** homr was
trained on OpenScore material — Beethoven Op.18 is held out entire
from scorer training, and any OSSQ-OMR use carries a
training-overlap disclosure (§1, item 6).

**Evaluation plan (as amended by the skeptic).** Primary evidence =
real engine pairs (OLiMPiC gold; alignment-labelled real outputs),
never the injected set. Metrics: per-category OMR-NED + TEDn (with
the canonicaliser disclosed and pinned — Mayer et al., ICDAR 2024,
showed canonicalisation alone moved one system 59.7% → 38.8% TEDn),
MCR reported secondarily (§6), repair precision/recall, mean edit
size, calibration (ECE of ΔScore), and the human harm endpoint of
Claim R2-1 (reviewer false-acceptance of proposals). Ablations as
hypothesis tests: no-short-term-model (recall collapse predicted);
no-image-gate (harm rise predicted — the GER lesson: generative
error correction, arXiv:2309.15649, beats its N-best oracle but
over-corrects; confidence gating, arXiv:2407.21414, is the
mitigation — and in music, unlike text, the image retains a veto).

**The Urtext problem (central risk, stated on the claim).** A
plausibility model is a normaliser: it scores the common above the
true-but-rare, and an Urtext editor's whole job is defending the
true-but-rare. Mitigations, in order of strength: image veto >
short-term model (the piece's own usage outranks the corpus's) >
propose-don't-apply > harm rate as a gated first-class metric >
style conditioning. The residual risk is not eliminable and must be
surfaced in the UI: a PLAUSIBLE flag on a passage means "unusual
relative to model + piece", never "wrong".

---

## 5. Device directions, ranked by evidence

*Source: Track 4 (`round2/track4_devices.md`). Rule enforced: the
measured bottleneck comes first; the device second. Round-1 K12
stands except where explicitly noted.*

| Rank | Direction | Evidence | Verdict |
|---|---|---|---|
| 1 | **Persistent reference co-visibility** (fixed hanging-protocol layout; paged, not scrolled) | A−: translator switching (Teich et al.); screen/scroll meta-analysis (Delgado 2018); Krupinski 2017 bounds the accuracy claim | **Claim R2-4** — a layout guarantee, not a device |
| 2 | **Foot-pedal transport inside the listening loop** (play/pause/rewind-measure only; never approval, never mode-shifted) | B: Nápoles 2017 (N = 55 — playing while listening *reduces* detection, so hands must stay out); Marky et al. 2021, MobileHCI (n = 10 pianists — pedal page-turning = lowest interruption, low load). **No independent pedal-vs-keyboard RCT exists** (a trade review states this explicitly); vendor % figures rejected as UNVERIFIED | **Conditional revival — as a secondary variant inside Claim 4 only** (skeptic C-E: KILL as standalone). Revival condition for anything more: pilot eye-tracking showing keyboard transport measurably breaks the listening condition |
| 3 | **Pen-on-score for symbol correction** (ink gestures only, never GUI control) | B−: Sober-Mira et al. (pen-traced symbols <4% error); Miyao & Maruyama (97–98% recognition); Anthony, CHI 2005 (pen beats mouse for complex 2D notation). Vogel & Balakrishnan 2010 confines pen to ink gestures | Evidence proves *recognition feasibility*, not correction speed/accuracy — an unrun study, listed as an open direction, not a claim |
| 4 | **Non-dominant-hand jog wheel** | C+: Sherbondy 2005 (*Radiology*, n = 5), Atkins 2008 (n = 9) — preference/comfort wins, marginal-to-null performance. The circulating "15–20% productivity" figure is vendor lore — rejected | Not a claim; product polish at most |
| 5 | **Ergonomic load-spreading** | C as health claim (RSI prevalence in PACS users is real: 60.2%, Thompson 2014, n = 727 — retrospective, device-unspecific) / D as research claim | Duty-of-care in product design; never a research contribution |

**Still dead, with new reasons (not mere absence of evidence):**
**e-ink standalone** (D — fatigue evidence small-n and contradictory:
Benedetto 2013, n = 12, positive vs. Siegenthaler 2012 null; zero
comparison-accuracy evidence; survives only as a display variant
inside Claim R2-4) · **gaze input** (D — in every strong study gaze
is the *measurement instrument*, never validated input; it would
fight the reading channel itself; gaze remains valuable as an
evaluation instrument for Claims R2-4/4) · **haptics for approval**
(D — now dead on premise grounds too: OMR approval is
reversible/versioned, unlike the irreversible actions haptic
rituals protect) · **voice dictation** (D−, new kill — anti-evidence:
radiology ASR *creates* verification burden; 22% of final reports
with significant errors, Quint et al.; 35% post-sign-off, Pezzullo
et al. 2008).

**Cross-cutting warning (adopted):** satisfaction of search —
missing the second error after finding the first (58.3% → 48.1%
detection in a 2026 naturalistic study, *Cognitive Research:
Principles and Implications*, doi:10.1186/s41235-026-00750-w) — is
the best-documented accuracy failure in verification, and **no
device relieves it**. It is a software/protocol matter (Claim 5's
omission design). Any device claim smuggling it in is rejected on
sight.

---

## 6. Venue-fit map

*What each venue's reviewers will demand. Bars per Round-1 panel,
updated with Round-2 finds.*

| Claim | Primary venue | Secondary | What reviewers there will demand |
|---|---|---|---|
| R1 Claim 1 (detection profile, re-instrumented) | **ISMIR** | TENOR; SIGMUS (domestic version — no local prior art) | Real multi-engine corpora; per-type × per-part cells with honest CIs; OMR-NED-mirrored coding with kappa; MCR reported alongside TEDn/OMR-NED/F1 or a "why not MCR?" review; Thomae and MuRET-poster cited before a reviewer cites them at us |
| R1 Claim 2 (gating, relocated) | **ISMIR / TENOR** | CHI (only if the factorial is the centrepiece) | Thomae-style display as control (cited at n = 1 strength); false acceptance co-primary with time; process measures (was the source *consulted*?); Buçinca's no-AI arm |
| R1 Claim 3 (warrant labels) | **CHI** (transferable factorial) | ISMIR | Two-sided pre-registration; the harm endpoint reported as a result, not a limitation; Kim CHI 2025 engaged head-on |
| R1 Claim 4 (+ pedal variant) | **TENOR** | ISMIR; NIME (pedal variant as demo/system note only) | Signed, class-specific predictions; the Nápoles reversal replicated in polyphonic approval, not just cited |
| R1 Claim 5 (disagreement ordering) | **ISMIR** | DLfM | In-domain concessions (ISMIR 2011 / DLfM 2014 voting) cited; precision-degradation covariate modelled |
| R1 Claim 6 (log & self-audit) | **CSCW** | CHI | The no-log control with identical images; a null result published as a result |
| R2-1 (short-term model / PLAUSIBLE detection) | **ISMIR** | DLfM (system), TENOR | Real-pair evidence only (injected set = regression suite); the ablation as headline; reviewer-false-acceptance harm endpoint; licence-clean corpora with leakage disclosure; de Reuse & Fujinaga beaten, not ignored |
| R2-2 (multi-pass protocol) | **TENOR** | MEC (editorial-practice framing) | Equal-total-time design or instant rejection; the interaction, not the dose; per-page cost against P2 targets; Henle cited as design source, never as effect evidence |
| R2-3 (parallel-passage QA) | **WoRMS / DLfM** (workshop-grade, honestly) | ISMIR LBD | Precision on *intentional* variation as co-primary; real-output corpus |
| R2-4 (persistent reference) | **CHI** (if framed as comparison-work finding) / **Human Interface Society / SIGMUS** (domestic) | TENOR | Efficiency-primary endpoints; accuracy as non-inferiority; no satisfaction-of-search smuggling; Krupinski engaged, not waved at |
| Taxonomy + R1–R13 (expert practice transfer) | **MEC** | DLfM | Music-encoding reviewers will demand exactly what Track 2 supplies: primary practitioner sources, the Ross/Gould two-layer split, MOLA-format artefacts — and will punish any "error" coded from a contested convention (A6) |

**Sequencing (the programme as Round 2 leaves it):** Claim 1
(re-instrumented) → Claims 2/3/5 on its corpus → R2-2 and R2-4 in
parallel (protocol and layout share the corpus and the study pool)
→ R2-1 only if Claim 1's coherent-misread prevalence clears the bar
→ R2-3 whenever engineering time allows (it feeds Claim 1's corpus
either way). E07 is rebuilt as: OSSQ-OMR docking subset (leakage
disclosed) + SMB-overlapping subset + our own multi-engine real
outputs, four-metric reporting (F1 / OMR-NED / TEDn / MCR-secondary),
canonicalisation pinned and published.

---

## 7. Unverified / do-not-cite list (Round 2 additions)

- **OmniScore-Bench** and **MusiCorpus** — surfaced only via
  aggregator/mirror pages with future-dated-looking arXiv IDs;
  UNVERIFIED pending primary arXiv/OpenReview records (Track 1 §7).
- **Kim et al. CHI 2025 headline numbers** (21.8% → 17.2% → 31.8%) —
  from Track 1's verified-source notes but *not* independently
  re-verified by the Round-2 skeptic; re-check against the primary
  paper before the next claims revision.
- **Hanging-protocol −31% image-access figure** (Eur. J. Radiol.,
  via secondary summary) — partially verified; bracket it wherever
  it appears; never load-bearing.
- **Transcription-pedal and jog-wheel vendor statistics** (19%
  output / 53% EMG; 15–20% productivity) — untraceable; rejected.
- **de Reuse & Fujinaga gloss correction:** their training was
  substantially synthetic-*augmented*; evaluation was on real
  output. Cite it that way.
- Track 3's corpus figures (PDMX subset counts, OpenScore Lieder
  count) are marked VERIFIED / PARTIALLY VERIFIED per-corpus in
  `round2/track3_internal_model.md` §3/§7 — consult before citing.

*— Chair, Research Round 2. All verdicts are revisable on the
evidence specified per claim, and on nothing else.*
