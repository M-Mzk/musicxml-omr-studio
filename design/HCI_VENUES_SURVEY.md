# HCI VENUES SURVEY — CHI / UIST / WISS (+ TEI / NIME / 国内）

*Survey date: 2026-12-11. Commissioned by the user ("CHIとかUISTとかWISSとかの研究みてみたら").*
*Method: three parallel researcher tracks (CHI / UIST+TEI / WISS+domestic+NIME), each verifying citations against publisher/author/proceedings sources. Raw notes: `design/hci_survey/track_chi.md`, `track_uist_tei.md`, `track_wiss_nime.md`. Venue status is labelled honestly throughout (CHI EA ≠ CHI full paper; CSCW is CHI-family, not CHI; non-venue neighbours are flagged). Nothing in the main lists is unverified; partial items are marked.*

**Headline finding.** The survey confirms and sharpens the project's position from the Claims Panel (`RESEARCH_CLAIMS.md`): every *mechanism* below is prior art somewhere. What does not exist anywhere we looked: (1) a notation editor whose corrections visibly teach the recogniser in-session, (2) paper proof-editing of an OMR draft where pen marks land on MusicXML structure, (3) fix-by-example generalised over the notation hierarchy for systematic OMR errors, and (4) any controlled measurement of verification interaction *for notation*. The novelty lives in these combinations and in the measurements — not in inventing gestures.

---

## (a) Annotated bibliography — by venue, technique-first

### CHI — music & notation

- **Cavez, Letondal, Pietriga & Appert — "Challenges of Music Score Writing and the Potentials of Interactive Surfaces," CHI 2024.** DOI 10.1145/3613904.3642079. Interview study of 9 composers via Cognitive Dimensions: scorewriters' rule enforcement blocks creation; remedy = pen+touch surfaces that *temporarily break structure* (deconstruct elements, break homogeneity/linearity).
- **Cavez, Letondal, Appert & Pietriga — "EuterPen: Unleashing Creative Expression in Music Score Writing," CHI 2025.** DOI 10.1145/3706598.3713488. Prototype that *selectively relaxes notation constraints* during pen+touch editing: lasso, pin-to-play, caret-insert, attribute-level selection, "pensieves" (free ink margins), relaxed/constrained pattern search. **The closest prior art to direct staff editing — and it has no source scan.**
- **Louie, Coenen, Huang, Terry & Cai — "Novice-AI Music Co-Creation via AI-Steering Tools" (Cococo), CHI 2020.** DOI 10.1145/3313831.3376739. AI-steering instead of generate-and-accept: Voice Lanes (pre-scope which voice/measures AI may fill), similarity/semantic sliders, multiple alternatives to audition.
- **Webb et al. — "Interstices," CHI 2019.** DOI 10.1145/3290605.3300818. The non-dominant hand's sustained hover/rest postures between gestures signal the anticipated next action — design pen+touch for two hands, not pen alone.
- **Matulic & Norrie — "Gesture Supported Document Creation on Pen and Touch Tabletops," CHI EA 2013.** Non-dominant-hand postures act as proprioceptive modifier keys, switching pen mode without widgets.
- **Leiva, Alabau & Vidal — "Error-proof, high-performance, and context-aware gestures for interactive text edition," CHI EA 2013** (journal version: Interacting with Computers 2015). DOI 10.1145/2468356.2468576. The same pen stroke is disambiguated by *what it lands on*, so users correct a machine transcription with ordinary proofreader's marks — the text-domain ancestor of OMR correction (CATTI lineage).

### CHI — verification & inspection of machine output (any domain)

