# HCI Survey — Track: UIST + TEI
## MusicXML OMR Studio: scan → correct/edit → arrange
Survey date: 2026-12-11. Scope: ACM UIST and ACM TEI, roughly 2010–2025, plus a small
"adjacent / foundational" section (CHI/DIS) for music-on-paper work that is too directly
relevant to omit — those venues are labelled honestly, not passed off as UIST/TEI.
All DOIs below were verified via web search (publisher / author PDF / ACM DL / DBLP /
Crossref record seen during the survey). No UNVERIFIED entries are included in the main list.

How to read: **Technique** = what the interaction actually is. **Transfer** = one concrete
idea for OMR correction / notation editing / arrangement.

---

## A. UIST — Direct manipulation, demonstration, structured-document editing

### 1. Proactive Wrangling: Mixed-Initiative End-User Programming of Data Transformation Scripts
- Authors: Philip J. Guo, Sean Kandel, Joseph M. Hellerstein, Jeffrey Heer
- Venue: UIST 2011
- DOI: https://doi.org/10.1145/2047196.2047205
- Technique: User selects data in a table; system proactively ranks and previews applicable
  transforms; each accepted action is recorded as a reusable, auditable script step.
- Transfer: Selecting a mis-recognised passage should proactively rank likely OMR fixes
  (e.g. "all ♯ in this voice are ♮ in the scan") with live preview, and record them as a
  replayable correction script for the rest of the score / other movements.

### 2. A Colorful Approach to Text Processing by Example (STEPS)
- Authors: Kuat Yessenov, Shubham Tulsiani, Aditya Menon, Robert C. Miller, Sumit Gulwani,
  Butler Lampson, Adam Kalai
- Venue: UIST 2013
- DOI: https://doi.org/10.1145/2501988.2502040
- Technique: Programming-by-example over latent hierarchy — user colours nested blocks of
  structured text (records, fields) and demonstrates a transformation once; system generalises
  it as sequential steps over the hierarchy.
- Transfer: Colour/group notation hierarchically (movement > system > measure > voice >
  note) and fix one measure by example; the system generalises "this rhythm was misread"
  to all structurally matching measures, with the hierarchy made visible, not hidden.

### 3. Sculpin: Direct-Manipulation Transformation of JSON
- Authors: Joshua Horowitz, Devamardeep Hayatpur, Haijun Xia, Jeffrey Heer
- Venue: UIST 2025
- DOI: https://doi.org/10.1145/3746059.3747651
- Technique: Programming-by-demonstration directly on the structured data itself via
  "sculptable selections" — small, precise steps (generalise, navigate hierarchy) that are
  recorded as a program; no inferred magic, steps stay inspectable/re-appropriable.
- Transfer: Treat MusicXML as the sculptable medium: drag a selection outward from note →
  chord → measure → all parallel voices, then apply one edit; the edit is stored as an
  explicit, editable MusicXML transform rather than a one-off pixel edit on the staff image.

### 4. Semi-Automated SVG Programming via Direct Manipulation (Sketch-n-Sketch)
- Authors: Brian Hempel, Ravi Chugh
- Venue: UIST 2016 (see also Sketch-n-Sketch, UIST 2019, DOI 10.1145/3332165.3347925)
- DOI: https://doi.org/10.1145/2984511.2984575
- Technique: Output-directed / "prodirect" manipulation — dragging the rendered graphic
  rewrites the underlying program; GUI tools for drawing, relating and grouping shapes
  automatically build reusable abstractions in the code behind the output.
- Transfer: Dragging a notehead on the rendered staff should rewrite the underlying
  MusicXML (pitch/duration/voice), and grouping/relating gestures (slur these, beam these)
  should create first-class notation abstractions, keeping image, engraving and XML in sync.

### 5. InterState: A Language and Environment for Expressing Interface Behavior
- Authors: Stephen Oney, Brad A. Myers, Joel Brandt
- Venue: UIST 2014
- DOI: https://doi.org/10.1145/2642918.2647358
- Technique: Interactive behaviour specified as state machines + constraints in a live
  visual editor; constraints continuously maintain relationships while the user manipulates
  objects directly.
