# Track 3 — The Internal Model
## Research Round 2 — MusicXML OMR Studio

**Question:** What *internal musical model* would let the system score the local
plausibility of a passage (per voice / per part) and propose minimal-edit
repairs under hard constraints — principled, not heuristic?

**Motivating failure — EXP-001:** homr 1.0.0 on Beethoven Op.18 No.1 produced
*coherent misreads*: dotted figures flattened to even eighths. Durations and
notational types agreed with each other, measures still filled, so
internal-consistency QA (measure-fill, type/duration agreement) was blind.
The proof-gated repair layer (TADR) correctly refused to fire — it had no
*positive* evidence for any alternative. What was missing was not another
consistency check. It was a model of what the music itself probably *is*,
conditioned on style, metre, voice and neighbours, strong enough to say:
"even eighths here are grammatical but *improbable*; dotted figure is
probable, is a 1–2-symbol edit away, and satisfies every hard constraint."

This document: (§1) representations, (§2) plausibility scorers,
(§3) verified corpora, (§4) constraint / repair formalisms, (§5) **one
concrete proposal — PLAUSIBLE** — (§6) risks, (§7) sources with verification
status.

> Verification convention: **VERIFIED** = title/authors/venue/URL or DOI seen
> in a source retrieved in this round. **PARTIALLY VERIFIED** = existence and
> headline facts confirmed, some bibliographic detail from secondary source.
> **UNVERIFIED** = well-known in the field but not re-checked this round;
> do not cite externally without re-checking.

---

## 1. Score representations and their limits for modelling

The representation decides what the scorer can even *see*. A model over the
wrong tokenisation cannot learn dotted-vs-even rhythm as a stylistic choice.

### 1.1 MusicXML — interchange, not a model

- De facto interchange format; W3C Music Notation Community Group now
  maintains MusicXML (4.0 final report 2021-05-15; 4.1 in progress, ~84%
  roadmap at Dec 2026 per CG minutes — VERIFIED via W3C CG pages).
- **Limits for modelling (VERIFIED, W3C CG Agenda Discussion 2015, Kainhofer
  LAC 2010):**
  1. *MIDI legacy*: duration encoded as `<divisions>`-relative integers;
     sounding vs. written pitch/duration conflated in places; beginners —
     and models — must reconstruct rational durations.
  2. *Unitary work model*: one definitive text; no first-class variants,
     ossia, editorial alternatives. Exactly the structure a *repair
     hypothesis set* needs and MusicXML lacks.
  3. *Interchange scope*: does not encode all document information a full
     notation system needs; restricted largely to common Western notation.
  4. *Semantic ambiguity*: specification "sometimes unclear/ambiguous"
     (Kainhofer); same music encodable multiple valid ways (voice assignment,
     `<forward>`/`<backup>` cursor moves, chord vs. successive notes,
     implicit tuplets). Two semantically identical passages can have very
     different XML trees — poison for a naïve token LM and for TEDn (§4.3)
     unless canonicalised first.
  5. *Verbosity*: ~51× ABC for the same reel in one comparison (music-LLM
     tutorial, PARTIALLY VERIFIED) — context-expensive as LM input.
- **Verdict:** keep as I/O and interchange only. Never model on raw XML.

### 1.2 MEI (Music Encoding Initiative)

- XML framework for scholarly editions; covers logical, gestural, visual and
  analytical domains (Berndt et al., Audio Mostly 2018, meico — VERIFIED).
- Strengths: explicit variants/apparatus (`<app>`, `<choice>`), facsimile
  linkage, mensural/neumatic modules, FRBR-style metadata — the best
  existing vocabulary for "this reading vs. that reading."
- Limits: it is a *framework requiring a customisation (ODD profile)*, not
  one fixed schema; multiple valid encodings of e.g. beams; complexity and
  ambiguity make processing "expensive and laborious" (meico paper's own
  framing); sparse ML tooling. PrIMuS ships MEI (§3) but monophonic only.
- **Verdict:** borrow MEI's *apparatus idea* for representing repair
  alternatives/provenance internally; do not adopt MEI as the modelling
  representation in v1.

### 1.3 **kern + Humdrum — the analysis-native representation

- `**kern`: text, one spine (column) per part/voice, one row per time-point;
  simultaneous events share a row. Pitch spelling, duration, metre are
  explicit and compact (`4dd`, `8ff#L`). Designed for common-practice music.
