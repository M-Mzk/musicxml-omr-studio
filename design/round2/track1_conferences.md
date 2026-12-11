# Round 2 — Track 1: Conference Sweep

*Literature-research subagent notes, 2026-12-11. Scope: venues Round 1 did
not systematically cover — ISMIR (incl. 2025/2026 and late-breaking),
TENOR, Music Encoding Conference (MEC), DLfM, WoRMS, ICMC/NIME (negative
results noted), CHI/UIST/CSCW verification-of-AI-output work, IEEE VIS
uncertainty visualisation, and Japanese venues (IPSJ SIGMUS /
情報処理学会論文誌, ヒューマンインタフェース学会). Plus OMR
datasets/benchmarks and engine error-structure work.*

*Verification rule applied: every entry below was returned by a live web
search in this session with a resolvable URL/DOI. Where a DOI was not
seen in a source, only the URL is given. Two items are explicitly marked
UNVERIFIED at the end and should not be cited until checked.*

*Headline verdict up front: **No controlled study of patch-approval /
OMR correction UI with human detection outcomes was found in any venue
swept — Round 1 Claim 1's "no controlled study exists" survives.** But
the sweep found (i) two timed human-correction studies in OMR itself
(Thomae et al. 2022; Rizo et al. 2021) that Round 1's claims must now
cite as the nearest neighbours and as baseline methodology, (ii) a new
2026 metric (MCR) explicitly validated against human correction effort
that competes with TEDn/OMR-NED as our endpoint, and (iii) CHI 2025
evidence (Kim et al.) that is the strongest external support yet for
Claim 2's gating-over-display logic — and a direct warning for Claim 3.*

---

## 1. Notation / score correction interfaces (OMR human-in-the-loop)

### 1.1 Chen & Raphael — Ceres / human-directed OMR (the line Round 1 knew, now fully pinned)

- **"CERES: An Interactive Optical Music Recognition System"** — Liang
  Chen, Christopher Raphael. ISMIR 2015, Late-Breaking/Demo.
  https://ismir2015.ismir.net/LBD/LBD10.pdf
