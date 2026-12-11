# HCI Survey — Track: ACM CHI (c. 2013–2025)
## Project: MusicXML OMR Studio (scan → OMR → human correction on the staff → arrange)

Raw researcher notes. Every entry below was verified via web search on 2026-12-11
against at least one independent source (publisher PDF, HAL, DBLP, OpenAlex, or author page)
showing title, authors, venue and DOI. Venue status is flagged honestly:
**CHI** = full CHI paper · **CHI EA** = Extended Abstracts · **PACM HCI (CSCW)** = CHI-family
journal track, not CHI proper · **NEIGHBOUR** = not CHI, included because it is a direct
citation-neighbour of a CHI paper and is labelled as such. Nothing here is UNVERIFIED;
two citation traps found during the search are documented at the end.

---

## 1. Music / notation interaction at CHI

### 1.1 ★ ANCHOR — Cavez, Letondal, Pietriga & Appert (CHI 2024)
- **Title:** Challenges of Music Score Writing and the Potentials of Interactive Surfaces
- **Authors:** Vincent Cavez, Catherine Letondal, Emmanuel Pietriga, Caroline Appert
- **Venue:** CHI '24 (Honolulu). **DOI:** https://doi.org/10.1145/3613904.3642079 (HAL: hal-04497643)
- **Technique:** Interview study (9 professional composers) analysed through the Cognitive
  Dimensions of Notations framework. No system; the contribution is a design argument:
  scorewriters are structured-document editors that enforce notation rules and thereby block
  the creative phase. Proposed remedy: pen+touch interactive surfaces that *temporarily break
  the structure* — deconstruct elements (select/copy by pitch or rhythm alone), break score
  homogeneity (ink, audio, images inside the score), break linearity (free-canvas comparison
  of fragments/versions).
- **Transfer to OMR Studio:** This is the framing for our correction UI: OMR output should not
  be a locked, rule-enforced document on arrival. Let the corrector temporarily break structure
  (drag a notehead off-grid, ink over a staff) and re-converge to valid MusicXML on commit.
  Also gives us the evaluation vocabulary (Cognitive Dimensions) for a CHI-style study.

### 1.2 ★ EuterPen — Cavez, Letondal, Appert & Pietriga (CHI 2025) — the anchor's direct successor
- **Title:** EuterPen: Unleashing Creative Expression in Music Score Writing
- **Authors:** Vincent Cavez, Catherine Letondal, Caroline Appert, Emmanuel Pietriga
- **Venue:** CHI '25 (Yokohama). **DOI:** https://doi.org/10.1145/3706598.3713488 (HAL: hal-04989074)
- **Technique:** Working prototype that *selectively relaxes syntactic and structural
  constraints* while editing. Pen+touch gestures include lasso selection, "pin-to-play"
  (pin a spot with a finger, hear playback from there) and caret-to-insert; fine-grained
  selection of single attributes of a symbol; "pensieves" — free ink/media areas around the
  staves where ideas are explored while the main score stays stable; constrained *or relaxed*
  melodic-pattern search across the whole workspace (e.g. search by pitch ignoring rhythm).
  Handwritten and engraved notation coexist and are both manipulable.