- **Bansal et al. — "Does the Whole Exceed its Parts?," CHI 2021.** DOI 10.1145/3411764.3445717. Explanations raised acceptance of AI recommendations *regardless of correctness*; confidence display performed as well. Sets our evaluation bar: complementary performance (human+system > either alone).
- **Buçinca, Malaya & Gajos — "To Trust or to Think," PACM HCI (CSCW) 2021.** DOI 10.1145/3449287. Cognitive forcing (decide before seeing the suggestion; delay; opt-in) reduces overreliance — at a likeability cost.
- **Vasconcelos et al. — "Explanations Can Reduce Overreliance on AI Systems," PACM HCI (CSCW) 2023.** DOI 10.1145/3579605. Cost–benefit law (N=731): people verify only when verification is *cheaper than doing the task themselves*.
- **Kim, Vaughan, Liao, Lombrozo & Russakovsky — "Fostering Appropriate Reliance on LLMs," CHI 2025 (Honorable Mention).** DOI 10.1145/3706598.3714020. Explanations increased reliance on wrong answers; *sources* and *visible inconsistencies* reduced it — but most users never click a source link, so sources must be in place, not behind a click.
- **Smith-Renner et al. — "No Explainability without Accountability," CHI 2020.** DOI 10.1145/3313831.3376624. A feedback channel that visibly fails to change the model *destroys* trust — worse than no channel.
- **Xie et al. — "CheXplain," CHI 2020.** DOI 10.1145/3313831.3376807. Expert (physician) inspection by interrogation: query the AI output with your own annotations, retrieve similar cases, probe "what would change this?" — in the image itself.
- **Zhang, Liao & Bellamy — FAccT 2020** (neighbour, not CHI). DOI 10.1145/3351095.3372852. Confidence improves trust *calibration*, not joint accuracy.
- **Fok & Weld — AI Magazine 2024** (neighbour, synthesis). DOI 10.1002/aaai.12182. Meta-finding: every study achieving complementary performance used explanations that supported *verification*, not reasoning narration.

### CHI — paper / physical media

- **Weibel, Ispas, Signer & Norrie — "PaperProof: A Paper-Digital Proof-Editing System," CHI EA 2008** (pre-range classic, flagged). DOI 10.1145/1358628.1358682. Print on Anoto paper; proof-edit with ordinary marks (insert/delete/replace/move/annotate); strokes land on the *structural elements* of the digital document, not an ink layer.
- **Campos et al. — "Interactive Paper Displays," CHI EA 2023.** DOI 10.1145/3544549.3583932. Paper on a horizontal display: the screen shows through/around the sheet (pinhole paper, under-paper animation) — interactive paper with no electronics in the paper.
- **Rajaram & Nebeling — "Paper Trail," CHI 2022.** DOI 10.1145/3491102.3517486. Authoring *on paper first*: arranged physical paper artifacts become the digital scene's structure.

### UIST — demonstration, structure, teaching

- **Guo, Kandel, Hellerstein & Heer — "Proactive Wrangling," UIST 2011.** DOI 10.1145/2047196.2047205. Select data → system ranks/previews applicable transforms → accepted actions recorded as a reusable, auditable script.
- **Yessenov et al. — "A Colorful Approach to Text Processing by Example" (STEPS), UIST 2013.** DOI 10.1145/2501988.2502040. Programming-by-example over a *visible nested hierarchy*: demonstrate once on coloured blocks, system generalises over the hierarchy.
- **Horowitz, Hayatpur, Xia & Heer — "Sculpin," UIST 2025.** DOI 10.1145/3746059.3747651. Direct manipulation *on the structured data itself* via sculptable selections; every manipulation is recorded as an inspectable program.
- **Hempel & Chugh — "Sketch-n-Sketch," UIST 2016.** DOI 10.1145/2984511.2984575. Output-directed manipulation: dragging the rendered graphic rewrites the underlying program.
- **Oney, Myers & Brandt — "InterState," UIST 2014.** DOI 10.1145/2642918.2647358. Behaviour as live state machines + constraints that continuously maintain relationships during direct manipulation.
- **Zhang, Li, Arab & Oney — "Multi-Click," UIST 2025.** DOI 10.1145/3746059.3747780. One action propagates to many structurally analogous targets, variations managed in a grid.
- **Hinckley et al. — "Sensing Techniques for Tablet+Stylus Interaction," UIST 2014.** DOI 10.1145/2642918.2647379. Grip sensing (writing grip vs. pen-tucked vs. bare hand) invokes context tools without mode switches.
- **Pfeuffer et al. — "Bi-3D," UIST 2021.** DOI 10.1145/3472749.3474741. Pen does precise 2D work while the other hand's touch supplies the extra dimension simultaneously.
- **Zhou & Yatani — "LookHere," UIST 2022** (+ saliency companion, UIST 2021 Adjunct, DOI 10.1145/3474349.3480194). DOI 10.1145/3526113.3545648. The pointing gesture used in teaching is itself captured as in-situ annotation (16.3× faster model creation); a real-time saliency overlay shows *where the model looked*, exposing confident-but-wrong-region failures.
- **Tian et al. — "SQLucid," UIST 2024.** DOI 10.1145/3654777.3676368. Step-by-step natural-language explanation with hover-linked visual correspondence; the user edits the *explanation of the wrong step* and only that step regenerates.