- **"Optical Music Recognition with Human-Labeled Constraints"** —
  Liang Chen, Erik Stolterman, Yucong Jiang, Christopher Raphael, Rong
  Jin. CHI 2014 Extended Abstracts.
  (PDF seen at http://www.doc.gold.ac.uk/~mas02mg/HCML2016/HCML2016_paper_3.pdf)
- **"Human-Directed Optical Music Recognition"** — Liang Chen,
  Christopher Raphael. IS&T Electronic Imaging / Document Recognition
  and Retrieval XXIII, 2016.
  https://library.imaging.org/admin/apis/public/api/ist/website/downloadArticle/ei/28/17/art00003
- **"Human-Interactive Optical Music Recognition"** — Liang Chen, Erik
  Stolterman, Christopher Raphael. ISMIR 2016 (listed in proceedings,
  Oral session 3: Users). https://ismir2016.ismir.net/event/proceedings/index.html
- **"Optical Music Recognition and Human-in-the-loop Computation"** —
  Liang Chen, Christopher Raphael. In *Proc. 1st Int. Workshop on
  Reading Music Systems (WoRMS)*, Paris, 2018, pp. 11–12 (proceedings:
  https://arxiv.org/pdf/2301.10062).

What it did: the user supplies *constraints during* recognition (click a
pixel → "staff line", label a region "reuse"/"white space"); the engine
re-solves as constrained optimisation. Human-Directed reports a
"significant speed up compared to purely human-driven correction."
What it means for us: **supports / does not threaten.** This is the
closest prior correction-interface line in OMR, and it is a
*constraint-injection* paradigm, not patch approval, with no per-error-type
detection measurement, no false-acceptance endpoint, no prevalence
manipulation. It strengthens Claim 1's gap statement but must be cited
as the field's canonical interactive-OMR precedent — a reviewer *will*
know it. Note its evaluation is time-only; our cost-to-correct endpoint
family is strictly richer.

### 1.2 Thomae, Cumming & Fujinaga — counterpoint error-detection (ISMIR 2022) ⚠️ nearest controlled neighbour

- **"Counterpoint Error-Detection Tools for Optical Music Recognition
  of Renaissance Polyphonic Music"** — Martha E. Thomae, Julie E.
  Cumming, Ichiro Fujinaga. ISMIR 2022, pp. 501–508.
  https://archives.ismir.net/ismir2022/paper/000060.pdf (via mirror in
  search results)

What it did: editors corrected OMR output (MuRET, mensural notation)
with vs. without automatic rule-based flagging (illegal dissonances per
Renaissance counterpoint rules). Result, per abstract: marking illegal
dissonances made editorial correction **more efficient — reduced time
and improved accuracy** — and caught OMR errors that had passed
undetected through an earlier pipeline stage.
What it means for us: **partially threatens Claim 2's framing;
methodology to adopt.** This *is* a controlled comparison of
"deterministic QA flagging on/off" in real OMR correction, with time +
accuracy endpoints — the closest existing study to our QA-flag value
proposition. It does NOT test gating vs. display, patch approval, or
warrant labels, so Claims 2/3 survive; but any paper we write must cite
it as prior evidence that *rule-flag display already helps*, which raises
our bar: Claim 2's display-only arm is now the known-good baseline, and
the gate must beat *it*, not a no-flag control. Also directly supports
the project's "deterministic QA localises uncertainty" thesis with
in-domain evidence.

### 1.3 Rizo et al. — OMR-assisted transcription case study (ISMIR 2021) ⚠️ time-baseline prior

- **"OMR-Assisted Transcription: A Case Study with Early Prints"** —
  David Rizo, José M. Iñesta, Jorge Calvo-Zaragoza (full author list to
  confirm from PDF). ISMIR 2021.
  https://archives.ismir.net/ismir2021/paper/000003.pdf

What it did: measured average transcription time per page across
pipelines (manual vs. OMR-assisted with MuRET and other tools) on
mensural early prints, explicitly asking whether correction time is
compensated by OMR assistance vs. fully manual transcription.
What it means for us: **threatens P2's novelty wording; methodology to
adopt.** Round 1 (K-record) said the only existing per-page figures were
"vendor assumptions, explicitly not measurements." That is no longer
safe: this is a *measured* academic time-per-page comparison including a
manual baseline. P2's study design should adopt its pipeline-comparison
structure and cite its numbers as the prior measured baseline for
early-notation repertoire (not for CWMN ensemble scores — the gap for
our repertoire class remains).

### 1.4 de Reuse & Fujinaga — Transformer "spellchecker" for OMR errors (ISMIR 2022)

- **"A Transformer-Based 'Spellchecker' for Detecting Errors in OMR
  Output"** — Timothy de Reuse, Ichiro Fujinaga. ISMIR 2022,
  pp. 789–796. https://ismir2022program.ismir.net/poster_134.html

What it did: trained a Transformer to classify each symbol of real
PhotoScore output (Mendelssohn string quartets, ground truth via
Needleman–Wunsch alignment against corrected scores) as
correct/erroneous. Best: **99% recall at ~50% precision** on raw output;
precision collapses to ~10% on partially corrected output (low
prevalence). Errors were defined by alignment edit operations
(insert/delete/replace) — an explicit OMR error taxonomy in operation.
What it means for us: **supports Claims 1 & 5; quantitative warning.**
(a) It is the published proof that "highlight the musically unlikely"
is prior art as a *detector* — we already concede detection mechanisms;
fine. (b) Its prevalence collapse (50% → 10% precision as errors are
removed) is in-domain empirical backing for Round 1's insistence that
wrong-patch prevalence must be a *manipulated variable*, and for Claim
5's quiet-item problem: as review proceeds, the flag stream gets
progressively less trustworthy. (c) Its alignment-derived error labels
are a reusable recipe for building Claim 1's corpus from real engine
output + human corrections.

### 1.5 MuRET line — Rizo (DLfM 2018) and Maciá et al. (DLfM 2025)

- **"MuRET — Music Recognition, Encoding, and Transcription"** — David
  Rizo. DLfM 2018 (5th Int. Conf. on Digital Libraries for Musicology).
  https://www.academia.edu/68094254/MuRET
- **"How Graphic Design Enables New Capabilities in MuRET"** — Marina
  Maciá, David Rizo, Javier Sanchis. DLfM 2025 poster.
  https://dlfm.web.ox.ac.uk/sites/default/files/dlfm/documents/media/2025-poster-macia.pdf

What they did: MuRET is the Alicante group's staged transcription tool
(document analysis → symbol recognition → notation → encoding) with
human correction after each automatic stage and side-by-side
image/encoding comparison. The 2025 poster reports, verbatim in
substance: **users say they spend most of their time *finding* errors**;
developers can extract model confidence to guide correction; the poster
proposes confidence-threshold visualisations (nested-square page glyphs,
radial confidence plots) — and states user testing of the UX impact is
*ongoing/future work*.
What it means for us: **strongly supports the product thesis; no
threat.** The field's main correction tool independently names
*error-finding* (not error-fixing) as the dominant cost — exactly our
located-uncertainty wedge — and, as of DLfM 2025, has **not yet run the
user study** on confidence-guided correction. That study-shaped hole is
precisely Claims 1–3. Cite the poster as field-internal motivation.

### 1.6 Crowdsourced / distributed correction — Saitis et al. (DLfM 2014); Padilla et al. (DLfM 2014)

- **"Correcting Large-Scale OMR Data with Crowdsourcing"** —
  Charalampos Saitis, Andrew Hankinson, Ichiro Fujinaga. DLfM 2014,
  pp. 88–90. https://dl.acm.org/author/Fujinaga%2C+Ichiro (ACM DL
  author listing; PDF via ResearchGate link in search results)