- **Transfer to OMR Studio:** Closest prior art to our stated end-form (direct editing on the
  five-line staff) — we must differentiate from it. Differentiators available: (a) EuterPen has
  no source image — we have the scan as ground truth underneath the notation; (b) relaxed/
  constrained pattern search maps directly onto OMR error-hunting ("find all measures whose
  rhythm doesn't sum, ignoring pitch"); (c) pensieves → a scratch margin per page where
  ambiguous glyphs are parked instead of forced into the score.

### 1.3 Cococo — Louie, Coenen, Huang, Terry & Cai (CHI 2020)
- **Title:** Novice-AI Music Co-Creation via AI-Steering Tools for Deep Generative Models
- **Authors:** Ryan Louie, Andy Coenen, Cheng Zhi Huang, Michael Terry, Carrie J. Cai
- **Venue:** CHI '20. **DOI:** https://doi.org/10.1145/3313831.3376739
- **Technique:** "AI-steering" instead of generate-and-accept: (1) Voice Lanes — user pre-scopes
  *which voice and which measures* the AI may fill; (2) Example-Based Slider — similarity of
  output to a chosen example; (3) Semantic Sliders — nudge along happy/sad,
  conventional/surprising; (4) Multiple Alternatives — audition several generations and pick.
  Needfinding finding: unconstrained generation overwhelms users and non-determinism frustrates.
- **Transfer to OMR Studio:** For the arrange stage and for OMR re-recognition: scope
  re-recognition by voice/staff region before running it (Voice Lanes), and when the recogniser
  is uncertain, present *multiple alternative readings* of a measure to audition (play) and pick
  — instead of one silently-committed reading. Alternatives + audio audition is a strong,
  music-specific verification modality text-AI tools don't have.

### 1.4 Interstices — Webb, Fowler, Kerne, Newman, Kim & Mackay (CHI 2019)
- **Title:** Interstices: Sustained Spatial Relationships between Hands and Surfaces Reveal Anticipated Action
- **Authors:** Andrew M. Webb, Hannah Fowler, Andruid Kerne, Galen Newman, Jun-Hyun Kim, Wendy E. Mackay
- **Venue:** CHI 2019 (Glasgow). **DOI:** https://doi.org/10.1145/3290605.3300818
- **Technique:** Observational study of bimanual pen+touch use (landscape-architecture students
  on a pen+touch design system). Finds "interstices": the non-preferred hand's sustained
  positioning (hovering near the surface, pulled back but floating, resting, stabilising the
  writing hand) *signals the anticipated next action* between explicit commands — i.e. Guiard's
  asymmetric bimanual model plays out in the gaps, not just during gestures.
- **Transfer to OMR Studio:** Design the correction surface for two hands, not pen-alone:
  non-dominant hand holds/pins a measure or the scan layer steady (or holds a "compare" state)
  while the pen edits; hand hover/rest states can pre-arm tools (e.g. hovering over a region
  pre-loads the re-recognise action). Also a caution: lab gesture vocabularies ≠ situated use.

### 1.5 Gesture-supported document creation — Matulic & Norrie (CHI EA 2013)
- **Title:** Gesture Supported Document Creation on Pen and Touch Tabletops
- **Authors:** Fabrice Matulic, Moira C. Norrie (and Ihab Al Kabary in the PDF byline)
- **Venue:** CHI '13 Extended Abstracts (Work-in-Progress), Paris. PDF: https://fmatulic.github.io/pubs/CHI2013WIP.pdf
- **Technique:** Non-dominant-hand "modifier postures" switch the pen's mode (analogy: modifier
  keys), enabling a largely widget-free document-editing gesture set: NDH posture sets context,
  dominant-hand pen executes the fine action within it (Guiard kinematic chain applied literally).
- **Transfer to OMR Studio:** Mode errors are the classic pen-editor failure (did that stroke
  insert, select, or erase?). NDH-posture-as-mode (e.g. one finger held = delete mode, two =
  insert mode) gives mode that is proprioceptively visible and released the instant the hand
  lifts — well suited to rapid correction passes over a staff.

### 1.6 Error-proof gestures for interactive text edition — Leiva, Alabau & Vidal (CHI EA 2013)
- **Title:** Error-proof, high-performance, and context-aware gestures for interactive text edition
- **Authors:** Luis A. Leiva, Vicent Alabau, Enrique Vidal
- **Venue:** CHI '13 Extended Abstracts. **DOI:** https://doi.org/10.1145/2468356.2468576
  (full journal version: Leiva et al., "Context-aware Gestures for Mixed-Initiative Text Editing
  UIs", Interacting with Computers 2015, DOI 10.1093/iwc/iwu019 — the MinGestures recogniser,
  <1% error, <1 ms, evaluated in a CATTI computer-assisted transcription interface)
- **Technique:** Context-aware stroke disambiguation: the *same* pen stroke is interpreted using
  what it lands on (copy-mark gestures vs. handwriting vs. text), so users correct a machine
  transcription with ordinary proofreader's marks instead of learning a command language.
  Domain is interactive *transcription correction* — the text analogue of OMR correction.
- **Transfer to OMR Studio:** Directly on-point lineage: proofreader's marks for music.
  A caret, cross-out, or slur drawn over a recognised note should mean insert/delete/connect
  *because of the musical object it lands on*, not because of a selected tool. This group's
  CATTI (computer-assisted transcription) framing is also the right ancestor for "OMR proposes,
  human disposes by gesture".