### TEI (+ adjacent music-on-paper)

- **Tomás — "Tangible Scores," TEI 2016.** DOI 10.1145/2839462.2856344. The instrument's engraved surface *is* the score — tactile patterns read by the body double as the control surface.
- **Vetter et al. — "Tquencer," TEI 2018.** DOI 10.1145/3173225.3173233. Physical tokens + transparent overlays that reassign token meaning — layered tangible sequencing.
- **Suzuki et al. — "LiftTiles," TEI 2020.** DOI 10.1145/3374920.3374941. Snap-together inflatable shape-changing blocks for rapid room-scale prototyping.
- **Ranjan et al. — "Paper Playground," TEI 2025** and **"Cartoonimator," TEI 2025.** DOIs 10.1145/3689050.3705981 / 10.1145/3689050.3704955. CV watches ordinary paper artefacts (drawn controls, ordered paper frames) and drives the digital model — paper as input with no electronics in the paper.
- **Follmer et al. — "inFORM," UIST 2013** (TEI-lineage shape display). DOI 10.1145/2501988.2502032. Pin display that facilitates, physically restricts, and actuates objects.
- *Adjacent (CHI, flagged):* **Tsandilas, Letondal & Mackay — "Musink," CHI 2009.** DOI 10.1145/1518701.1518827. Digital pen on paper; **delayed, semi-structured interpretation** — the user decides when ink becomes structured music. **Garcia, Tsandilas, Agon & Mackay — "Interactive Paper Substrates," CHI 2012.** DOI 10.1145/2207676.2208316. Movable paper strips/pages that contain/control typed musical data and link representation layers. **Li et al. — "PaperID," CHI 2016.** DOI 10.1145/2858036.2858249. Battery-free RFID/conductive-ink paper interfaces (demoed with a paper conducting baton). **Zheng, Gyory & Do — "Tangible Interfaces with Printed Paper Markers," DIS 2020.** DOI 10.1145/3357236.3395578. Folding/wetting/pressing paper joins or splits printed fiducials — paper craft as input events.

### WISS （日本ソフトウェア科学会）