- Transfer: Model notation rules as live constraints, not post-hoc validation: bar duration
  = time signature, beams group by beat, accidentals propagate within a measure. When a
  user drags a note, the constraint solver reflows spacing and flags unsatisfiable measures
  in real time — engraving rules become the interaction, not an error dialog.

### 6. Multi-Click: Cross-Tab Web Automation via Action Generalization
- Authors: Jiacheng Zhang, Jiawen Li, Maryam Arab, Steve Oney
- Venue: UIST 2025
- DOI: https://doi.org/10.1145/3746059.3747780
- Technique: One click/type propagates simultaneously to many structurally analogous
  targets selected across pages; variation is managed in an interactive data grid.
- Transfer: "Multi-edit" for OMR: select all analogous glyphs (e.g. every instance the model
  read as the same wrong pitch in the same context) and correct them in one action, with a
  grid view to approve/reject per-instance variation before committing.

---

## B. UIST — Pen, gesture authoring, and bimanual input

### 7. Sensing Techniques for Tablet+Stylus Interaction
- Authors: Ken Hinckley, Michel Pahud, Hrvoje Benko, Pourang Irani, Francois Guimbretiere,
  Marcel Gavriliu, Xiang 'Anthony' Chen, Fabrice Matulic, Bill Buxton, Andy Wilson
- Venue: UIST 2014
- DOI: https://doi.org/10.1145/2642918.2647379
- Technique: Grip/motion sensing distinguishes writing grip vs. pen-tucked grip and
  pen-hand vs. bare-hand touch, invoking context-appropriate tools (e.g. tuck + pinch =
  magnifier for detail work) without explicit mode switching.
- Transfer: Mode-less correction on tablet: writing grip = annotate/correct pitch, tucked
  pen + pinch = magnify a dense passage for proofreading, bare-hand drag = scroll the score.
  Musicians already switch grips on paper; the editor should read the grip, not a toolbar.

### 8. Bi-3D: Bi-Manual Pen-and-Touch Interaction for 3D Manipulation on Tablets
- Authors: Ken Pfeuffer, Abdullatif Dinc, Jan Obernolte, Radiah Rivu, Yasmeen Abdrabou,
  Franziska Schelter, Yomna Abdelrahman, Florian Alt
- Venue: UIST 2021
- DOI: https://doi.org/10.1145/3472749.3474741
- Technique: Pen does precise 2D work with one hand while the other hand's touch
  simultaneously supplies the extra degree of freedom (e.g. pen drags, pinch moves in depth).
- Transfer: Two-handed notation editing: pen drags a note vertically (pitch) while the
  non-dominant hand's touch holds a modifier dimension — slide = duration, pinch = octave /
  staff position — so pitch+duration are set in one fluid gesture instead of two menu steps.

### 9. GesturAR: An Authoring System for Creating Freehand Interactive Augmented Reality Applications
- Authors: Tianyi Wang, Xun Qian, Fengming He, Xiyun Hu, Yuanzhi Cao, Karthik Ramani
- Venue: UIST 2021
- DOI: https://doi.org/10.1145/3472749.3474769
- Technique: End users author custom gestures by embodied demonstration, then link
  gesture → action through visual programming, in situ where the interaction will happen.
- Transfer: Let arrangers author their own pen gestures in situ on the staff (e.g. a
  personal mark for "make this a divisi" or "cue this line in the flutes") by demonstrating
  the mark once and linking it to an arrangement operation — personal proofreader's marks
  become executable, per-user gesture vocabularies.

---

## C. UIST — Interactive machine learning / teaching the model by correcting it

### 10. Gesture-aware Interactive Machine Teaching with In-situ Object Annotations (LookHere)
- Authors: Zhongyi Zhou, Koji Yatani
- Venue: UIST 2022
- DOI: https://doi.org/10.1145/3526113.3545648
- Technique: The user's deictic (pointing) gesture during teaching is itself captured as
  in-situ annotation — the system segments what you point at, so annotation is not a
  separate post-hoc labelling step (reported 16.3× faster model creation in their study).