### 1.7 NEIGHBOUR (not CHI) — Spreadsheets on Interactive Surfaces — Cavez, Appert & Pietriga (TOCHI 2024)
- **Title:** Spreadsheets on Interactive Surfaces: Breaking through the Grid with the Pen
- **Authors:** Vincent Cavez, Caroline Appert, Emmanuel Pietriga
- **Venue:** ACM Transactions on Computer-Human Interaction 31(2), Article 16, 2024.
  **DOI:** https://doi.org/10.1145/3630097 (HAL: hal-04272550). Flagged: journal, not CHI —
  included because it is the same team's sibling project (EunomInk) to EuterPen.
- **Technique:** Diagnosis: the spreadsheet *grid layer intercepts input*, so users can't reach
  the values underneath. Pen techniques operate "on and through the grid", targeting not just
  cells but values and substrings within/across cells — sub-cell granularity by direct manipulation.
- **Transfer to OMR Studio:** The staff is our grid. Same diagnosis applies: measure/staff
  containers intercept clicks, but correctors need sub-symbol granularity (one notehead, one
  accidental, one beam end). Design pen ops that pierce the measure container to the glyph —
  and, for OMR, pierce through the engraved layer to the scan pixels underneath.

---

## 2. Verification & inspection of machine output (any domain)

### 2.1 ★ Bansal et al. (CHI 2021) — explanations increase acceptance, right or wrong
- **Title:** Does the Whole Exceed its Parts? The Effect of AI Explanations on Complementary Team Performance
- **Authors:** Gagan Bansal, Tongshuang Wu, Joyce Zhou, Raymond Fok, Besmira Nushi, Ece Kamar,
  Marco Tulio Ribeiro, Daniel S. Weld
- **Venue:** CHI '21. **DOI:** https://doi.org/10.1145/3411764.3445717 (arXiv:2006.14779)
- **Technique/finding:** Mixed-method studies on 3 datasets where human and AI accuracy are
  comparable. Human+AI teams did beat either alone, but *adding explanations did not increase
  that gain* — explanations raised the chance of accepting the AI's recommendation *regardless
  of correctness*. Displaying confidence performed as well as explanations.
- **Transfer to OMR Studio:** Do not expect "why" panels for OMR decisions to improve correction
  quality. A per-symbol confidence display is at least as good and cheaper. The bar to claim in
  our evaluation: complementary performance = corrected score better than OMR-alone *and*
  human-transcribing-alone.

### 2.2 Buçinca, Malaya & Gajos (PACM HCI / CSCW 2021) — cognitive forcing
- **Title:** To Trust or to Think: Cognitive Forcing Functions Can Reduce Overreliance on AI in AI-assisted Decision-making
- **Authors:** Zana Buçinca, Maja Barbara Malaya, Krzysztof Z. Gajos
- **Venue:** Proc. ACM Hum.-Comput. Interact. 5(CSCW1), Article 188, 2021 (CSCW; CHI-family,
  not CHI proper). **DOI:** https://doi.org/10.1145/3449287 (arXiv:2102.09692)
- **Technique:** Three cognitive-forcing interventions: decide *before* seeing the AI suggestion;
  slow down / wait before the suggestion appears; choose whether to see the suggestion at all.
  All reduced overreliance vs. plain explainable-AI baselines — but users rated the most
  effective (most forcing) designs least favourably.
- **Transfer to OMR Studio:** A "blind first pass" mode: for low-confidence measures, ask the
  corrector to read the scan and commit their own reading *before* revealing the OMR output,
  then show the diff. Powerful against rubber-stamping, but expect the likeability cost —
  reserve it for low-confidence regions only, not the whole score.

### 2.3 Vasconcelos et al. (PACM HCI / CSCW 2023) — verification cost decides reliance
- **Title:** Explanations Can Reduce Overreliance on AI Systems During Decision-Making
- **Authors:** Helena Vasconcelos, Matthew Jörke, Madeleine Grunde-McLaughlin, Tobias Gerstenberg,
  Michael S. Bernstein, Ranjay Krishna
- **Venue:** Proc. ACM Hum.-Comput. Interact. 7(CSCW), 2023 (CSCW Best Paper Honorable Mention;
  CHI-family, not CHI proper). **DOI:** https://doi.org/10.1145/3579605 (arXiv:2212.06823)