- **湊 祥輝・宮下 芳明 — 「時間とクロマが循環する音楽をトーラス面上で制作するシステム」, WISS 2022.** wiss.org/WISS2022Proceedings/data/3-B11.pdf. Staff/piano-roll replaced by a torus (time wraps × chroma wraps) + Shepard tones — a working composition system on a broken representation assumption.
- **中野 倫靖・加藤 淳・渡邉 研斗・濱崎 雅弘・後藤 真孝 — 「歌詞に基づく歌声アノテーションのためのインタフェース構築」, WISS 2024.** A known symbolic scaffold (lyrics) structures the correction/labelling of messy audio-derived data — the direct analogue of correcting OMR against musical structure.
- **倉持 友哉・濱崎 雅弘・中野 倫靖 — "MusicCommentVisualizer," WISS 2023, Best Paper.** wiss.org/WISS2023Proceedings/data/18.pdf. Situation/emotion words extracted from video comments become a directly manipulable distribution; every recommendation shows its justifying comments (evidence).
- **松浦 知也・城 一裕 — "mimium," WISS 2021.** wiss.org/WISS2021Proceedings/data/T07.pdf (FARM 2021, DOI 10.1145/3471872.3472969). A music language from two minimal semantics — representation/language design argued from first principles, with a running implementation.
- **高瀬 凌平 他 — 「ピアノ演奏による楽譜検索システムの提案」, WISS 2014 (demo).** Playing a few notes *is* the query — no explicit search command; the natural activity doubles as the interface.
- **濱中 敬人・坂本 大介・五十嵐 健夫 — 「一般化弦楽器に対する調弦を考慮した単旋律楽譜編曲システム」, WISS 2015 (demo).** Arrangement as constraint optimisation over a generalised instrument model (strings/frets/tuning), choosing the easiest tuning — not mere transposition.
- **金杉 季実果・宮下 芳明 — 「マルチタッチジェスチャによって変形可能な鍵盤インタフェース」, WISS 2018 (demo).** Pinch/stretch a keyboard to locally enlarge the keys you are about to play — a fixed physical layout made malleable.
- **福家 悠人・竹川 佳成・柳 英克 — 「モチベーションを考慮したピアノ学習支援システム」, WISS 2014 (demo).** Projected guidance with **graded mistake tolerance** (modes A–F decompose score-reading cognition); errors outside the current focus are forgiven instead of halting the learner.
- **栗原 一貴・後藤 真孝・緒方 淳・五十嵐 健夫 — 「音声ペン (Speech Pen)」, WISS 2005** [partially verified: title/authors/venue confirmed, publisher PDF URL not re-opened]. Predictions appear at the pen tip; trace to accept, or ignore for free. Its explicit design goal — *you do not have to correct every recognition error* — is the philosophical template for OMR correction UX.
- **WISS 2025 (programme):** 池谷・伊藤 "PracToneVis" (LLM natural-language feedback on practice, user study n=10) and 中澤 他 "PrefTolerance" (preference *and tolerance* as separately manipulable per-element objects). Calibration for the current WISS centre of gravity.

### 日本国内（Interaction / IPSJ / ヒューマンインタフェース学会）

- **渡邉 ふみ子・藤代 一成・平賀 瑠美 — 「デジタルスコアによる楽曲学習支援インタフェース」(BRASS), 情報処理学会論文誌 45(3), 2004.** Conceptual score model + level-of-detail control; comments/links anchored to score objects. The domestic foundation for "a digital score is a model, not a picture."
- **後藤 真孝 他 — 「Songle」, インタラクション 2012, Best Paper** (IPSJ Journal 54(4), 2013). Deployed public service: automatic music understanding visualised as a music map, with an in-flow user error-correction interface whose corrections improve the shared corpus. **The domestic precedent for "AI proposes, users correct, corpus improves" — any Japanese submission must differentiate from Songle explicitly.**
- **竹川 佳成・寺田 努・塚本 昌彦 — 「リズム学習を考慮したピアノ演奏学習支援システム」, インタラクション 2012.** Projection onto the physical keyboard; duration visualised as lengths on a staff-based display, deliberately not piano-roll.
- **金子 昌賢 — 「意味を奏でる楽器『輪音』」, インタラクション 2013.** Manipulate musical *intention* (mode, chord function) on a wheel; the system generates the concrete notes — two editing levels, surface and intention.
- **宮下 芳明・西本 一志 — 「演奏者の触発インタフェースとしての楽譜」, ヒューマンインタフェース学会論文誌 7(2), 2005.** The score as an *output/inspiration* interface (moving graphic score, temperature score), validated in live performance — a domestic venue exists for well-argued notation *concept* papers.
- **Nakano, Goto, Ogata & Hiraga — "Voice Drummer," UIST 2005 demo** (IPSJ Journal version 2007, SIGMUS lineage). Sing drum onomatopoeia → recognised → written as a drum score; explicitly targets notation input and arrangement.