- **"Improving OMR for Digital Music Libraries with Multiple
  Recognisers and Multiple Sources"** — Victor Padilla, Alan Marsden,
  Alex McLean, Kia Ng. DLfM 2014.
  https://eprints.whiterose.ac.uk/81918/
- Also: **"Using Sequence Alignment and Voting to Improve Optical
  Music Recognition from Multiple Recognizers"** — (ISMIR 2011).
  https://archives.ismir.net/ismir2011/paper/000093.pdf

What they did: Saitis et al. is a position/challenge paper on
crowd correction for SIMSSA (engagement, contributor reliability
evaluation — no results). Padilla et al. combine multiple recognisers
by bar-level ranking, symbol alignment + voting, and gap detection.
ISMIR 2011 does multiple-sequence alignment + majority voting over 4
commercial engines on 49 pages: ensemble beat each engine on average
but significantly beat only 2 of 4.
What it means for us: **supports Claim 5's concession.** Multi-engine
voting/disagreement is 2011–2014 prior art in OMR itself (not just QBC
in ML) — our RESEARCH_CLAIMS already concedes the algorithm; these are
the in-domain citations to use. Neither measures the *human reviewer's*
behaviour under disagreement ordering, so Claim 5's behavioural residue
is intact.

### 1.7 mei-friend — the "last mile of encoding" editor (MEC 2021 / JOSS 2024)

- **"Alleviating the Last Mile of Encoding: The mei-friend Package for
  the Atom Text Editor"** — Werner Goebl, David M. Weigl. *Music
  Encoding Conference Proceedings 2021*, pp. 31–39, 2022.
  DOI: 10.17613/45ag-v044. Later: "Mei-Friend: An Interactive Web-Based
  Editor for Digital Music Encodings", *Journal of Open Source
  Software* 9(98): 6002, 2024.

What it did: editor support for the manual correction/validation that
OMR and format-conversion output "rarely achieves sufficient quality"
without; evaluation is responsiveness on large files, not human error
detection.
What it means for us: **supports.** MEC's own tooling literature
confirms hand correction as the accepted final stage and offers no
detection/verification science. Also a venue signal: MEC publishes
tooling papers without user studies — a low-bar secondary venue for our
infrastructure (P1) paper, not for the claims.

### 1.8 ISMIR 2026 late-breaking: browser-based human-in-the-loop OMR

- **"A Lightweight Browser-Based Optical Music Recognition Tool for
  Late-Medieval Plainchant Sources"** — ISMIR 2026 Late-Breaking/Demo.
  https://ismir2026program.ismir.net/lbd_639.html

What it did: in-browser OMR for plainchant with a human-in-the-loop
workflow (region detection → transcription → review → correction →
MEI export), recognition running client-side.
What it means for us: **supports / competitive signal.** Even 2026 LBD
work presents review/correction as a *workflow feature*, with no
measurement of reviewer detection. The demo-with-review-UI format is
now an established ISMIR LBD genre — our GitHub Pages demo fits it, but
novelty there is zero; the measured claims remain the differentiator.

---

## 2. Expert verification / proofreading of AI output (CHI / CSCW / VIS)

### 2.1 Kim et al. — explanations vs. sources vs. inconsistencies (CHI 2025) ⚠️ most important CHI find

- **"Fostering Appropriate Reliance on Large Language Models: The Role
  of Explanations, Sources, and Inconsistencies"** — Sunnie S. Y. Kim,
  Jennifer Wortman Vaughan, Q. Vera Liao, Tania Lombrozo, Olga
  Russakovsky. CHI 2025. arXiv:2502.08554.
  https://arxiv.org/abs/2502.08554v1

What it did: think-aloud study (N=16) + large pre-registered controlled
experiment (N=308), 2×2×2 within-subjects (explanation × sources ×
answer correctness). Findings: **explanations increase reliance on both
correct and incorrect answers** (accuracy on wrong answers fell 21.8% →
17.2% with an explanation); **providing sources raised accuracy on
wrong answers to 31.8%**; inconsistencies in explanations also reduced
overreliance (agreement with wrong answers 69.7% vs. 83.3%). Most
participants never clicked a source link.
What it means for us: **supports Claim 2, sharpens Claim 3 — cite in
both.** This is the Fok & Weld distinction with fresh, pre-registered,
large-N evidence: *displayed* evidence that requires a click mostly
isn't clicked, while fluent rationales actively harm discrimination.
That is the strongest external argument that Claim 2's *gate* (forced
verification act) rather than crop *display* is the right independent
variable. For Claim 3: it predicts warrant *labels* (a form of
explanation) will behave like explanations — raising acceptance
regardless of correctness — which is exactly Claim 3's pre-registered
harm cell for RULE-PROOF. Claim 3's two-sided design is vindicated;
consider adding a Kim-style "sources actually opened" process measure
to Claim 2 (gate compliance ≠ looking).

### 2.2 Vasconcelos et al. — cost-benefit account of when XAI works (CHI TRAIT 2022)