- Transfer: Pointing at / circling a glyph on the scan while correcting it should double
  as training signal: the correction gesture localises the glyph for the OMR model, so
  every human fix silently improves recognition of that symbol class in this score's style.

### 11. Enhancing Model Assessment in Vision-based Interactive Machine Teaching through Real-time Saliency Map Visualization
- Authors: Zhongyi Zhou, Koji Yatani
- Venue: UIST 2021 Adjunct
- DOI: https://doi.org/10.1145/3474349.3480194
- Technique: During model assessment, a real-time saliency overlay shows which image
  regions the model actually used for its classification, exposing "confident but looking
  at the wrong thing" failures that a confidence score alone hides.
- Transfer: OMR confidence view should show *where the model looked* per glyph (staff line?
  neighbouring note? smudge?) as a heat overlay on the scan — a high-confidence reading
  based on the wrong region is exactly the error a proofreader must catch first.

### 12. SQLucid: Grounding Natural Language Database Queries with Interactive Explanations
- Authors: Yuan Tian, Jonathan K. Kummerfeld, Toby Jia-Jun Li, Tianyi Zhang
- Venue: UIST 2024
- DOI: https://doi.org/10.1145/3654777.3676368
- Technique: Model output is explained step-by-step in natural language with visual
  correspondence (hover explanation ↔ highlight data); user edits the *explanation* of the
  wrong step and the model regenerates only that step.
- Transfer: Per-measure OMR explanations ("read as 3/4 because…; this beaming because…")
  linked by hover to scan regions and XML; the user corrects the explanation/step, not just
  the note, and only that measure is re-recognised — correction at the level of reasoning.

---

## D. TEI — Tangible scores, paper, tokens, shape-change

### 13. Tangible Scores
- Author: Enrique Tomás
- Venue: TEI 2016 (Arts / extended abstract track)
- DOI: https://doi.org/10.1145/2839462.2856344
- Technique: The instrument's physical shape/surface *is* the score — engraved tactile
  patterns are both notation to be read by the body and the control surface; touching the
  pattern generates/controls sound via spectral analysis + ML clustering.
- Transfer: Invert the OMR direction for arrangement/proofing: print/engrave the recognised
  score as a tactile relief where raised glyphs can be touched to hear them — a physical
  "does this look *and feel* like the original?" check, and an accessible proofing surface.