### NIME / TENOR (selective, mechanism-transfer only)

- **Jordà & Alonso — "scoreTable*," NIME 2006.** DOI 10.5281/zenodo.1176855. The reacTable turned into a tangible score editor; contrasts synchronous (performance) vs. asynchronous (editing) use of the same surface.
- **Fober, Orlarey & Letz — "INScore," NIME 2011.** OSC-driven augmented scores mixing MusicXML rendering, images, signals and self-modifying interactive components; web version (INScoreWeb) exists. The closest existing architecture for scan + MusicXML + playback + correction as co-present synchronised objects.
- **Orio, Lemouton & Schwarz — "Score Following: State of the Art," NIME 2003.** HMM score following; names the two enduring failure sources (performer deviation, pitch detection). The alignment machinery is reusable *offline* as proofreading QA.
- **Hamel — "Integrated Interactive Music Performance Environment" (NoteAbilityPro + Max/MSP), NIME 2006.** DOI 10.5281/zenodo.1176917. A full notation editor embedding performance/control data in the score — precedent for carrying provenance *inside* the score.
- **Hope & Vickery — "Decibel ScorePlayer," TENOR 2015** (flagged: TENOR, not NIME). Network-synchronised graphic scores across an ensemble's tablets with a drawing layer — distributed part review/merge.

**Citation traps (do not propagate):** the CHI-TRAIT workshop PDF of Vasconcelos et al. carries a placeholder DOI (10.1145/1122445.1122456) that is *not* that paper — cite DOI 10.1145/3579605. Buçinca et al. and Vasconcelos et al. are CSCW (PACM HCI), not CHI, despite frequent mis-citation. Zhang et al. is FAccT 2020, not CHI.

---

## (b) Transfer table — technique → scan / edit / arrange