- **Technique/finding:** Cost–benefit model, 5 studies, N=731, maze task with a simulated AI.
  People *strategically* choose whether to engage: explanations reduce overreliance only when
  they make verification *cheaper than doing the task yourself* (e.g. a highlighted route that
  visibly crosses a wall beats turn-by-turn text instructions, which cost as much to check as
  solving). Task difficulty, explanation difficulty and payoff all move reliance.
- **Transfer to OMR Studio:** The single most actionable law for our UI: **make checking cheaper
  than re-transcribing.** One-click audio playback of a measure, scan↔notation flicker/overlay,
  and rule-based inconsistency flags (measure doesn't sum, voice crossing) are "highlighted
  routes"; a confidence heatmap you must decode symbol-by-symbol is "turn-by-turn text".

### 2.4 ★ Kim, Vaughan, Liao, Lombrozo & Russakovsky (CHI 2025) — sources beat explanations
- **Title:** Fostering Appropriate Reliance on Large Language Models: The Role of Explanations, Sources, and Inconsistencies
- **Authors:** Sunnie S. Y. Kim, Jennifer Wortman Vaughan, Q. Vera Liao, Tania Lombrozo, Olga Russakovsky
- **Venue:** CHI '25 (Honorable Mention). **DOI:** https://doi.org/10.1145/3706598.3714020 (arXiv:2502.08554)
- **Technique/finding:** Think-aloud study (N=16) + preregistered experiment (N=308).
  Explanations increased reliance on correct *and* incorrect answers (accuracy on wrong answers
  fell 21.8% → 17.2%). Providing *sources* raised accuracy on wrong answers to 31.8%; visible
  *inconsistencies* in the explanation also cut overreliance (agreement with wrong answers
  83.3% → 69.7%). Caveat: most participants never clicked a source link.
- **Transfer to OMR Studio:** We have the perfect "source": the scan itself. But the source must
  be *in place, not behind a click* — persistent scan-underlay / one-gesture flicker per symbol,
  never a "view source image" button. And surface inconsistencies deliberately: notation-rule
  violations are our inconsistency signal — render them on the staff, don't list them in a panel.

### 2.5 Smith-Renner et al. (CHI 2020) — feedback without effect breeds distrust
- **Title:** No Explainability without Accountability: An Empirical Study of Explanations and Feedback in Interactive ML
- **Authors:** Alison Smith-Renner, Ron Fan, Melissa Birchfield, Tongshuang Wu, Jordan Boyd-Graber,
  Daniel S. Weld, Leah Findlater
- **Venue:** CHI '20. **DOI:** https://doi.org/10.1145/3313831.3376624
- **Technique/finding:** Interactive-ML study (text classification): giving users explanations
  *plus a feedback channel* backfired when the system visibly failed to change in response —
  users lost trust and rated explanations worse. Explanation creates an expectation of
  accountability; unresponsive feedback is worse than none.
- **Transfer to OMR Studio:** If correctors' fixes are meant to improve the recogniser
  (active learning / per-engraver adaptation), the improvement must be *visible in-session*
  (e.g. "re-recognised with your 12 corrections — 3 similar errors fixed"). If we can't close
  the loop visibly, don't promise learning; a correction log that goes nowhere will poison trust
  in the whole review UI.

### 2.6 CheXplain — Xie, Chen, Kao, Gao & Chen (CHI 2020) — expert inspection by interrogation
- **Title:** CheXplain: Enabling Physicians to Explore and Understand Data-Driven, AI-Enabled Medical Imaging Analysis
- **Authors:** Yao Xie, Melody Chen, David Kao, Ge Gao, Xiang 'Anthony' Chen
- **Venue:** CHI '20. **DOI:** https://doi.org/10.1145/3313831.3376807 (arXiv:2001.05149)
- **Technique:** Physician-centred design (survey → co-design → hi-fi evaluation) for inspecting
  AI chest-X-ray reads. Eight features organised around *exploring* the AI output rather than
  reading a verdict: e.g. querying with one's own annotations, seeing similar/reference cases,
  and probing what evidence drives a label — experts wanted to ask "what would change this?"
  and compare against known cases, on demand, in the image itself.
- **Transfer to OMR Studio:** The expert-inspection pattern for a dense visual artifact:
  let the corrector interrogate a glyph ("show me other noteheads you read this way in this
  score", "what else could this be?") and compare against reference glyphs from the same page —
  font/engraver consistency is checkable evidence, like similar-case retrieval in radiology.

### 2.7 NEIGHBOUR (not CHI) — Fok & Weld (AI Magazine 2024) — verifiability synthesis
- **Title:** In Search of Verifiability: Explanations Rarely Enable Complementary Performance in AI-Advised Decision Making
- **Authors:** Raymond Fok, Daniel S. Weld
- **Venue:** AI Magazine 45(3):317–332, 2024. **DOI:** https://doi.org/10.1002/aaai.12182
  Flagged: journal synthesis, not CHI — included as the theory that ties 2.1–2.3 together
  (Fok is a co-author of the CHI '21 paper above).
- **Technique/finding:** Meta-analysis of ~30 XAI user studies: *every* study that achieved
  complementary performance used explanations that supported **verification** — the human could
  quickly and independently confirm the answer (highlighted maze path; source snippet for a
  factoid). Explanations that merely spell out the AI's reasoning did not.
- **Transfer to OMR Studio:** Our design spec in one sentence: every OMR claim on screen must be
  *cheaply verifiable against the scan at the point of display*. If a proposed UI element doesn't
  shorten verification, cut it. Also the framing for our paper's contribution claim.

### 2.8 NEIGHBOUR (not CHI) — Zhang, Liao & Bellamy (FAccT 2020) — confidence calibrates, doesn't improve
- **Title:** Effect of Confidence and Explanation on Accuracy and Trust Calibration in AI-Assisted Decision Making
- **Authors:** Yunfeng Zhang, Q. Vera Liao, Rachel K. E. Bellamy
- **Venue:** ACM FAccT '20. **DOI:** https://doi.org/10.1145/3351095.3372852
  Flagged: not CHI — included because it is the baseline result the CHI reliance papers cite.
- **Technique/finding:** Two experiments: per-case confidence scores improved *trust calibration*
  (people switched away from low-confidence AI more) but neither confidence nor local
  explanations improved joint decision accuracy — calibration without complementary human
  knowledge doesn't pay off.
- **Transfer to OMR Studio:** Confidence colouring on notes will change *where correctors look*
  (good for triage/queueing) but we shouldn't claim it improves final score accuracy unless the
  corrector can act on it with knowledge the OMR lacks — e.g. musical context, other voices,
  the scan. Design confidence as a *worklist ordering*, not as a quality guarantee.

---

## 3. Paper / physical media at CHI

### 3.1 ★ PaperProof — Weibel, Ispas, Signer & Norrie (CHI EA 2008 — pre-range classic, flagged)
- **Title:** PaperProof: A Paper-Digital Proof-Editing System
- **Authors:** Nadir Weibel, Adriana Ispas, Beat Signer, Moira C. Norrie
- **Venue:** CHI '08 Extended Abstracts (Interactivity), Florence — *outside the 2013–2025 window;
  included as the canonical paper-proofreading system this track was asked to look for.*
  **DOI:** https://doi.org/10.1145/1358628.1358682
- **Technique:** Print the digital document on Anoto dot-pattern paper; the user proof-edits the
  *printout* with a digital pen using ordinary proofreader's gestures — five operations:
  insert, delete, replace, move, annotate — and strokes are mapped onto the *structural*
  elements (paragraph/word/character) of the digital source and applied in the editor
  (OpenOffice Writer), not stored as a dumb ink layer.
- **Transfer to OMR Studio:** The most literal blueprint in this survey: print the OMR draft,
  let the engraver correct it on paper with proof marks, and have strokes land on MusicXML
  structure (this notehead, this measure), not on a bitmap. Especially apt because professional
  score proofreading is still a paper practice — this meets engravers where they already work.

### 3.2 Interactive Paper Displays — Campos, Kljun, Sandak & Pucihar (CHI EA 2023)
- **Title:** Interactive Paper Displays: Enabling Digital Functionalities on Physical Paper
- **Authors:** Cuauhtli Campos, Matjaž Kljun, Jakub Sandak, Klen Čopič Pucihar
- **Venue:** CHI EA '23 (Hamburg). **DOI:** https://doi.org/10.1145/3544549.3583932
- **Technique:** Paper placed on a horizontal display (tabletop/tablet); the display shows
  *through/around* the paper — e.g. "pinhole paper" (perforated print) lets dynamic luminance
  animation show through the printed image, so the sheet gains motion/interactivity with no
  electronics in the paper and no headset/projector setup. Twelve applications incl. instant
  digitisation of handwriting on paper forms and blueprint annotation.
- **Transfer to OMR Studio:** A printed score on a tablet: the paper stays the familiar,
  annotatable artifact while the screen underneath supplies playback cursor, OMR confidence
  glow, and corrected engraving showing through registration marks — a low-cost hybrid
  proofreading desk, and a distinctive demo form factor vs. yet-another web editor.

### 3.3 Paper Trail — Rajaram & Nebeling (CHI 2022)
- **Title:** Paper Trail: An Immersive Authoring System for Augmented Reality Instructional Experiences
- **Authors:** Shwetha Rajaram, Michael Nebeling
- **Venue:** CHI '22. **DOI:** https://doi.org/10.1145/3491102.3517486
- **Technique:** Authoring *on paper first*: users design an AR experience by arranging and
  annotating physical paper artifacts, which are captured and become the digital scene's
  structure — paper is the authoring surface and spatial organiser, digital content is
  attached to paper objects rather than replacing them.
- **Transfer to OMR Studio:** Weaker/different angle (AR authoring, not proofreading), but one
  reusable idea: treat each printed page/system of the score as a *physical token* the corrector
  arranges — e.g. spreading printed pages on a desk to plan the arrangement (which pages to
  re-voice, cut, repeat) while the digital model follows the physical layout.

---

## 4. Cross-cutting synthesis for OMR Studio (researcher's take)

1. **The novelty gap is real and narrow.** EuterPen (CHI '25) already owns "pen+touch, relax the
   structure, edit on the staff". What it does *not* have: a source artifact to verify against.
   Our defensible CHI contribution is **verification interaction for notation** — scan↔notation
   co-presence, cheap verification (Vasconcelos/Fok & Weld), inconsistency surfacing (Kim),
   and correction gestures that land on structure (PaperProof/Leiva).
2. **Audio is our unfair advantage in verification.** No text/image XAI study has a verification
   channel as fast as "play this measure". Pin-to-play (EuterPen) + scoped alternatives
   (Cococo) makes verification-by-ear a technique worth naming and evaluating.
3. **Beware the two documented traps:** explanations that persuade without verifying
   (Bansal, Kim), and feedback channels that don't visibly change the model (Smith-Renner).
   Both map onto plausible OMR UI features we should *not* ship naively.
4. **Evaluation template:** complementary performance (Bansal/Fok & Weld) — corrected output vs.
   OMR-alone vs. human-alone, plus overreliance rate = planted/real OMR errors accepted —
   is a ready-made, CHI-legible study design for the Review UI.

## 5. Citation traps found while verifying (do not propagate)
- The CHI-TRAIT workshop PDF of Vasconcelos et al. ("When Do XAI Methods Work?") carries a
  **placeholder DOI (10.1145/1122445.1122456)** in its ACM reference format — that DOI is not
  this paper. Cite the published version in §2.3 (DOI 10.1145/3579605) instead.
- Buçinca et al. is frequently cited as "CHI 2021"; it is **CSCW 2021 (PACM HCI)**. Likewise
  Vasconcelos et al. 2023 is CSCW, not CHI. Both are flagged in place above.
- Zhang et al. on confidence/explanation is **FAccT '20**, not CHI '20, despite often being
  shelved with the CHI reliance literature.

## 6. Gaps / not found
- No CHI full paper was found on *conducting* interfaces within 2013–2025 (the well-known
  iSymphony / Personal Orchestra work is CHI 2006 and earlier — outside the window).
- No CHI paper was found on OMR itself or on music proofreading per se; §1.6 (transcription
  correction) and §3.1 (paper proof-editing) are the nearest neighbours.
- Dedicated diff/comparison-interface CHI papers for two-artifact comparison were thin;
  the verification literature in §2 covers the function (compare machine output vs. source)
  better than any literal "diff UI" paper found in this pass.