### 14. Tquencer: A Tangible Musical Sequencer Using Overlays
- Authors: Jens Vetter et al. (see ACM DL record for full author list)
- Venue: TEI 2018
- DOI: https://doi.org/10.1145/3173225.3173233
- Technique: Music is built by arranging physical tokens (single-step, resizable
  multi-step, and configuration tokens that dynamically reassign other tokens' content)
  plus transparent overlays that stack multiple musical layers/configurations.
- Transfer: Tangible arrangement desk: physical measure/phrase tokens on a light table,
  rearranged to reorder/repeat sections; an overlay sheet changes what the same tokens
  mean (e.g. transposition or instrumentation layer) — arrangement as moving paper, with
  the MusicXML updating from token positions.

### 15. LiftTiles: Constructive Building Blocks for Prototyping Room-scale Shape-changing Interfaces
- Authors: Ryo Suzuki, Ryosuke Nakayama, Dan Liu, Yasuaki Kakehi, Mark D. Gross,
  Daniel Leithinger
- Venue: TEI 2020
- DOI: https://doi.org/10.1145/3374920.3374941
- Technique: Modular inflatable actuators (15 cm → 150 cm) as snap-together building
  blocks for rapidly prototyping shape-changing surfaces at large scale.
- Transfer: Low-fidelity physical prototyping method (not a product feature): mock up a
  "score wall / ensemble desk" where sections of a large score physically raise when they
  need attention (low-confidence passages rise), to test attention-guiding physical displays
  for conductors/arrangers before building anything electronic.

### 16. Physical Computing with Paper Playground: Exploring a Multimodal Platform
- Authors: Krithik Ranjan, Ann Eisenberg, Brett L. Fiedler, Jesse Greenberg,
  Taliesin L. Smith, Emily B. Moore
- Venue: TEI 2025
- DOI: https://doi.org/10.1145/3689050.3705981
- Technique: Hybrid toolkit — computer vision detects paper-based inputs (drawn/placed
  paper controls) and a micro:bit supplies electronics I/O, so paper artefacts become
  working physical-computing inputs without wiring the paper itself.
- Transfer: The printed score on the desk is the controller: a camera watches the paper
  original, CV registers hand-drawn corrections and page/measure pointing, and the digital
  MusicXML follows — no special pen or paper required, the scan and the working copy are
  the same sheet.

### 17. Cartoonimator: A Paper-based Tangible Kit for Keyframe Animation
- Authors: Krithik Ranjan, Peter Gyory, Seneca Howell, Therese Stewart, Michael L. Rivera,
  Ellen Yi-Luen Do
- Venue: TEI 2025
- DOI: https://doi.org/10.1145/3689050.3704955
- Technique: Hand-drawn/printed frames on paper are physically ordered and captured as
  keyframes; the paper sequence *is* the timeline, tangible ordering drives the digital
  animation.
- Transfer: Physical sequencing for arrangement: print candidate measures/sections as
  cards, lay out the arrangement order on the table, capture the layout — the card order
  becomes the score order. Reordering music by moving paper is faster to judge than
  cut/paste in a notation editor, especially in a group (ensemble committee) setting.

### 18. inFORM: Dynamic Physical Affordances and Constraints through Shape and Object Actuation
- Authors: Sean Follmer, Daniel Leithinger, Alex Olwal, Akimitsu Hogge, Hiroshi Ishii
- Venue: UIST 2013 — included in the TEI section thematically (shape displays / Tangible
  Media); venue is UIST, labelled as such.
- DOI: https://doi.org/10.1145/2501988.2502032
- Technique: A pin-based shape display facilitates (dynamic affordances), restricts
  (dynamic physical constraints) and manipulates (actuates passive objects on its surface).
- Transfer: Concept for a future "constraint desk": a surface under a printed score that
  physically resists/guides the hand — e.g. a raised ridge under measures that fail
  engraving constraints — making OMR uncertainty and notation rules *felt* during proofing,
  not just coloured on screen.

---

## E. Adjacent / foundational — NOT UIST/TEI, included because they are the direct prior art for music-on-paper (verify venue before citing as UIST/TEI)

### 19. Musink: Composing Music through Augmented Drawing
- Authors: Theophanis Tsandilas, Catherine Letondal, Wendy E. Mackay
- Venue: CHI 2009 (just before the 2010 window; Best Paper Award) — ADJACENT
- DOI: https://doi.org/10.1145/1518701.1518827
- Technique: Anoto digital pen on paper; composers draw their own notations, system offers
  *delayed, semi-structured interpretation* and a gesture browser — the user, not the
  recogniser, decides when/if ink becomes structured music (linked to OpenMusic).
- Transfer: The single most important design stance for OMR correction: **delayed
  interpretation**. Let the proofreader annotate freely on the scan first, browse candidate
  interpretations, and commit structure only when ready — do not force every pen stroke
  into MusicXML immediately.

### 20. Interactive Paper Substrates to Support Musical Creation
- Authors: Jérémie Garcia, Theophanis Tsandilas, Carlos Agon, Wendy E. Mackay
- Venue: CHI 2012 — ADJACENT
- DOI: https://doi.org/10.1145/2207676.2208316
- Technique: "Substrates" — paper components (whole pages to movable strips) that contain
  or control typed musical data; musicians physically link representation layers and create
  modular, reusable paper elements reflecting the structure of the digital data.
- Transfer: Movable paper strips as arrangement units: each strip = a voice/phrase with a
  known MusicXML identity; sliding strips to re-voice or re-order, with the digital score
  following the physical layout — substrates give OMR output a physical, rearrangeable form.

### 21. PaperID: A Technique for Drawing Functional Battery-Free Wireless Interfaces on Paper
- Authors: Hanchuan Li, Eric Brockmeyer, Elizabeth J. Carter, Josh Fromm, Scott E. Hudson,
  Shwetak N. Patel, Alanson Sample
- Venue: CHI 2016 — ADJACENT
- DOI: https://doi.org/10.1145/2858036.2858249
- Technique: Cheap RFID tags stuck/printed/drawn (conductive ink) on paper; signal
  disturbance from touch/cover/swipe/wave is classified into gestures — paper becomes a
  battery-free input device, demoed including a paper conducting baton controlling music.
- Transfer: Disposable interactive proof copies: print the OMR result, stick tags / conductive
  traces on it, and tap a measure to hear it, swipe to accept it — the paper proof is the
  review UI, and accepted/rejected state is sensed without a tablet.

### 22. Tangible Interfaces with Printed Paper Markers
- Authors: Clement Zheng, Peter Gyory, Ellen Yi-Luen Do
- Venue: DIS 2020 (Best Pictorial Honorable Mention) — ADJACENT
- DOI: https://doi.org/10.1145/3357236.3395578
- Technique: Printed ArUco fiducials are constructed/deconstructed by paper craft — folding,
  wetting, stretching, pressing a paper button joins/splits a marker, and CV reads the
  event; no electronics in the paper.
- Transfer: Print alignment/registration markers *in the margins of the working proof*:
  folding a corner, covering a marker, or pressing a paper "accept" tab registers review
  actions to the exact measure — and the same markers solve scan↔digital alignment when
  the annotated proof is re-scanned (physical/digital comparison, §3 of the brief).

---

## Cross-cutting patterns for MusicXML OMR Studio

1. **Correction as teaching (UIST IML):** LookHere + saliency (Zhou & Yatani) + SQLucid
   together define a loop no notation editor currently has: point to correct → gesture is
   training data → saliency shows where the model looked → step-level explanation is edited
   to re-run only that measure. This is the strongest novelty claim in this track.
2. **Fix-by-example at hierarchy level (STEPS / Proactive Wrangling / Sculpin / Multi-Click):**
   OMR errors are systematic, not random. Every one of these systems says: one demonstrated
   fix, generalised over an explicit hierarchy/structure, previewed, recorded as a script.
3. **Constraints as the editor (InterState / Sketch-n-Sketch / inFORM):** Music notation is
   unusually constraint-rich (meter, beaming, voice leading, spacing). Constraint-maintained
   direct manipulation on the staff — dragging output that rewrites MusicXML — is a
   defensible UIST-style contribution, distinct from "another OMR accuracy paper".
4. **The paper is not dead input (TEI + Musink/Substrates/PaperID/Printed Markers):**
   Delayed interpretation (Musink), movable substrates, and CV/RFID-sensed paper proofs all
   support a TEI-style contribution: an augmented-paper proofing workflow where the printed
   original, the annotated proof, and the MusicXML stay aligned and mutually controlling.
5. **Gap / caution:** Almost no UIST/TEI work targets *recognition-error correction for a
   structured symbolic domain* directly — the transfer above is genuinely open space, but
   claims should be framed as transfer + new instantiation, not as "UIST already did OMR".

## Excluded / not used
- reacTable (Jordà et al., TEI 2007) and Steimle, Designing Pen-and-Paper User Interfaces
  (TEI 2009): real and relevant, but before the 2010 window — cite as background only.
- Wrangler (Kandel et al.) itself is CHI 2011, DOI 10.1145/1978942.1979444; the UIST-track
  entry used here is its UIST 2011 companion, Proactive Wrangling (entry 1).
- Nothing in this file is marked UNVERIFIED: every DOI above was seen in a publisher,
  author, ACM DL, DBLP or Crossref source during this survey. Author list for entry 14
  (Tquencer) is abbreviated — check ACM DL for the complete list before formal citation.