| # | Technique (source) | Scan→data | Correction / editing | Arrangement |
|---|---|---|---|---|
| T1 | Delayed interpretation; ink first, structure on commit (Musink, CHI 2009) | — | Annotate freely on the scan; candidate interpretations browsed; commit to MusicXML only when ready | Sketch arrangement ideas as ink over the score before they become notes |
| T2 | Proof marks land on document structure (PaperProof, CHI EA 2008; Leiva et al., CHI EA 2013) | Print the OMR draft as the working proof | Engraver's pen marks (delete/insert/move) on paper map to MusicXML elements, not an ink layer | Paper marks like "cue this in flutes" become arrangement operations |
| T3 | Correction gesture = training annotation + saliency (LookHere, UIST 2022; saliency, UIST 2021 Adj.) | Pointing localises glyphs for the recogniser | Every fix silently trains the per-score model; "where the model looked" heatmap exposes confident-but-wrong reads | — |
| T4 | Feedback must visibly change the model (Smith-Renner, CHI 2020) | — | In-session re-recognition after N fixes, with the delta shown ("3 similar errors fixed") — or don't promise learning at all | — |
| T5 | Fix-by-example over a visible hierarchy (STEPS, UIST 2013; Proactive Wrangling, UIST 2011; Multi-Click, UIST 2025) | — | Fix one measure; system generalises to all structurally matching measures (OMR errors are systematic — cf. EXP-001 cello), previewed, recorded as a replayable correction script | One demonstrated re-voicing generalises across all parallel passages |
| T6 | Sculpt the data itself; edits recorded as programs (Sculpin, UIST 2025; Sketch-n-Sketch, UIST 2016) | — | Selection expands note→chord→measure→parallel voices; the edit is stored as an inspectable MusicXML transform | Arrangement = a library of named, reusable transforms |
| T7 | Live constraints as the editor (InterState, UIST 2014) | — | Meter/beam/accidental constraints maintained during dragging; unsatisfiable measures flagged in real time, not in a post-hoc error list | Constraint solver reflows parts after transposition |
| T8 | Verification cheaper than redoing; sources in place; inconsistencies surfaced (Vasconcelos, CSCW 2023; Kim, CHI 2025; Fok & Weld 2024) | Scan is the source — persistent underlay / per-symbol flicker, never behind a "view source" click | One-click play-the-measure; rule violations rendered *on the staff* as the inconsistency signal | Play the arranged part against the original to verify by ear |
| T9 | Multiple alternative readings, auditioned (Cococo, CHI 2020) | Re-recognition scoped by voice/staff region (Voice Lanes) | Uncertain measures offer 2–3 candidate readings to *hear* and pick, instead of one silently committed reading | Alternative voicings generated per passage, auditioned side by side |
| T10 | Cognitive forcing, rationed (Buçinca, CSCW 2021) | — | Blind first pass only for low-confidence measures: commit your reading before the OMR output is revealed, then see the diff | — |
| T11 | Graded tolerance per pass (Fukuya/Takegawa, WISS 2014; PrefTolerance, WISS 2025) | — | Declare a pass focus ("rhythm only"); other error classes suppressed/deferred — motivation-preserving correction | Per-element tolerance sliders (pitch strict / rhythm lenient) steer suggested fixes |
| T12 | No-correction-by-design (Speech Pen, WISS 2005) | — | Suggestions appear in place; accept = one gesture; ignoring costs nothing; the scan stays legitimate | — |
| T13 | Play/sing it to fix it (Takase et al., WISS 2014; Voice Drummer, UIST 2005) | Play a phrase to *find* the matching scanned measure | Vocalise/play the correct rhythm over a misread measure; system aligns it to notation | Play a line to assign it to an instrument |
| T14 | Score following as QA (Orio et al., NIME 2003; Antescofo, ICMC 2008) | — | Play through the corrected score; follower flags where performance and notation diverge = candidate remaining errors | — |
| T15 | Movable paper substrates / tokens (Paper Substrates, CHI 2012; Tquencer, TEI 2018; Cartoonimator, TEI 2025) | Printed pages/systems as physical tokens | — | Strips/cards = voices/sections with MusicXML identity; rearranging paper reorders/re-voices the digital score |
| T16 | Representation-breaking views (torus notation, WISS 2022; deformable keyboard, WISS 2018; BRASS LOD, IPSJ 2004) | Error-density LOD overview → detail navigation | Loop/wrap view for repetitive passages where OMR errors repeat; focus+context measure stretching for dense passages | Intention-level editing (Rin-ne, Interaction 2013): operate on chord function, generate notes |
| T17 | Augmented-score scene (INScore, NIME 2011; Hamel, NIME 2006) | Scan image, MusicXML, playback, provenance as co-present synchronised objects | Provenance (confidence, source crop, correction history) carried *in* the score, surviving export | Ensemble tablets sync parts for distributed review (ScorePlayer, TENOR 2015) |

---

## (c) Project ideas — Mission / Solution / Evaluation, with honest novelty checks