- **"When Do XAI Methods Work? A Cost-Benefit Approach to Human-AI
  Collaboration"** — Helena Vasconcelos, Matthew Jörke, Madeleine
  Grunde-McLaughlin, Ranjay Krishna, Tobias Gerstenberg, Michael S.
  Bernstein. CHI 2022 workshop (TRAIT) paper; N=340.
  https://chi-trait.github.io/papers/2022/CHI_TRAIT_2022_Paper_44.pdf
  (Note: the PDF's ACM reference block carries a placeholder DOI —
  do not cite a DOI for this one.)

What it did: manipulated task difficulty; overreliance arises when the
effort to *verify* the AI's answer is high relative to doing the task
manually; XAI reduced overreliance only on difficult tasks where
verification was comparatively cheap.
What it means for us: **methodology to adopt for Claim 2.** It gives a
mechanistic prediction for when our gate will pay: gating helps iff
crop-checking is cheaper than re-deriving the patch from scratch —
i.e., gate design should minimise verification cost (tight crops,
synchronised highlighting), and the study should measure verification
cost as a covariate. Also predicts a null for easy patches — pre-register
a difficulty interaction rather than discovering it post hoc.

### 2.3 Hullman et al. — how uncertainty visualisations are (mis)evaluated (IEEE VIS / TVCG 2019)

- **"In Pursuit of Error: A Survey of Uncertainty Visualization
  Evaluation"** — Jessica Hullman, Xiaoli Qiao, Michael Correll, Alex
  Kale, Matthew Kay. *IEEE Transactions on Visualization and Computer
  Graphics* 25(1): 903–913, 2019 (Proc. InfoVis 2018).
  https://mucollective.northwestern.edu/project/uncertainty-eval-survey

What it did: taxonomy of 372 evaluation paths across 86 uncertainty-viz
user studies; found the field over-relies on performance/satisfaction
measures that assume statistically predictable judgement, and under-
measures decision quality.
What it means for us: **methodology to adopt (Claims 2/3/5).** Our
uncertainty displays (confidence, warrant type, disagreement) are
uncertainty visualisations; Hullman's taxonomy is the citation a VIS-
literate reviewer will demand, and its warning — measure *decision
quality* (false acceptance), not satisfaction — is already our endpoint
choice. Use its six-level taxonomy to structure our evaluation section.
No VIS work found that studies uncertainty display for *symbolic
artifact verification* — the transfer gap remains ours to fill.

### 2.4 Negative results from this sweep (recorded so nobody re-searches)

- **UIST / CSCW (2023–2026 queries):** no study of verification of
  structured/symbolic AI output (scores, code-like artifacts) with
  false-acceptance endpoints beyond what Round 1 already had
  (Buçinca CSCW 2021 remains the forcing-functions anchor). CSCW's
  recent human-AI error work is LLM-text-centric (cf. Kim et al. §2.1).
- **ICMC / NIME:** no OMR-correction or score-proofreading user studies
  found; these venues' notation work is performance/composition
  tooling. Safe to state the sweep covered them with no hits.