- **Humdrum Toolkit / Humdrum Extras:** decades of analysis commands
  (harmonic, melodic, dissonance, pattern tools); KernScores site itself
  offers on-the-fly analyses and translations (Sapp, ISMIR 2005 — VERIFIED,
  https://archives.ismir.net/ismir2005/paper/000123.pdf).
- **KernScores:** Sapp 2005 reported >5M notes; current site/index claims
  ~108,703 files / ~7.8M notes (secondary index — PARTIALLY VERIFIED).
  Public-domain files openly downloadable; some copyrighted material is
  login-gated — licence is *per-file*, not blanket (VERIFIED from the 2005
  paper's access description).
- Limits: weak on layout, engraving, dynamics/articulation richness,
  cross-staff notation, complex tuplets/grace handling in downstream tools
  varies; spine splits/joins complicate a fixed-width tensor view.
- **Verdict:** **kern is the best *training-view* for a notation LM**:
  compact, spelling-aware, time-aligned across voices — vertical sonorities
  are literally rows. Use it (or a kern-derived tokenisation) as one scorer
  view, not as the canonical store.

### 1.4 MNX (W3C Music Notation Community Group)

- JSON-first successor-in-progress to MusicXML, developed by the W3C Music
  Notation CG (co-chairs incl. Adrian Holovaty, Michael Good lineage;
  spec at https://w3c.github.io/mnx/docs/, repo github.com/w3c/mnx —
  VERIFIED via W3C CG meeting notes through Dec 2026).
- Status Dec 2026: still a **working draft, pre-1.0**, actively changing
  (notehead shapes, tablature, layouts merged through late 2026); limited
  tool support; at least one editor (Veritura, announced 2026) uses it
  natively. No final CG report for MNX (final reports list only MusicXML
  4.0 / SMuFL — VERIFIED).
- Design wins over MusicXML: JSON, explicit sequences/events, saner time
  model. Modelling win: a cleaner canonical event graph is plausible.
- **Verdict:** track it, design the internal graph so an MNX importer is
  cheap, but **do not build on a moving pre-1.0 spec**.

### 1.5 Graph / event-based models — the right internal shape

- **music21 Streams** (Cuthbert & Ariza, ISMIR 2010 — VERIFIED): hierarchical
  + flat container model; objects know their context (offset, clef, key);
  avoids pitfalls of pure tree and pure event-list models. Excellent
  prototyping/analysis layer; Python object overhead and permissive
  invariants make it a poor *solver* representation by itself.
- **partitura** (Cancino-Chacón et al., ISMIR 2019 LBD; arXiv:2201.13144 —
  VERIFIED): timeline-based score model — notes, rests, slurs, measures,
  directions have explicit temporal scope; imports/exports MusicXML/MIDI;
  includes pitch-spelling, voice and key estimation. Explicit time is
  exactly what measure-fill and voice-leading constraints need.
- **Graph representations:** Simonetta et al., "Symbolic Music Similarity
  through a Graph-Based Representation," Audio Mostly 2018,
  DOI 10.1145/3243274.3243301 (VERIFIED): notes as nodes, horizontal
  (contrapuntal) + vertical (harmonic) + reduction-layer edges. The OMR
  field's own *notation graph* (detection → assembly, cf. OMR-NED /
  musicdiff lineage, §4.3) is the same instinct on the image side.
- **"Music notation as language" formalisations:** the ABC/**kern/MusicXML
  size-and-token comparison and the recent ABC-LM line (ChatMusician,
  Yuan et al. 2024; NotaGen; controlled LLM-adaptation study, ACL
  NLP4MuSA 2026 — PARTIALLY VERIFIED) show notation *is* routinely treated
  as a language — but almost always in **ABC**, because it is compact and
  folk-corpus-rich, not because ABC expresses polyphonic classical notation
  well. It does not: multi-voice ABC is an interleaving hack (NotaGen
  literally rearranges voices of a bar into one line). There is, to our
  knowledge this round, **no established, benchmarked LM over raw MusicXML
  tokens and none over MEI tokens** — a genuine gap, and a warning:
  tokenisation is a research decision, not a default.

**§1 conclusion:** Canonical internal form = **typed event graph**
(partitura-like timeline + Simonetta-style horizontal/vertical edges),
projected into *views* for scoring: (a) kern-like aligned token view,
(b) per-voice melodic view, (c) vertical sonority/harmony view.
MusicXML in/out; MEI-style apparatus for alternatives; MNX watched.

---

## 2. Probabilistic musical models usable as plausibility scorers

A scorer must return, for a *local window*, a calibrated
`log P(reading | context, style)` — and crucially a *difference* between the
OMR reading and a candidate repair. Four families, in increasing capacity
and decreasing interpretability:

### 2.1 n-gram / multiple-viewpoint models — IDyOM, Conklin (the baseline to beat)

- **Conklin & Witten (1995), Multiple Viewpoint Systems** (VERIFIED via
  Conklin 2013 fusion paper and Whorley & Conklin 2016): a viewpoint is a
  function mapping events to a transformed sequence (pitch, interval,
  duration, duration-ratio, scale-degree, linked viewpoints like
  `DurRatio ⊗ Interval`); each viewpoint carries an n-gram model; predictions
  are fused. This is the cleanest formalism we have for "score several
  *aspects* of a passage separately and combine."
- **IDyOM** — Pearce (2005; 2018), "Statistical learning and probabilistic
  prediction in music cognition," *Annals of the NY Academy of Sciences*
  2018 (VERIFIED): variable-order Markov (PPM-style) models over viewpoints,
  with a long-term model (trained on a corpus — e.g. 903 folk songs/chorales,
  50,867 notes in one reported configuration) and a short-term model trained
  incrementally *on the piece itself*; outputs per-note probability,
  information content `IC = −log₂ p`, and entropy. Validated against human
  expectation, segmentation, metre, complexity (Sauvé & Pearce, *Music
  Perception* 37(2), 2019, DOI 10.1525/MP.2019.37.2.165 — VERIFIED).
- **Why it matters here:** IDyOM's short-term model is precisely the weapon
  against EXP-001: a Beethoven quartet movement *repeats* its rhythmic
  figures. A flattened dotted figure will have high IC under the short-term
  model *of that movement* even if even-eighths are globally common. Global
  corpora alone cannot catch it; within-piece statistics can.
- Limits: originally melodic; polyphonic extensions exist but are less
  standard; variable-order Markov context is local; no hard constraints.

### 2.2 Harmony & voice-leading models — grammars, not just sequences

- **Rohrmeier (2007)**, "A generative grammar approach to diatonic harmonic
  structure," SMC 2007 (VERIFIED): phrase-structure grammar over functional
  harmony (key, function, scale-degree, surface), handling modulation and
  tonicisation — harmony is *hierarchical*, so a flat chord n-gram
  systematically mis-scores cadential and prolongational structure.
- **Harasim, Rohrmeier et al. / Jazz Harmony Treebank line:** PCFGs fitted to
  treebank analyses (150 jazz standards in the JHT as reported —
  PARTIALLY VERIFIED via secondary source).
- **Lieck, Harasim & Rohrmeier (2018)**, "Towards a Unified Model for
  Harmony and Voice Leading" (VERIFIED, poster/paper PDF): harmony is
  long-range and context-free-ish; voice leading is local and regular-ish;
  combining CFG × regular grammar is naïvely intractable, but their
  *intersection grammar* makes parsing/generation and corpus training
  efficient. This is the most principled published frame for scoring
  harmony and voice-leading *jointly* — the two things a repair must not
  break.
- **Voice-leading schemata / DCML programme** (Rohrmeier & Neuwirth,
  Volkswagen Foundation project 2018–2020 — VERIFIED): formalised schemata
  inferred at note level, evaluated on expert-annotated corpora (§3, DCMLab).
- **Constraint tradition:** Ebcioğlu (1988) — ~350-rule Bach-style
  harmoniser as constraint logic programming; Pachet & Roy's framing of
  harmonisation as CSP (variables = notes, domains = voice ranges,
  constraints = harmony rules) (VERIFIED via DeepBach paper's history and
  harmonisation survey). Schottstaedt (1984) Fux-based system precedes it.

### 2.3 Deep sequence models — powerful scorers, awkward citizens

- **Music Transformer** — Huang et al., ICLR 2019 (arXiv:1809.04281 —
  VERIFIED): relative-attention Transformer over Oore et al. MIDI-event
  tokens (388 types); SOTA perplexity on Piano-e-Competition and JSB
  Chorales at the time; captures long-range repetition. *As a scorer:* its
  log-likelihood is usable, but the tokenisation is performance-MIDI
  (NOTE_ON/OFF, TIME_SHIFT, VELOCITY) — **no spelling, no notation type,
  no dot, no beam, no voice**. The EXP-001 distinction (dotted vs. even) is
  representable only as timing, stripped of its notational identity.
- **DeepBach** — Hadjeres & Pachet, ICML 2017 (arXiv:1612.01010 —
  VERIFIED): dependency network + pseudo-Gibbs resampling of individual
  notes anywhere in the score, with *user-imposable positional constraints*
  (notes, rhythms, cadences). Architecturally the closest published model
  to "propose a local re-reading under constraints": non-sequential,
  steerable, per-voice conditional predictors. Caveat (noted in secondary
  analysis): per-voice conditionals need not define a consistent joint.
- **Coconet** — Huang et al. 2019 (Bach Doodle model — PARTIALLY VERIFIED):
  CNN trained to *complete partial scores* (orderless inpainting) — again
  the right shape for repair: mask the suspect window, sample completions,
  rank. Fixed-grid piano-roll-ish representation loses notation.
- **REMI** (Huang & Yang 2020) and REMI+BPE (Fradet et al. 2023) —
  PARTIALLY VERIFIED: bar/position/pitch/duration tokenisation restores
  metrical position, which TIME_SHIFT loses; BPE merges frequent event
  groups. A REMI-like, *notation-extended* tokenisation (add spelling,
  written duration + dots + tuplet ratio, voice, staff) is the pragmatic
  deep-scorer view.
- **Notation-text LMs:** ChatMusician (LLaMA-2 continued on MusicPile/ABC),
  NotaGen (516M, interleaved ABC, 1.6M pieces) — PARTIALLY VERIFIED. They
  prove ABC-LMs learn *something* musical; neither is validated as a
  *calibrated local plausibility scorer for classical polyphony*, and ABC
  is the wrong surface for string quartets.

### 2.4 The adjacent-domain analogy: OCR post-correction & ASR rescoring

- Classical ASR: acoustic model × LM rescoring of N-best lists — the LM
  never sees the signal, only hypotheses; gains are real but bounded by
  N-best diversity.
- **Generative Error Correction (GER)** — Chen et al. / Ma et al. line,
  "Generative Speech Recognition Error Correction with Large Language
  Models and Task-Activating Prompting," IEEE ASRU 2023
  (arXiv:2309.15649 — VERIFIED); HyPoradise benchmark: an LLM corrector can
  fix words *absent from every N-best hypothesis*, beating the N-best oracle
  — and the same literature documents **over-correction**: fluent rewrites
  of already-correct, unusual input.
- Confidence-gated correction (arXiv:2407.21414 — VERIFIED): only correct
  where first-pass confidence is low; measurably reduces introduced errors.
- OCR post-correction (fine-tuned small LMs): large CER/WER cuts on
  synthetic corruption, but an untuned general model *degrades* input
  (CER 0.075 → 0.189 in one documented HF model card — PARTIALLY VERIFIED),
  and digits/unrecoverable fields get fluently *hallucinated*.
- **Analogy:** OMR engine ≈ acoustic/OCR model; internal musical model ≈ LM;
  image evidence ≈ acoustic evidence. **Limits of the analogy, and they are
  load-bearing:** (1) text LMs correct toward *the language*; a music LM
  corrects toward *a style* — the "language" changes by composer, decade,
  even movement, hence style-conditioning + short-term adaptation are not
  optional. (2) In ASR the signal persists and can veto; in our pipeline the
  equivalent veto is *glyph/image evidence* — a repair must be scored
  jointly `P(music) × P(image | reading)`, never by the LM alone.
  (3) Music has *exact* hard structure (metre, voice ranges) that language
  lacks — a gift: repairs can be *proved* admissible, not just plausible.

---

## 3. Public corpora — availability & licence verified per corpus

| Corpus | Size / content | Format | Licence (as verified) | Use here |
|---|---|---|---|---|
| **KernScores** (Sapp, ISMIR 2005; kern.humdrum.org) | ~108k files, ~7.8M notes (current claim, PARTIAL); 2005: >5M notes | **kern (+ auto MIDI, MusicXML etc.) | Per-file: PD files open; some works login-gated — **filter required** | **kern LM training; Bach chorales; quartets |
| **PDMX** (Long, Novack, McAuley, Berg-Kirkpatrick, ICASSP 2025; arXiv:2409.10831; Zenodo DOI 10.5281/zenodo.13763756) | 254,077 scores, 6,250 h; `no_license_conflict` subset 222,856 | MusicXML/MXL + PDF + metadata | Dataset CC BY 4.0; underlying scores CC0/PD Mark; **12.29% have internal-vs-site licence conflicts — use the no-conflict subset** (VERIFIED, Zenodo v6 note) | Scale training for deep scorer; quality varies (crowd uploads) — filter by rating/dedup subsets as in paper |
| **OpenScore Lieder** (Gotham & Jonas 2022; github.com/OpenScore/Lieder) | ~1,356 19th-c. songs, voice+piano | MuseScore, MusicXML | **CC0 1.0** (VERIFIED) | Clean training + OMR eval (homr's own training data — beware leakage into homr eval!) |
| **OpenScore String Quartets** | ~122 quartets (secondary count, PARTIAL) | MuseScore, MusicXML | **CC0** (per OMR-Datasets listing) | **Target-domain training/eval — Beethoven Op.18 lives here; hold out Op.18 No.1 entirely** |
| **DCMLab corpora** (Hentschel et al., ISMIR 2021; Sci. Data 2025, DOI 10.1038/s41597-025-04976-z) | Per-composer annotated corpora (e.g. Corelli: 36 sonatas/149 movements) with expert harmony labels (DCML standard) | MuseScore 3 + TSV (notes/chords/harmonies/measures) | **CC BY-NC-SA 4.0** per corpus README (VERIFIED for Corelli & Frescobaldi) — **non-commercial: research use only, keep out of any shipped model weights pending legal review** | Harmony/voice-leading scorer supervision & evaluation |
| **When in Rome** (Gotham et al.; github.com/MarkGotham/When-in-Rome; ISMIR 2021 paper) | Meta-corpus: ~450 analyses / ~100k Roman numerals (2021); grew to >2,000 analyses / 1,500 works (later, PARTIAL) | RomanText + aligned scores | **CC BY-SA 4.0** for new content (VERIFIED via secondary) | Harmony-view ground truth; cadence/prolongation evaluation |
| **Bach chorales** (Riemenschneider, via KernScores / music21 corpus) | 371 chorales (standard count; 389 harmonisations incl. variants per DeepBach) | **kern, MusicXML, MIDI | Underlying music PD; encoding terms per source — treat as research use, verify per mirror (PARTIAL) | IDyOM/DeepBach-comparable baselines; voice-leading tests |
| **PrIMuS** (Calvo-Zaragoza & Rizo, Appl. Sci. 2018) | 87,678 monophonic incipits (RISM), rendered | Image + MEI + MIDI + agnostic/semantic encodings | **Licence unspecified** in OMR-Datasets audit (VERIFIED as unspecified) — research use; do not redistribute | Melodic-view pretraining only; monophonic — cannot teach polyphony |
| **DeepScores / DeepScoresV2** (Tuggener et al., ICPR 2018; Zenodo 4012193) | V1: 300k pages; V2: 255,385 images, 151M objects, 135 classes | Image + XML annotations | V2: **CC BY 4.0** (VERIFIED via OMR-Datasets); V1 unspecified | Image side only — glyph evidence model, not the musical LM |
| **Lakh MIDI (LMD)** (Raffel 2016) | 174,533 MIDI files | MIDI | Dataset CC BY 4.0 **but documented to contain copyrighted works** (PDMX paper, VERIFIED) | **Excluded from notation training** (no notation/spelling); at most melodic pretraining with rights risk — default: do not use |
| **Mutopia Project** (mutopiaproject.org) | 2,124 pieces (2024, Wikipedia — PARTIAL) | LilyPond source + PDF + MIDI | **Per-piece** PD / CC BY / CC BY-SA (VERIFIED as mixed) | Small, clean, per-piece-filtered supplement |
| MusDB | — | Audio | — | **Excluded by design** (audio, not notation) — listed only to close the question |

**Training-set recipe implied by the licences:** CC0/CC-BY core
(OpenScore Lieder + Quartets, PDMX `no_license_conflict` high-quality
subset, KernScores PD-filtered) for anything that ships; CC BY-NC-SA
(DCMLab) and CC BY-SA (When in Rome) restricted to *evaluation and
research-only scorer variants*, clearly segregated.

---

## 4. Constraint / repair formalisms

### 4.1 The repair problem, stated properly

Given reading `R` (from OMR), image evidence `E`, find

```
R* = argmin over R' of  EditCost(R, R')
     subject to  Hard(R') = true
                 ImageCompat(R', E) ≥ τ
                 ΔScore(R') = Score(R') − Score(R) ≥ δ
```

i.e. the *cheapest* edit that is (a) provably well-formed, (b) compatible
with the glyphs actually on the page, and (c) enough *more plausible* than
the original to justify touching it. All three gates are necessary; EXP-001
is what happens when gate (c) doesn't exist, and GER over-correction (§2.4)
is what happens when gates (a)/(b) don't exist.

### 4.2 Solvers with real precedents

- **CSP in music:** harmonisation-as-CSP is a 35-year tradition
  (Ebcioğlu's constraint-logic system; Pachet & Roy; Van Cauwelaert et al.,
  "Practical Uses of Constraint Programming in Music using Relation
  Domains," 2013 — VERIFIED). Voice range, exact measure fill, no parallel
  fifths/octaves (style-gated), chord completeness, tuplet arithmetic: all
  are finite-domain constraints over small windows — a measure or phrase,
  not a movement. CP-SAT / ILP over one window is tractable.
- **Weighted MaxSAT / Partial MaxSAT** (Li & Manyà, Handbook of
  Satisfiability 2nd ed. 2021 — VERIFIED): hard clauses = non-negotiable
  well-formedness; soft clauses = style preferences with weights ∝ scorer
  log-probability differences. This gives *optimal-under-the-model* repairs
  with a certificate, instead of greedy heuristic patching.
- **Program-repair analogy (labelled as analogy):** MaxSAT-based fault
  localisation + LLM synthesis in a CEGIS loop (Orvalho, Janota et al. 2024/
  2025, 1,431 student programs — VERIFIED) is structurally identical to our
  pipeline: solver localises the *minimal suspect set*, generative model
  proposes fills, verifier (test suite / hard constraints + image gate)
  accepts or returns a counterexample. Also DeepBach/Coconet (§2.3) are the
  in-domain precedents for *masked-window resampling* as the proposer.
- **Search strategy:** enumerate candidate edits by increasing edit cost
  (1 symbol, then 2, then a re-beamed/re-dotted figure) within the flagged
  window; score each with §2 ensemble; solve admissibility exactly. Windows
  are small (EXP-001's error is a 2-note figure), so exhaustive-with-pruning
  beats clever heuristics.

### 4.3 Edit-distance metrics for evaluation

- **SER (Symbol Error Rate):** Levenshtein over token sequences (ABC/LMX/
  kern). Fast, blind to structure and to semantic equivalence.
- **TEDn** — Mayer et al., ICDAR 2024 (OLiMPiC benchmark — VERIFIED):
  normalised tree-edit distance over MusicXML trees with `<note>` flattening;
  OLiMPiC = 1,493 scanned piano systems / 100 songs with gold MusicXML.
  Reference numbers: Zeus 18.40% TEDn-full / 17.72% SER. **Canonicalisation
  matters enormously** (one re-benchmark moved a system from 59.7% → 38.8%
  TEDn purely by canonical voice/chord ordering — VERIFIED) — report the
  canonicaliser with every TEDn number.
- **OMR-NED** — Martinez-Sevilla et al. 2025 (Sheet Music Benchmark —
  PARTIALLY VERIFIED): normalised edit distance with per-category breakdown
  (notes, beams, key/time, articulations) via musicdiff. The category
  breakdown is what lets us report *"rhythm-figure errors"* separately —
  the EXP-001 class — instead of drowning them in a global mean.
- For repair evaluation specifically, add: **repair precision** (accepted
  repairs that match ground truth / all accepted), **repair recall** on
  injected errors, **harm rate** (repairs applied to already-correct
  passages — the Urtext metric, §6), and **mean edit size** of accepted
  repairs (minimality audit).

---

## 5. THE PROPOSAL — **PLAUSIBLE**
### (Plausibility-scored, Logically-Admissible, User-Steered, Image-Bound Local Editing)

One architecture, four layers. Design rule: **the LM proposes and ranks;
it never decides alone. The solver proves; the image vetoes; the user
confirms anything above a whisper of doubt** — extending the project's
existing proof-gated TADR philosophy with the missing positive scorer.

#### Layer 0 — Canonical event graph (representation)
- Parse OMR MusicXML via partitura-style timeline into a typed graph:
  nodes = note/rest/chord events with *spelled* pitch, *written* duration
  (base + dots + tuplet ratio, as rationals), voice, staff, part, metrical
  position (rational offset within measure), beam/slur/tie edges,
  horizontal (same-voice successor) and vertical (simultaneity) edges.
- Every node keeps a link to its image evidence (glyph bounding boxes /
  OMR symbol confidences where the engine exposes them; homr segmentation
  provenance where it does not).
- Alternatives are stored MEI-apparatus-style: a repair never overwrites;
  it adds a reading with provenance (model, score delta, solver certificate).

#### Layer 1 — Hard-constraint layer (the proof gate, unchanged in spirit)
Exact, decidable, per-window checks — a repair failing any is inadmissible,
full stop:
- exact rational measure fill per voice (incl. tuplets, grace handling);
- pitch within part/voice range & clef-consistent spelling;
- tie/slur/beam integrity; no orphaned notation types;
- duration↔type↔dots↔beaming coherence (the checks EXP-001 *passed* —
  still necessary, just not sufficient);
- style-gated voice-leading prohibitions (parallel 5/8, voice crossing)
  as hard only where the target style's rules are categorical, else soft.

#### Layer 2 — Plausibility scorer (the new internal model)
An **ensemble of viewpoints**, Conklin-style, each returning per-event
log-probability / IC for a window; combined by a learned, calibrated fusion
(geometric-mean fusion is the published strong baseline):

1. **Melodic viewpoint (per voice):** variable-order Markov / IDyOM-style
   model over linked viewpoints (interval ⊗ scale-degree, duration-ratio),
   with **long-term model** trained on the CC0/CC-BY core (§3) *conditioned
   on style cluster* (composer/period/texture embedding from metadata) and
   a **short-term model** trained on the current work-so-far — the
   EXP-001 catcher: repeated figures make the true rhythm predictable
   *from the piece itself*.
2. **Rhythmic/metrical viewpoint:** n-gram model over (metrical position,
   written duration, dot, tuplet) per voice — scores "even eighths on
   beats 1–2 where the movement's figure inventory says dotted–short"
   as high-IC even when pitches are unremarkable.
3. **Vertical/harmony viewpoint:** chord-sequence model over sonority
   slices (root/function via a Rohrmeier-style PCFG parse where it
   succeeds; n-gram over chord labels as fallback), scored against
   When-in-Rome/DCML-style functional expectations; plus a Lieck-style
   local voice-leading cost between successive slices.
4. **Deep viewpoint (phase 2, optional):** a modest Transformer over a
   REMI-like *notation* tokenisation (bar, position, spelled pitch, written
   duration+dots+tuplet, voice) trained on PDMX-filtered + OpenScore;
   used only as one more fused viewpoint, never as sole scorer — its job
   is long-range repetition/form, the shallow models' blind spot.

Output per window: `Score(R)`, per-event IC profile, and the identity of
the viewpoint(s) driving any anomaly (explainability for the Review UI:
"flagged by rhythm viewpoint + short-term model," not "AI says so").

#### Layer 3 — Constrained minimal-edit proposer
- **Trigger:** window IC (any viewpoint, calibrated threshold) exceeds
  threshold *or* short-term/long-term models disagree sharply — disagreement
  is itself the coherent-misread signature.
- **Candidate generation:** (a) edit templates mined from real OMR
  confusions (dot deletion/addition, duration halving/doubling with
  compensating rest/note, beam regrouping, tie split/merge, accidental
  drop); (b) masked-window resampling in DeepBach/Coconet style from the
  melodic+rhythmic viewpoints for cases no template covers.
- **Selection:** Weighted Partial MaxSAT / CP-SAT per window: hard clauses
  = Layer 1; soft-clause weights = ΔScore from Layer 2 minus λ·EditCost;
  image-compat gate = candidate's notation types must be *confusable with*
  the observed glyphs under a confusion model (a dotted figure may repair
  to even eighths only if a dot-sized glyph could have been missed —
  estimated from engine confidences / glyph presence; where the engine
  gives no evidence API, require the dot region of the image to be
  re-examined by the vision side before acceptance — hand-off to Track 1/2).
- **Acceptance:** auto-propose (never auto-apply silently) iff
  `ΔScore ≥ δ`, edit cost ≤ 2 symbols (v1), solver certificate exists, and
  image gate passes. Everything else goes to the Review UI ranked by
  ΔScore, with the driving viewpoint named.

#### What it scores, concretely
Per voice/part, per window (1–2 measures): melodic IC, rhythmic IC,
vertical/harmony log-prob, voice-leading cost, and their calibrated
fusion — as *deltas between rival readings*, not absolute judgements.

#### Training data (from §3, licence-segregated)
- Shippable core: OpenScore Lieder (CC0), OpenScore Quartets (CC0),
  PDMX `no_license_conflict` + quality-filtered (CC BY), KernScores
  PD-filtered **kern.
- Research-only: DCMLab (CC BY-NC-SA) for harmony supervision, When in
  Rome (CC BY-SA) for functional labels — evaluation and non-shipped
  variants only.
- Synthetic corruption: apply the mined OMR confusion templates to clean
  scores to create (corrupted, clean) pairs — this, not generation quality,
  is the training signal for the proposer's ranking and for threshold
  calibration. Real-error validation on OLiMPiC gold pairs.

#### Evaluation design — built around the class internal QA cannot see
1. **Canonical test — coherent misreads:** inject EXP-001-class errors
   (dot-flattening, figure regularisation, consistent duration/type
   co-changes that preserve measure fill) into held-out OpenScore Quartets
   — **Beethoven Op.18 held out entire, Op.18 No.1 as the named regression
   case**. Success = flag + correct minimal repair proposed. Internal-QA
   baseline scores ~0 here by construction; PLAUSIBLE must beat an
   IDyOM-only baseline and a deep-LM-only baseline.
2. **Incoherent errors** (fill-breaking, type-mismatched): confirm no
   regression vs. existing QA/TADR.
3. **Harm test (Urtext):** run on *clean* scores incl. genuinely unusual
   passages (late-Beethoven-style irregularities, folk/modal material
   out-of-style) — harm rate (repairs proposed on correct text) must be
   near zero at the auto-propose threshold; report the full
   precision/recall-vs-threshold curve, not one operating point.
4. **Metrics:** per-category OMR-NED + TEDn (with canonicaliser disclosed),
   repair precision/recall, mean accepted edit size, calibration (ECE of
   ΔScore vs. empirical correctness).
5. **Ablations that must be run:** no-short-term-model (expect coherent-
   misread recall to collapse — that ablation *is* the EXP-001 hypothesis
   test); no-image-gate (expect harm rate to rise — the GER lesson);
   LM-only vs. solver-gated (expect minimality to degrade).

#### Named prior work it builds on / must beat
Builds on: Conklin & Witten MVS; Pearce IDyOM; Rohrmeier harmony grammar;
Lieck et al. intersection grammar; Hadjeres & Pachet DeepBach (steerable
resampling); Mayer et al. TEDn/OLiMPiC (evaluation); GER literature
(gating/over-correction). Must beat: (i) internal-consistency QA alone
(the incumbent), (ii) IDyOM-only flagging, (iii) a PDMX-trained Transformer
LM used as an unconstrained corrector (the "just rescore with an LM"
baseline — expected to win on recall, lose on harm rate; that contrast is
a publishable result either way).

---

## 6. Risks

1. **The Urtext problem (central risk).** Any plausibility model is a
   normaliser: it scores the *common* above the *true-but-rare*. Genuine
   unusual music — the passage an editor most must not "fix" — is exactly
   what a corpus model flags. Mitigations, in order of importance:
   image-evidence veto (the page outranks the corpus); short-term model
   (the piece's own usage outranks the corpus's); propose-don't-apply with
   named-viewpoint explanations; harm rate as a first-class, gated metric;
   style-conditioning so "unusual for Haydn" is not judged by Beethoven
   statistics. Residual risk remains real and must be stated in the UI.
2. **Style leakage / anachronism:** PDMX is crowd-sourced and mixed-era;
   an unfiltered LM learns MuseScore-user music, not 1800 Vienna.
   Mitigate with the quality/dedup subsets and style clusters; validate
   per-period.
3. **Corpus circularity:** homr was trained on OpenScore Lieder/Quartets —
   evaluating PLAUSIBLE's repairs of *homr output* on the same corpora
   inflates apparent performance. Hold out works; add OLiMPiC (independent
   pipeline) as external validation.
4. **Licence contamination:** DCML (NC-SA) / When in Rome (SA) leaking
   into shipped weights; PDMX's 12.29% licence-conflict files. Segregation
   in §3/§5 is a hard project rule, not a preference.
5. **Calibration theatre:** ΔScore thresholds tuned on synthetic corruptions
   may not transfer to real OMR error distributions (which are engine- and
   scan-dependent). Recalibrate per engine on real pairs before any
   auto-propose is enabled.
6. **Solver scope creep:** whole-movement MaxSAT is intractable and
   unnecessary; windows must stay at phrase scale, with cross-window
   consistency handled by the short-term model, not the solver.
7. **MNX/representation churn:** building the graph on MusicXML semantics
   imports MusicXML's ambiguities; canonicalisation (voice ordering,
   chord ordering, implicit-tuplet expansion) must be versioned and
   disclosed, as the TEDn canonicalisation episode (§4.3) proves.

---

## 7. Sources (verification status as of this round)

**Representations**
1. Sapp, C.S. "Online Database of Scores in the Humdrum File Format"
   (KernScores), *Proc. ISMIR 2005*. https://archives.ismir.net/ismir2005/paper/000123.pdf — VERIFIED.
2. W3C Music Notation Community Group pages & MNX WG minutes (2025–2026),
   https://www.w3.org/community/music-notation/ ; MNX spec
   https://w3c.github.io/mnx/docs/ — VERIFIED (status: MNX pre-1.0 draft;
   MusicXML 4.0 final report 2021-05-15).
3. W3C CG "Agenda Discussion" (2015) — MusicXML vs. MEI characteristics.
   https://www.w3.org/community/music-notation/wiki/Agenda_Discussion — VERIFIED.
4. Kainhofer, R. "A MusicXML Test Suite and a Discussion of Issues in
   MusicXML 2.0," *Linux Audio Conference 2010*. — VERIFIED (handout PDF).
5. Berndt, A., Waloschek, S., Hadjakos, A. "meico: A Converter Framework
   for Bridging the Gap between Digital Music Editions and its
   Applications," *Audio Mostly 2018*. — VERIFIED.
6. Cuthbert, M.S., Ariza, C. "music21: A Toolkit for Computer-Aided
   Musicology and Symbolic Music Data," *ISMIR 2010*; and "The music21
   Stream," *ISMIR 2011*. — VERIFIED (existence/abstracts).
7. Cancino-Chacón, C.E. et al. "partitura: A Python Package for Handling
   Symbolic Musical Data," *ISMIR 2019 LBD*; arXiv:2201.13144. — VERIFIED.
8. Simonetta, F., Carnovalini, F., Orio, N., Rodà, A. "Symbolic Music
   Similarity through a Graph-Based Representation," *Audio Mostly 2018*.
   DOI 10.1145/3243274.3243301 — VERIFIED.

**Probabilistic models**
9. Pearce, M.T. "Statistical learning and probabilistic prediction in
   music cognition: mechanisms of stylistic enculturation," *Annals of
   the NYAS* 2018 (IDyOM review). — VERIFIED.
10. Sauvé, S.A., Pearce, M.T. "Information-theoretic Modeling of Perceived
    Musical Complexity," *Music Perception* 37(2):165–178, 2019.
    DOI 10.1525/MP.2019.37.2.165 — VERIFIED.
11. Conklin, D., Witten, I.H. (1995) Multiple Viewpoint Systems — via
    Conklin, D. "Fusion functions for multiple viewpoints," *MML 2013*
    (ECML/PKDD workshop), and Whorley & Conklin (2016) — VERIFIED (secondary).
12. Rohrmeier, M. "A generative grammar approach to diatonic harmonic
    structure," *SMC 2007*. — VERIFIED.
13. Lieck, R., Harasim, D., Rohrmeier, M. "Towards a Unified Model for
    Harmony and Voice Leading" (intersection grammar), 2018. — VERIFIED.
14. Huang, C.-Z.A. et al. "Music Transformer: Generating Music with
    Long-Term Structure," *ICLR 2019*; arXiv:1809.04281. — VERIFIED.
15. Hadjeres, G., Pachet, F. "DeepBach: a Steerable Model for Bach
    Chorales Generation," *ICML 2017*; arXiv:1612.01010. — VERIFIED.
16. Huang, C.-Z.A. et al. Coconet / Bach Doodle (2019). — PARTIALLY VERIFIED.
17. Huang, Y.-S., Yang, Y.-H. REMI (2020); Fradet et al. BPE-for-REMI
    (2023). — PARTIALLY VERIFIED.
18. Yuan, R. et al. ChatMusician (2024); NotaGen (2025); "How Far Can
    Pretrained LLMs Go in Symbolic Music?" *NLP4MuSA 2026*,
    https://aclanthology.org/2026.nlp4musa-1.5.pdf — PARTIALLY VERIFIED.
19. Ma, R. et al. "Generative Speech Recognition Error Correction with
    Large Language Models and Task-Activating Prompting," *ASRU 2023*;
    arXiv:2309.15649. — VERIFIED.
20. "Towards interfacing LLMs with ASR systems using confidence measures
    and prompting," arXiv:2407.21414. — VERIFIED.

**Corpora**
21. Long, P., Novack, Z., McAuley, J., Berg-Kirkpatrick, T. "PDMX: A
    Large-Scale Public Domain MusicXML Dataset," *ICASSP 2025*;
    arXiv:2409.10831; Zenodo DOI 10.5281/zenodo.13763756. — VERIFIED
    (incl. licence-conflict subset warning, Zenodo v6).
22. Gotham, M., Jonas, P. OpenScore Lieder Corpus (2022), CC0,
    github.com/OpenScore/Lieder. — VERIFIED.
23. Hentschel, J. et al. DCMLab corpus initiative, *ISMIR 2021*;
    *Scientific Data* 12:685, 2025, DOI 10.1038/s41597-025-04976-z;
    per-corpus CC BY-NC-SA 4.0 (Corelli: 36 sonatas/149 movements,
    github.com/DCMLab/corelli). — VERIFIED.
24. Gotham, M. et al. "When in Rome" meta-corpus & "What if the 'When'
    Implies the 'What'?," *ISMIR 2021*; github.com/MarkGotham/When-in-Rome;
    CC BY-SA 4.0. — VERIFIED / PARTIALLY VERIFIED (growth figures).
25. Calvo-Zaragoza, J., Rizo, D. "End-to-End Neural Optical Music
    Recognition of Monophonic Scores" (PrIMuS), *Applied Sciences* 8(4):606,
    2018. 87,678 incipits; licence unspecified. — VERIFIED.
26. Tuggener, L. et al. "DeepScores," *ICPR 2018*; DeepScoresV2, Zenodo
    4012193, CC BY 4.0. — VERIFIED.
27. Raffel, C. Lakh MIDI Dataset (2016), CC BY 4.0 with documented
    copyrighted content. — VERIFIED (via PDMX comparison table).
28. Mutopia Project, mutopiaproject.org — per-piece PD/CC licences;
    2,124 pieces (2024). — PARTIALLY VERIFIED.

**Constraints & evaluation**
29. Van Cauwelaert, S., Gutiérrez Sabogal, G.A., Van Roy, P. "Practical
    Uses of Constraint Programming in Music using Relation Domains,"
    2013. — VERIFIED.
30. Li, C.M., Manyà, F. "MaxSAT, Hard and Soft Constraints," *Handbook of
    Satisfiability*, 2nd ed., IOS Press, 2021. — VERIFIED.
31. Orvalho, P., Janota, M. et al. "Counterexample Guided Program Repair
    Using Zero-Shot Learning and MaxSAT-based Fault Localization," 2024/25
    (analogy source, labelled as such). — VERIFIED.
32. Mayer, J. et al. OLiMPiC benchmark & TEDn, *ICDAR 2024* (1,493 systems;
    Zeus TEDn 18.40% / SER 17.72%). — VERIFIED (via benchmark report).
33. Martinez-Sevilla, J.C. et al. Sheet Music Benchmark & OMR-NED, 2025.
    — PARTIALLY VERIFIED.
34. Ebcioğlu, K. (1988) constraint-logic Bach harmoniser; Pachet & Roy
    harmonisation-as-CSP framing. — VERIFIED (secondary, via DeepBach &
    harmonisation literature).

*End of Track 3 notes.*