### Idea 1 — 「直すたびに賢くなる校正」: correction-as-teaching with a visible learning loop
- **Mission:** OMR errors are systematic per score/engraver (EXP-001: homr's errors concentrated in the cello part, one consistent misreading pattern). Today a corrector fixes the same misreading dozens of times, and the recogniser learns nothing — the correction session's knowledge evaporates on export.
- **Solution:** Every correction gesture doubles as localised training annotation for a per-score adaptation layer (LookHere's gesture-as-annotation, T3); after a small number of fixes the system re-recognises the remaining pages *in-session* and shows the delta on the staff ("your 12 fixes repaired 3 more measures") — closing the accountability loop Smith-Renner showed is mandatory. A saliency-style "where the model looked" overlay is available per glyph for confident-but-wrong reads.
- **Evaluation:** On real multi-engine OMR output over full movements: fixes-to-canonical per page with vs. without the adaptation loop (primary), false-acceptance rate, and corrector trust ratings. Baseline = the current Review UI (static output, no learning).
- **Novelty check:** LookHere (UIST 2022) is object-teaching for vision models, not symbolic recognition; no notation editor or OMR tool found in this survey closes this loop. The mechanism components are prior art; the instantiation in OMR correction + the measurement are open. **Not already done, to the survey's knowledge.**

### Idea 2 — PaperProof for scores: proof-edit the printed OMR draft, marks land on MusicXML
- **Mission:** Professional score proofreading is still a paper practice (see Round-2 engraving track); forcing engravers into a screen editor first discards their fastest, most practised skill — the proofreader's mark — and their preferred verification surface, the printed page.
- **Solution:** Print the OMR draft (with margin fiducials); the corrector marks it with ordinary proof gestures using a digital pen (or re-scans the marked proof, Paper Playground-style CV). Marks are disambiguated by the musical object they land on (Leiva) and applied to MusicXML *structure* (PaperProof's structural landing), with Musink-style delayed interpretation: ink is browsed as candidate operations and committed in batch, not forced stroke-by-stroke.
- **Evaluation:** Engravers/proofreaders correct the same OMR draft on paper vs. in the v3 screen UI: time-to-canonical, residual errors per 100 notes, and preference/workload. Falsifier: paper is not faster or not more accurate for the target users.
- **Novelty check:** PaperProof did text (OpenOffice); Musink did free composition; Leiva did text transcription. **No system found that proof-edits a machine transcription of music on paper with structural landing.** This is the survey's clearest open slot — and it fits the user's stated end-form (scan in, editable data out) while meeting professionals in their existing practice.

### Idea 3 — Fix-by-example over the notation hierarchy
- **Mission:** OMR misreadings repeat systematically (same glyph, same context, same wrong reading — EXP-001's flattened dotted rhythms). Fixing instances one by one wastes the corrector's pattern knowledge and invites inconsistency (fix 9 of 10 occurrences).
- **Solution:** The corrector fixes one measure; the system generalises the fix over the visible notation hierarchy (movement > system > measure > voice > note, STEPS-style), previews all matching instances (Multi-Click-style grid for per-instance accept/reject), and records the result as a named, replayable correction script (Proactive Wrangling / Sculpin) that can be re-run on the next movement or the next engine's output.
- **Evaluation:** Corrections needed per movement with vs. without generalisation; over-generalisation rate (false fixes applied) as the harm endpoint; script reuse rate across movements.
- **Novelty check:** PBE/generalised editing is established for data wrangling and text (Wrangler/STEPS/Multi-Click/Sculpin) — **for notation correction it was not found**. Honest framing: transfer + new instantiation, with the over-generalisation harm measurement as the research content.

### Idea 4 — Verification by ear: scoped alternatives, auditioned against an in-place source
- **Mission:** For an uncertain measure, the fastest reliable check a musician has is listening — yet OMR tools commit one reading silently, and the scan (the only oracle) sits behind clicks that Kim et al. showed users don't make. Verification that costs more than re-transcribing doesn't happen (Vasconcelos).
- **Solution:** For low-confidence measures the system generates 2–3 candidate readings (scoped re-recognition, Cococo's Voice Lanes), each auditionable by one gesture (pin-to-play), with the scan crop persistently underlaid and notation-rule violations rendered on the staff as the inconsistency signal. The corrector picks by ear + eye; the choice and its evidence are logged.
- **Evaluation:** Planted/real error detection rate and time per measure: alternatives+audition vs. single-reading baseline vs. confidence-heatmap baseline; overreliance (accepting the top candidate when wrong) as co-primary.
- **Novelty check:** Alternatives and steering are Cococo's (generation, not recognition); multi-candidate *recognition* readings with audio audition as a verification interface was not found in OMR or notation tools. Components are prior art; the combination + measurement are the claim — consistent with the panel's stance that novelty attaches to measurements.

### Idea 5 — Tolerance-graded correction passes （許容度つき校正パス) — the WISS-shaped one
- **Mission:** A strict all-errors checker makes correction feel like being blocked by the strictest examiner; correctors abandon passes or rubber-stamp. Fukuya/Takegawa showed graded tolerance preserves motivation in piano learning; Speech Pen showed recognition UX succeeds when *not* correcting is free. OMR correction has no equivalent: every pass shows every error class at full strictness.
- **Solution:** Correction organised as named passes with declared focus and per-class tolerance (e.g. "rhythm pass": rhythm errors blocking, pitch errors deferred and dimmed; tolerances adjustable per element, PrefTolerance-style, with the admitted-fix count visualised). Passes compose into the Henle-style multi-pass protocol from Round 2, and deferred errors remain *located* (they are scheduled, not hidden).
- **Evaluation:** Completion rate and residual errors after a full correction session, graded-pass vs. flat issue list, at equal total time; workload (TLX) and abandonment as co-primaries. Interaction with error class is the predicted effect (Round-2 R2-2 design).
- **Novelty check:** Graded tolerance exists in learning support (WISS 2014) and tolerance-as-object in recommendation (WISS 2025); in OMR/notation correction it was not found. **This is the most WISS-native idea in the set**: an experience-design claim on a working system, demo-able in 30 seconds ("watch the score relax"), with domestic precedents the WISS audience will recognise and judge it against.

*Also in the table, not promoted to full ideas:* tangible arrangement substrates (T15 — TEI-shaped, needs hardware time), play-it-to-fix-it query (T13 — strong demo, thinner claim), score-following-as-QA (T14 — good second paper, machinery is prior art).

---

## (d) Venue fit — what each venue rewards

- **CHI** rewards a *generalizable finding with a controlled study*: complementary performance, overreliance rates, cost-of-verification laws. For this project, CHI is where the **measurement claims** go (Claims 1–3, Idea 4's study) — a system alone, however polished, is not enough; reviewers will ask "what do we learn that transfers beyond music?" Answer with the verification-cost and detection-profile results, using music as the demanding testbed.
- **UIST** rewards a *new interaction technique, implemented deeply, with the mechanism itself as the contribution* (plus a study showing the technique works). Ideas 1 and 3 are UIST-shaped: the correction-as-teaching loop and hierarchy-generalised fixes are techniques, statable in one sentence, demoable as algorithms — UIST reviewers will probe the generalisation's precision/recall and the loop's actual adaptation mechanism, so those must be real, not mocked.
- **WISS** rewards a *working system that breaks a representation everyone assumed fixed, demo-able live in 30 seconds, plus an experience-design argument* (tolerance, motivation, no forced correction), discussed openly rather than archival-reviewed. The torus notation, deformable keyboard, Speech Pen and Songle-lineage works show the shape: playful reframing + real users + honest discussion. Idea 5 (and a PaperProof-for-scores demo, Idea 2) fit WISS *now*, before the CHI-grade studies exist — and WISS discussion is the cheapest way to get the domestic community's reaction (including the inevitable Songle comparison) early. For a Japanese HCI lab, the natural ladder is: **WISS (system + experience claim) → UIST (technique) → CHI (measurement)**, with TENOR/Music Encoding Conference as the domain-community venue in parallel.
- **TEI** rewards the *physical form itself* being the contribution (T15 substrates, tangible scores) — only aim here if the paper/tangible version becomes real. **NIME** rewards tools judged *in live performance use* — relevant if play-it-to-fix-it (T13/T14) matures into a performance-adjacent tool.

**One-line summary for the user:** 先行研究が全部埋めているのは「部品」で、空いているのは「OMR校正という仕事そのもの」— 特に (1) 直すたびに賢くなるループ、(2) 紙の校正がMusicXML構造に着地する仕組み、(3) 系統的誤りへの例示一括修正、(4) 耳で検証する代替読み提示、(5) 許容度つき校正パス。WISSには (5) か (2) のデモ、CHIには (4) の測定、UISTには (1) か (3) の技術、がそれぞれ刺さる形になっている。