- **ヒューマンインタフェース学会 (Human Interface Society):** current
  proceedings include AI-trust/納得感 work (e.g. "AIによる面接評価は
  信頼されうるか" — trust in AI interview evaluation), but nothing on
  notation, proofreading, or verification of generated artifacts. No
  threat; also no domestic HCI ally venue paper to cite.

---

## 3. OMR evaluation methodology & metrics (the fast-moving front)

### 3.1 Hajič et al. — standard testbed & cost-to-correct (ISMIR 2016; WoRMS 2018)

- **"Further Steps Towards a Standard Testbed for Optical Music
  Recognition"** — Jan Hajič jr., Jiří Novotný, Pavel Pecina, Jaroslav
  Pokorný. ISMIR 2016, pp. 157–163. DOI: 10.5281/zenodo.1418161.
- **"A Case for Intrinsic Evaluation of Optical Music Recognition"** —
  Jan Hajič jr. WoRMS 2018, pp. 15–16 (proceedings
  https://arxiv.org/pdf/2301.10062).

What they did: built a corpus of **1,000+ qualified relative
cost-to-correct judgements** and assessed automated MusicXML metrics
against them — the origin of TEDn-with-`<note>`-flattening as the metric
best matching human editors (as recounted in LEGATO, §3.4).
What it means for us: already our endpoint family's source (Round 1
cited it); the sweep confirms there is **no newer human-judgement corpus
superseding it until MCR (§3.2)** — a decade-old, ~1k-judgement corpus
is still the field's ground truth for "what correction costs." That is
both our licence and our opportunity: Claim 1's profile would be the
first *detection-side* human dataset to sit beside Hajič's
*correction-cost-side* one.

### 3.2 Hornbogen & Valentin — Musical Correction Rate, MCR (ISMIR 2026) ⚠️ new competitor metric

- **"Measure for Measure: Reliable Evaluation and a New State of the
  Art for Full-Page Optical Music Recognition"** — Tobias Hornbogen,
  Josef Valentin. ISMIR 2026.
  https://ismir2026program.ismir.net/poster_520.html

What it did: introduces **MCR**, a format-native metric parsing
**kern, ABC and MusicXML directly, aligning at measure level and
scoring individual notes, each error localised to a specific note**;
in a human study of **46 samples**, MCR tracks *estimated correction
effort* more closely than existing metrics. (Reviewers on the
programme site flag the obvious circularity risk: the SOTA claims rest
heavily on the authors' own new metric.)
What it means for us: **methodology to adopt + cite defensively.**
MCR is the first metric since TEDn designed around *localised,
correction-effort-validated* error — conceptually adjacent to our
located-uncertainty thesis, and a 2026 ISMIR reviewer will ask why we
didn't use it. Recommendation: report MCR alongside TEDn/OMR-NED in
EXP-series scoring once its code is public; do NOT make it primary
until independently replicated (the self-metric concern is on the
public record). Its 46-sample human validation also sets the bar our
Claim 1 corpus must clear on human-judgement scale.

### 3.3 Martinez-Sevilla et al. — Sheet Music Benchmark & OMR-NED (ISMIR 2025)

- **"Sheet Music Benchmark: Standardized Optical Music Recognition
  Evaluation"** — Juan C. Martinez-Sevilla, Joan Cerveto-Serrano,
  Noelia Luna, Greg Chapman, Craig Sapp, David Rizo, Jorge
  Calvo-Zaragoza. ISMIR 2025 (Daejeon). arXiv:2506.10488.
  https://arxiv.org/abs/2506.10488v3 ·
  https://zenodo.org/records/17811446

What it did: SMB = 685 full pages across textures (monophony,
pianoform, **quartet**, others) in **kern; OMR-NED = normalised edit
distance over SER with **per-category error breakdown** (note heads,
beams, pitches, accidentals, …).
What it means for us: **methodology to adopt.** OMR-NED's category-wise
breakdown is the ready-made *engine-side* error taxonomy to mirror in
Claim 1's *human-side* detection profile (same categories → the
engine-failure map and human-miss map become directly comparable, cell
by cell). SMB is now the field-standard full-page benchmark (both
LEGATO and MCR frame themselves against it); our E07 gold set should
include an SMB-overlapping subset for comparability even though our
primary corpus is ensemble CWMN.

### 3.4 Mayer et al. — OLiMPiC & TEDn (ICDAR 2024)

- **"Practical End-to-End Optical Music Recognition for Pianoform
  Music"** — Jiří Mayer, Milan Straka, Jan Hajič jr., Pavel Pecina.
  ICDAR 2024 (LNCS). arXiv:2403.13763.
  https://arxiv.org/html/2403.13763v1/ · dataset
  http://hdl.handle.net/11234/1-5419 (CC BY-SA)

What it did: OLiMPiC = 1,493 scanned piano systems (IMSLP/OpenScore
Lieder) with hand-made MusicXML gold; defines LMX (Linearized
MusicXML) and the TEDn evaluation protocol (full vs. LMX-restricted),
explicitly chosen because TEDn "better correlates with the preferences
of human editors."
What it means for us: **methodology to adopt.** TEDn's canonicalisation
sensitivity is a live pitfall — third-party re-scoring (PlayableNotes'
public OLiMPiC run) shows TEDn swings wildly without identical
canonicalisation (chord sorting, voice ordering). Our compare.py must
pin and publish its canonicalisation, or our F1/TEDn numbers will not
be reproducible. Cite their scorer rather than reimplementing silently.

### 3.5 Kim et al. — OSSQ-OMR, first multi-part (quartet) benchmark (ISMIR 2026) ⚠️ directly on our repertoire

- **"A Dataset and Benchmark for Optical Music Recognition of String
  Quartet Scores"** — Dongmin Kim, Brian Liu, Jose J. Valero-Mas,
  Dasaem Jeong. ISMIR 2026. arXiv:2608.10978.
  https://arxiv.org/abs/2608.10978 ·
  https://ismir2026program.ismir.net/poster_60.html

What it did: OSSQ-OMR = 24,544 system / 98,172 staff images from 116
string-quartet scores (OpenScore String Quartet × IMSLP scans, visually
aligned), in LMXE/**kern/ABC; baselines reach OMR-NED 3.6% (synthetic)
and 5.9% (scanned); encoding/segmentation choices dominate, and the
LSTM baseline degrades ~2.6× less on scans than the Transformer one.
What it means for us: **major methodology/resource find; mild threat
to EXP-001's framing.** There is now a public, aligned, multi-part
benchmark in *exactly* EXP-001's genre (string quartet) — E07's gold
set should be built on / aligned with OSSQ-OMR instead of only
hand-rolled excerpts, and per-part error reporting can be validated
against its per-staff splits. It also means "first multi-part OMR
dataset" claims belong to Kim et al. (2026), not to us — our novelty
stays on the human-detection side, where OSSQ-OMR has no data at all.

### 3.6 Yang et al. — LEGATO (ICLR 2026)

- **"LEGATO: Large-Scale End-to-End Generalizable Approach to Typeset
  OMR"** — Guang Yang, Victoria Ebert, Nazif Can Tamer, Brian Siyuan
  Zheng, Luiza Amador Pozzobon, Noah A. Smith. ICLR 2026.
  arXiv:2506.19065. https://arxiv.org/abs/2506.19065 ·
  https://iclr.cc/virtual/2026/poster/10009474

What it did: first large-scale pretrained full-/multi-page typeset OMR
(Llama-3.2-11B-Vision encoder + ABC decoder, PDMX-Synth 214k+ images);
reports **68% absolute TEDn and 47.6% OMR-NED error reduction** vs.
prior SOTA on its most realistic set; evaluates with the full metric
stack (SER, TEDn, TEDn-convert, OMR-NED via musicdiff).
What it means for us: **supports the thesis; recalibrates expectations.**
Engine quality is jumping — which per our own falsification condition
(§1 of RESEARCH_CLAIMS) raises the question of whether located
uncertainty still buys anything. LEGATO's own numbers answer it
partially: even its best sets retain double-digit TEDn/OMR-NED, and its
evaluation is entirely engine-side. Also practical: LEGATO's released
evaluation code (SER/TEDn/OMR-NED scripts) is the most current
open implementation stack to reuse. (Disambiguation per project
memory: this LEGATO ≠ "Legato2", the audio→MIDI tool.)

### 3.7 Dataset canon (verified citations for the E07 bibliography)

- **PrIMuS / Camera-PrIMuS** — Jorge Calvo-Zaragoza, David Rizo,
  "Camera-PrIMuS: Neural End-to-End Optical Music Recognition on
  Realistic Monophonic Scores", ISMIR 2018, pp. 248–255. 87,678
  monophonic incipits (RISM). https://grfia.dlsi.ua.es/primus/
- **MUSCIMA++** — Jan Hajič jr., Pavel Pecina, "The MUSCIMA++ Dataset
  for Handwritten Optical Music Recognition", ICDAR 2017, pp. 39–46.
  DOI: 10.1109/ICDAR.2017.16.
- **DeepScores** — Lukas Tuggener, Ismail Elezi, Jürgen Schmidhuber,
  Marcello Pelillo, Thilo Stadelmann, "DeepScores — A Dataset for
  Segmentation, Detection and Classification of Tiny Objects", ICPR
  2018. DOI: 10.21256/zhaw-4255. (300k synthetic pages; detection only,
  no end-to-end ground truth.)
- **DoReMi** — the DeepScores-derived semantic dataset (Shatri et al.,
  2021, as catalogued in the OMR datasets survey at
  https://apacha.github.io/OMR-Datasets/). Detection/assembly level.
- **GrandStaff** — Antonio Ríos-Vila, David Rizo, José M. Iñesta, Jorge
  Calvo-Zaragoza, "End-to-End Optical Music Recognition for Pianoform
  Sheet Music", *IJDAR* 26: 347–362, 2023.
  DOI: 10.1007/s10032-023-00432-z. 53,882 single-system piano scores;
  note the published CER bug/fix in the OLiMPiC paper's re-evaluation —
  a cautionary tale for reusing reported baselines.

What they mean collectively: **the dataset shelf is detection- and
transcription-shaped; none contains human correction/detection data.**
Every benchmark above measures engines against gold. Claim 1's
human-side profile remains unoccupied territory — but E07 must be
built to *dock with* these (same excerpts/encodings) or it will be
dismissed as incomparable.

### 3.8 Notation quality rules — TENOR line (already conceded, now with the tool paper)

- **"Formalizing Quality Rules on Music Notation: An Ontology-Based
  Approach"** — Samira Si-Said Cherfi, Fayçal Hamdi, Philippe Rigaux,
  Virginie Thion, Nicolas Travers. TENOR 2017.
  https://hal.science/hal-02475753v1
- **"Gioqoso, An On-Line Quality Assessment Tool for Music Notation"** —
  Francesco Foscarin et al. TENOR 2018. (Academia.edu copy in search
  results; proceedings via tenor-conference.org.)

What they did: formalised editorial quality rules over MusicXML/MEI
and shipped an online checker reporting problems against a rule
taxonomy — while explicitly noting that even scores checked visually
"by several people for hours" are not guaranteed correctly *encoded*
(rendering-correct ≠ encoding-correct).
What it means for us: confirms K2's concession (the decidable layer is
a linter, prior art since 2017–18) and hands us a quotable in-field
statement of our core epistemic split: *visual plausibility does not
certify the encoding* — the notation analogue of "coherent misreads
invisible to internal QA" from EXP-001.

### 3.9 Encoding choice affects OMR accuracy — MEC 2019

- **"On the Impact of the Music Encoding for Optical Music
  Recognition"** — María Alfaro-Contreras, Jorge Calvo-Zaragoza, José
  M. Iñesta, David Rizo. Music Encoding Conference 2019, Vienna.
  https://music-encoding.org/conference/abstracts/abstracts_mec2019/MEC_2019__Music_Encoding_for_OMR.pdf

What it did: compared four serialised encodings for OMR output and
measured recognition differences attributable to encoding alone.
What it means for us: minor but citable — output representation is an
experimental confound; our multi-engine corpus (Claims 1/5) must fix
the patch representation across arms, and OSSQ-OMR's LMXE/**kern/ABC
comparison (§3.5) is the 2026 update of the same warning.

---

## 4. Japanese-domestic work

### 4.1 Goto et al. — Songle: user error-correction as a service design (IPSJ, 2012–2013) ⚠️ the domestic precedent

- 後藤真孝, 吉井和佳, 藤原弘将, Matthias Mauch, 中野倫靖:
  **「Songle: 音楽音響信号理解技術とユーザによる誤り訂正に基づく
  能動的音楽鑑賞サービス」**, 情報処理学会論文誌, Vol. 54, No. 4,
  April 2013. (Earlier version: 情報処理学会 インタラクション2012,
  pp. 1–8 — 査読付き, ベストペーパー賞. Project record:
  https://www.jst.go.jp/kisoken/crest/report/heisei23/pdf/pdf20/20-014.pdf)

What it did: a deployed web service where automatic music analysis
(structure, beats, melody, chords) is *expected* to err, and an
efficient error-correction interface lets users fix the analysis,
improving the shared "music map" for everyone. Correction contribution
was a first-class, rewarded part of the service design — in *audio*
analysis, not notation.
What it means for us: **the Japanese-domestic anchor citation.** It
proves the "automatic analysis + user correction by design" pattern has
a prize-winning IPSJ pedigree — useful for domestic venues/funding —
while leaving notation entirely untouched. No detection measurement,
no verification gating: our claims are not pre-empted. For a Japanese
paper, this is the citation that situates us in the SIGMUS lineage
(Goto was SIGMUS chair 2007–08; SIGMUS itself is the natural domestic
venue — see §4.3).

### 4.2 Japanese OMR element technology (negative-ish result)

- 三重大学 master's thesis, **「オフライン手書き楽譜中の音楽記号の
  分類と音高認識の研究」** (2018): https://mie-u.repo.nii.ac.jp/record/13029/files/2018ME0190.pdf
  — handwritten-symbol classification/pitch recognition element
  technology; its own survey concludes practical OMR remained at the
  element-technology stage domestically.

What it means: Japanese OMR research found in this sweep is
recognition-side only (symbol classification, staff separation). **No
Japanese work on OMR correction interfaces, human error detection in
scores, or verification UI was found** in SIGMUS / IPSJ journal /
Human Interface Society searches (queries run in Japanese:
楽譜認識・誤り訂正・インタフェース; AI過信・校正). The domestic
gap mirrors the international one — a Japanese-language paper on
Claim 1 would face no domestic prior art.

### 4.3 Venue note (not a paper)

SIGMUS (音楽情報科学研究会, est. 1993 as an IPSJ SIG) remains the
domestic home for this work; its 20-year retrospective (後藤真孝,
IPSJ SIG Technical Report Vol. 2013-MUS-99 No. 33,
https://staff.aist.go.jp/m.goto/PAPER/SIGMUS201305goto.pdf) already
lists 楽譜認識 among the field's tasks and Songle-style user correction
among its exemplars. A SIGMUS presentation of EXP-001 + Claim 1 design
would be well-placed and cheap.

---

## 5. Threats to Round-1 claims

Ranked by severity. **None kills a claim outright; two force citation
and framing changes.**

1. **Thomae, Cumming & Fujinaga (ISMIR 2022) — §1.2.** The nearest
   controlled study in-domain: rule-based QA flagging already shown to
   cut correction time *and* raise accuracy in real OMR editing.
   *Impact:* Claim 2 can no longer imply "flagging's value is
   untested"; its contribution narrows to **gating vs. display** (the
   gate must beat Thomae-style display, which becomes the control arm).
   P2 must cite it as prior measured evidence that QA flagging helps.
   Claims 1, 3–6 unaffected.
2. **Rizo, Iñesta & Calvo-Zaragoza (ISMIR 2021) — §1.3.** Measured
   time-per-page for OMR-assisted vs. manual transcription exists.
   *Impact:* the K-record statement "the only existing figures are
   vendor assumptions, explicitly not measurements" is **false as
   written** and must be amended: it holds only for CWMN ensemble
   repertoire, not for mensural/early prints. P2's baseline section
   needs this citation.
3. **Kim et al., CHI 2025 — §2.1.** Explanations raise reliance on wrong
   answers; sources help only if consulted, and mostly they aren't.
   *Impact:* strengthens Claim 2 (gating > display) but hardens Claim
   3's risk: warrant labels are explanation-like and the base rate from
   CHI 2025 is that such labels will *increase* false acceptance
   indiscriminately. Claim 3's harm endpoint is now not merely
   prudent but the literature-expected outcome for at least some label
   classes — keep the two-sided pre-registration verbatim.
4. **Hornbogen & Valentin, MCR (ISMIR 2026) — §3.2.** A new
   correction-effort-validated, note-localised metric exists.
   *Impact:* methodological, not conceptual — but any 2026–27
   submission scored only on TEDn/OMR-NED/F1 will draw a "why not
   MCR?" review. Mitigation in §6.
5. **Kim et al., OSSQ-OMR (ISMIR 2026) — §3.5.** First multi-part
   benchmark, in our exact genre. *Impact:* kills any residual
   "first multi-part dataset" phrasing anywhere in project text
   (RESEARCH_CLAIMS does not make it, but PRD/demo copy should be
   checked), and removes the excuse for a purely hand-rolled gold set.
6. **MuRET DLfM 2025 poster — §1.5.** The Alicante group publicly
   states the same motivation ("users spend most time *finding*
   errors"; confidence-guided correction) and that user tests are
   *ongoing*. *Impact:* **priority risk, not prior art.** If their UX
   study lands first with detection outcomes, Claim 1's "first profile"
   framing weakens. This argues for speed on Claim 1 and for citing
   the poster as concurrent motivation.
7. **Multi-engine voting (ISMIR 2011; DLfM 2014) — §1.6.** In-domain
   prior art for disagreement/voting, older than our QBC citation.
   *Impact:* none on the claim as written (algorithm already
   conceded); swap/augment the concession citations to the in-domain
   ones so an ISMIR reviewer sees we know our own field's history.

**Explicitly NOT found (the gap survives):** no controlled study of
patch-approval review in OMR; no human OMR-error *detection* profile by
error type × part; no study of verification gating, warrant-type
labels, modality-by-error-class, disagreement *ordering effects on a
human reviewer*, or decision-log self-audit — in ISMIR/TENOR/MEC/
DLfM/WoRMS/ICMC/NIME, CHI/UIST/CSCW, IEEE VIS, or the Japanese venues
searched, in English or Japanese.

## 6. Methodology worth adopting

1. **Report MCR alongside TEDn + OMR-NED + strict note F1** in all
   EXP-series scoring (§3.2), with canonicalisation pinned and
   published (§3.4). Four-metric reporting is the 2026 field norm
   (LEGATO's stack); single-metric reports will read as cherry-picked.
2. **Mirror OMR-NED's category taxonomy** for Claim 1's detection
   profile (§3.3), so engine-failure and human-miss maps share cells
   and their non-overlap (the Claim 1 headline) is computable.
3. **Build E07 on OSSQ-OMR + an SMB-overlapping subset** (§§3.3, 3.5):
   aligned scans, per-staff splits, three encodings — comparability
   for free, and per-part reporting validated externally.
4. **Use de Reuse & Fujinaga's alignment-derived error labelling**
   (§1.4) to construct Claim 1's corpus from real engine output +
   human corrections, and heed their prevalence collapse: manipulate
   prevalence, and expect flag precision to degrade across a review
   session (a measurable Claim 5 covariate).
5. **Adopt Thomae et al.'s with/without-flagging controlled design**
   (§1.2) as Claim 2's display-arm template, and Rizo et al.'s
   pipeline time-per-page accounting (§1.3) for P2's end-to-end time
   (it already includes the fix stage, matching our anti-gaming rule).
6. **Add Kim et al.'s process measures to Claim 2** (§2.1): log whether
   the source was actually consulted (not just gate compliance), and
   pre-register Vasconcelos et al.'s verification-cost interaction
   (§2.2) — gating predicted to help only where crop-checking is
   cheaper than re-derivation; design crops to make it so.
7. **Structure evaluation reporting on Hullman et al.'s taxonomy**
   (§2.3): decision quality (false acceptance) primary; satisfaction
   demoted to secondary — and say so, citing the survey.
8. **Reuse LEGATO's open evaluation scripts** (SER / TEDn /
   OMR-NED via musicdiff) rather than maintaining a divergent scorer;
   divergence from the reference implementation is itself a
   reproducibility risk (§§3.4, 3.6).

## 7. UNVERIFIED — do not cite until checked

- **OmniScore-Bench** (VLM score-reading benchmark, 3,000 questions,
  24 subtypes) — surfaced only via aggregator/mirror pages
  (thelatestinai.com; a qqplay PDF mirror with arXiv ID 2611.17870).
  The arXiv ID pattern is future-dated relative to its claimed content;
  **UNVERIFIED** pending a direct arXiv/OpenReview record. If real, it
  matters as capability-profile methodology (operation-specific VLM
  profiles), not as a threat.
- **MusiCorpus** (1,309 pages of historical/handwritten scores with
  MusicXML + symbol annotations) — surfaced via a Bytez mirror of an
  arXiv paper (2605.18436). Plausible and, if real, a useful
  handwritten complement to OSSQ-OMR; **UNVERIFIED** pending the
  primary arXiv record.

*End of Track 1 notes.*
