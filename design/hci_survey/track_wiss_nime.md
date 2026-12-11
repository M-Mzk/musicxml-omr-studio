# HCI Literature Survey — Track: WISS + Japanese Domestic + NIME

Project: **MusicXML OMR Studio** — scan printed sheet music (OMR) → editable MusicXML → human correction of recognition errors → arrangement.
Researcher track: WISS (Workshop on Interactive Systems and Software, 日本ソフトウェア科学会) / other Japanese domestic HCI (IPSJ HCI, Human Interface Society, Interaction symposium, SIGMUS) / NIME (selective).
Compiled: 2026-12-11. All items below were verified via web search against wiss.org PDFs, IPSJ / interaction-ipsj.org PDFs, NIME proceedings (nime.org / Zenodo), AIST staff pages, or publisher / NDL records in this session. URLs are copied verbatim from search results. Where a DOI / exact PDF could not be confirmed, this is marked **[partially verified]** — do not cite page numbers for those without re-checking the PDF.

How to read each entry: **Technique** (1–2 lines) + **Transfer** to scan → edit → arrange (1 line) + **WISS-interest** note for WISS-track items.

---

## 1. WISS — Workshop on Interactive Systems and Software

WISS is non-refereed / non-archival in its classic form (papers state "Copyright is held by the author(s). This paper is nonrefereed and non-archival"), with long papers, demo papers, live demos, and famously discussion-heavy sessions. The items below are ordered roughly by direct relevance to notation, not chronology.

### W1. 時間とクロマが循環する音楽をトーラス面上で制作するシステム
*Making Music on a Torus where Time and Chroma Circulate*
- **Authors:** 湊 祥輝 (Shoki Minato), 宮下 芳明 (Homei Miyashita) — Meiji University
- **Venue:** WISS 2022, paper 3-B11
- **URL:** https://www.wiss.org/WISS2022Proceedings/data/3-B11.pdf
- **Technique:** Replaces the flat Euclidean staff / piano-roll (time × pitch) with a torus surface: time wraps in one direction, chroma (12 pitch classes) wraps in the other. Combined with Shepard tones, it can notate endless ascending/descending scales within 12 tones. A working composition system, not just a visualisation.
- **Transfer:** A reminder that MusicXML need not be edited only as a flat staff — a wrapped / loop-aware view (repeats, ostinato, circular chroma) could be an alternative correction view for repetitive passages where OMR errors repeat identically.
- **WISS-interest:** Pure WISS move: take a representation everyone assumes is fixed (the staff), find its hidden topological assumption, break it, build it, and demo music made with it. Novel notation as interaction.

### W2. 歌詞に基づく歌声アノテーションのためのインタフェース構築
*Building an Interface for Singing-Voice Annotation Based on Lyrics*
- **Authors:** 中野 倫靖 (Tomoyasu Nakano), 加藤 淳 (Jun Kato), 渡邉 研斗 (Kento Watanabe), 濱崎 雅弘 (Masahiro Hamasaki), 後藤 真孝 (Masataka Goto) — AIST
- **Venue:** WISS 2024 (32nd WISS), Proceedings pp. 46–54 (per AIST author pages)
- **URL:** Author record: https://staff.aist.go.jp/t.nakano — proceedings: https://www.wiss.org/WISS2024Proceedings/
- **Technique:** An annotation interface that uses lyrics as the scaffold for aligning / labelling singing voice — i.e. a known symbolic sequence (lyrics) is used to structure correction/labelling of messy audio-derived data, rather than annotating raw audio free-form.
- **Transfer:** Direct analogue for OMR correction: use the known symbolic scaffold (measure structure, lyrics if present, expected pitch contour) as the anchor for annotation, and let the human correct *against* that scaffold instead of editing pixels/notes in a vacuum.
- **WISS-interest:** AIST's pattern at WISS: a real deployed-service problem (Songle/TextAlive ecosystem), a concrete interface built to fix the data-quality bottleneck, presented as a usable system.

### W3. MusicCommentVisualizer: 音楽動画へのコメントの可視化に基づく音楽推薦・鑑賞インタフェース
*MusicCommentVisualizer: A Music Recommendation and Listening Interface Based on Visualising Comments on Music Videos*
- **Authors:** 倉持 友哉 (Yuya Kuramochi, Univ. of Tsukuba), 濱崎 雅弘 (Masahiro Hamasaki, AIST), 中野 倫靖 (Tomoyasu Nakano, AIST)
- **Venue:** WISS 2023 — **Best Paper Award (最優秀論文賞)**
- **URL:** https://www.wiss.org/WISS2023Proceedings/data/18.pdf ; award report: https://www.imis.tsukuba.ac.jp/archives/5957
- **Technique:** Automatically extracts situation- and emotion-words from YouTube comments on music videos, visualises them as an interactively manipulable frequency distribution; selecting a situation/emotion generates a playlist and shows the comments that justify each recommendation.
- **Transfer:** For OMR: visualise *why* the recogniser is uncertain (distribution of alternative readings per measure) as a manipulable overview, and always show the evidence (the scan crop) that justifies a suggested correction — explainable correction, not silent auto-fix.
- **WISS-interest:** Award-winning formula: an everyday, slightly messy data source (comments) + a playful visual interface that makes the invisible (context/emotion) directly manipulable + a working end-to-end system.

### W4. mimium: 音と音楽のための自己拡張性の高いプログラミング言語の設計と実装
*mimium: Design and Implementation of a Highly Self-Extensible Programming Language for Sound and Music*
- **Authors:** 松浦 知也 (Tomoya Matsuura), 城 一裕 (Kazuhiro Jo) — Kyushu University
- **Venue:** WISS 2021 (29th WISS), paper T07. International version: FARM 2021, DOI 10.1145/3471872.3472969
- **URL:** https://www.wiss.org/WISS2021Proceedings/data/T07.pdf
- **Technique:** A music programming language built by adding only two minimal semantics to extended lambda calculus — time-specified function execution (`@` operator / temporal recursion) and stateful functions as unit generators — JIT-compiled via LLVM, so filters/oscillators are definable *in* the language itself.
- **Transfer:** Design lesson for the Studio's internal model: keep the score model minimal and self-extensible (a small core of note/measure primitives + user-definable transforms) rather than a large fixed feature list — arrangements then become programs over the score, not menu operations.
- **WISS-interest:** WISS rewards a *language / representation* contribution argued from first principles, with an implementation that actually runs. Also relevant culturally: the author later framed this as "music civil engineering" (音楽土木工学) — infrastructure thinking, which suits an OMR pipeline paper.

### W5. ピアノ演奏による楽譜検索システムの提案
*A Proposal for a Sheet-Music Search System by Piano Performance*
- **Authors:** 高瀬 凌平 (Ryohei Takase), 足達 花絵, 岡部 正幸, 吉田 光男, 梅村 恭司 (Kyoji Umemura) — Toyohashi University of Technology
- **Venue:** WISS 2014, demo paper 047
- **URL:** http://www.wiss.org/WISS2014Proceedings/demo/047.pdf
- **Technique:** Play a few notes on an electronic piano (MIDI) and the system searches a database of scores stored as "transparent PDF" scores and displays the matching score — *no explicit search command*; playing *is* the query, so the player never has to stop and issue an instruction.
- **Transfer:** Query-by-playing for correction: hum/play the intended phrase to find and align the corresponding scanned measure, or to disambiguate an OMR reading ("it should sound like this") — performance as a correction query, not just keyboard/mouse editing.
- **WISS-interest:** Removes an explicit mode/command entirely — the natural activity (playing) doubles as the interface. That "no extra instruction needed" elegance is a classic WISS demo delight.

### W6. 一般化弦楽器に対する調弦を考慮した単旋律楽譜編曲システムの提案
*A Monophonic Score Arrangement System for Generalised String Instruments Considering Tuning*
- **Authors:** 濱中 敬人, 坂本 大介 (Daisuke Sakamoto), 五十嵐 健夫 (Takeo Igarashi) — University of Tokyo
- **Venue:** WISS 2015, demo paper 1-R20
- **URL:** http://www.wiss.org/WISS2015Proceedings/demo/1-R20.pdf
- **Technique:** Defines a generalised string-instrument model (string count, frets, tuning) and, given a monophonic melody, searches over candidate tunings to output the fingering under the *easiest* tuning — arrangement as constraint optimisation over instrument affordances, not just pitch transposition.
- **Transfer:** This is the arrangement half of the Studio in miniature: arranging scanned music for a different instrument should optimise playability (range, fingering, tuning) and *show* the cost, not merely transpose pitches in MusicXML.
- **WISS-interest:** Igarashi-lab style: a well-scoped algorithmic core wrapped in a system a musician can actually try in the demo, generalising a problem (any string instrument) that prior work handled case-by-case.

### W7. マルチタッチジェスチャによって変形可能な鍵盤インタフェースの試作
*Prototype of a Keyboard Interface Deformable by Multi-Touch Gestures*
- **Authors:** 金杉 季実果 (Kimika Kanasugi), 宮下 芳明 (Homei Miyashita) — Meiji University
- **Venue:** WISS 2018, demo paper 1-A23
- **URL:** https://www.wiss.org/WISS2018Proceedings/demo/1-A23.pdf
- **Technique:** A mobile keyboard you can pinch, stretch and locally enlarge — expand just the keys you are about to play, shift octaves by gesture — so a small screen can still present a wide range and help beginners who cannot yet map staff pitch to key position.
- **Transfer:** Deformable / focus+context editing for dense scores: locally magnify and stretch the measure being corrected (more room for accidentals, tuplets, fingering) while keeping the surrounding staff visible — direct manipulation of the *notation geometry itself*.
- **WISS-interest:** Takes a supposedly fixed physical layout (88 keys) and makes it malleable with a gesture everyone already knows. Small, instantly understandable in a 30-second demo, with real implications.

### W8. モチベーションを考慮したピアノ学習支援システム設計と実装
*Design and Implementation of a Piano Learning Support System Considering Motivation*
- **Authors:** 福家 悠人, 竹川 佳成 (Yoshinari Takegawa), 柳 英克 — Future University Hakodate
- **Venue:** WISS 2014, demo paper 092
- **URL:** https://www.wiss.org/WISS2014Proceedings/demo/092.pdf
- **Technique:** Projects the next keys onto a MIDI keyboard, but crucially introduces graded *mistake tolerance*: learning modes A–F decompose score-reading cognition (note existence → number of chord tones → pitch intervals → absolute pitch), so the system forgives errors outside the current learning focus instead of halting.
- **Transfer:** The single most transferable correction idea in this track: **graded error tolerance for OMR correction** — let the editor declare a focus (e.g. "rhythm only this pass") and suppress / defer all other error classes, so correction does not feel like being blocked by the strictest checker. Motivation-preserving correction.
- **WISS-interest:** Reframes a technical system around a human feeling (frustration / motivation) and validates it with users — WISS values the *experience design* argument, not only the algorithm.

### W9. 音声ペン：音声認識結果を手書き文字入力で利用できる新たなペン入力インタフェース
*Speech Pen: A New Pen Input Interface Capable of Utilising Speech Recognition for Handwriting*
- **Authors:** 栗原 一貴 (Kazutaka Kurihara), 後藤 真孝 (Masataka Goto), 緒方 淳 (Jun Ogata), 五十嵐 健夫 (Takeo Igarashi)
- **Venue:** WISS 2005
- **URL:** Search-verified PDF via: https://happylibus.com/doc/359371/ (WISS 2005 proceedings paper; original wiss.org PDF not re-opened in this session — **[partially verified]** for URL, verified for authors/title/venue from the PDF text)
- **Technique:** Speech + handwriting recognition run in the background during a lecture; predicted continuations appear around the pen tip and the writer can trace-to-accept one, or simply ignore all predictions and keep writing. Recognition is used only when it helps.
- **Transfer:** **The philosophical template for the whole Studio.** Its explicit inversion — design a situation where "you do NOT have to correct every recognition error" — is exactly how OMR correction should feel: suggestions appear in place, accepting is one gesture, ignoring costs nothing, and the original (scan / handwriting) remains legitimate.
- **WISS-interest:** A 2005 WISS classic in spirit: it does not claim better recognition accuracy; it claims a better *relationship* to unavoidable recognition error. That reframing is what WISS discussion sessions reward most.

### W10. PracToneVis：管楽器奏者のためのLLMを用いた基礎練習支援システム / PrefTolerance (two WISS 2025 music systems)
- **PracToneVis authors:** 池谷 優希 (Yuki Ikeya), 伊藤 貴之 (Takayuki Ito) — Ochanomizu University. **PrefTolerance authors:** 中澤 一輝, 佃 洸摂, 中野 倫靖, 後藤 真孝 — Univ. of Tsukuba / AIST.
- **Venue:** WISS 2025 (33rd WISS), programme items [19] and [14]
- **URL:** https://www.wiss.org/WISS2025/program.html
- **Technique:** PracToneVis: visualises long-tone practice (volume / pitch / timbre — timbre via clustering of harmonic feature vectors), scores stability, and adds LLM natural-language feedback; evaluated with 10 flute players. PrefTolerance: a music recommender where the user rates preference *and tolerance* (how similar is still acceptable) separately per element (voice / accompaniment / lyrics), and the interface visualises how the recommendation set changes.
- **Transfer:** (a) PracToneVis — pair every OMR correction with a generated natural-language *explanation + playback* so the corrector can verify by ear, not only by eye. (b) PrefTolerance — expose per-element tolerance sliders in correction (pitch strict / rhythm lenient, etc.) and visualise how many suggested fixes that admits.
- **WISS-interest:** Shows the current (2025) WISS centre of gravity: LLM-in-the-loop feedback and *preference/tolerance as a first-class manipulable object*, on top of a working system with a small user study. Useful calibration for how a 2026/27 WISS submission would be judged.

---

## 2. Other Japanese Domestic HCI / Music Informatics

### J1. デジタルスコアによる楽曲学習支援インタフェース (BRASS)
*A Digital Score Interface for Assisting Music Learning*
- **Authors:** 渡邉 ふみ子 (Fumiko Watanabe), 藤代 一成 (Issei Fujishiro), 平賀 瑠美 (Rumi Hiraga)
- **Venue:** 情報処理学会論文誌 (IPSJ Journal), Vol. 45, No. 3, pp. 711–…, March 2004
- **URL:** https://ipsj.ixsq.nii.ac.jp/record/10936/files/IPSJ-JNL4503006.pdf
- **Technique:** Conceptual modelling of a score (spatial substrate: staves, clefs, time signatures vs. attributed symbols) and level-of-detail control, so an entire multi-part piece fits in a single window at varying detail; users can insert comments and links onto the score itself.
- **Transfer:** Foundational for the Studio's editor: an OMR result should be navigable as overview (whole piece, error-density as LOD) → detail (single measure at full notation), with corrections/annotations anchored to score objects, not page coordinates.
- **Note:** The strongest pre-smartphone Japanese statement that a digital score is *not* a scanned page — it is a manipulable model. Cite this when arguing against a measure-grid / page-image editor.

### J2. Songle: ユーザが誤り訂正により貢献可能な能動的音楽鑑賞サービス
*Songle: An Active Music Listening Service to which Users Can Contribute by Correcting Errors*
- **Authors:** 後藤 真孝 (Masataka Goto), 吉井 和佳 (Kazuyoshi Yoshii), 藤原 弘将, Matthias Mauch, 中野 倫靖 (Tomoyasu Nakano) — AIST
- **Venue:** 情報処理学会 インタラクション 2012 (Interaction 2012), pp. 1–8 — **Best Paper Award**. Journal version: IPSJ Journal Vol. 54, No. 4, pp. 1363–1372, 2013.
- **URL:** Service / project: https://staff.aist.go.jp/m.goto/ (publications list); JST report confirming award and citation: http://www.jst.go.jp/kisoken/crest/report/heisei23/pdf/pdf20/20-014.pdf
- **Technique:** Automatic music-understanding (chorus sections, beat structure, melody F0, chords) is visualised as a "music map" over web audio; because automatic estimation errors are inevitable, Songle ships an efficient in-service error-correction interface and improves the shared data from users' voluntary corrections — deployed as a real public web service, not a lab prototype.
- **Transfer:** **The domestic precedent to cite first for "AI proposes, users correct, the corpus improves."** The Studio should borrow: (1) correction *in the listening/reading flow*, not a separate QA mode; (2) corrections as a shared, accumulating asset; (3) designing the visualisation so errors are *findable* at a glance.
- **Note:** If the Studio claims novelty for human-in-the-loop OMR correction in Japan, it must differentiate from Songle explicitly — reviewers from this community will know it.

### J3. リズム学習を考慮したピアノ演奏学習支援システムの構築
*Construction of a Piano Learning Support System Considering Rhythm Learning*
- **Authors:** 竹川 佳成 (Yoshinari Takegawa), 寺田 努 (Tsutomu Terada), 塚本 昌彦 (Masahiko Tsukamoto) — Kobe University
- **Venue:** 情報処理学会 インタラクション 2012 (Interaction 2012), paper 12INT010
- **URL:** http://www.interaction-ipsj.org/archives/paper2012/data/Interaction2012/oral/data/pdf/12INT010.pdf
- **Technique:** Projector above the piano annotates the keyboard and its surroundings; adds explicit duration visualisation (horizontal bars for note length, key-on/key-off checking) on a *staff-based* (not piano-roll) display, specifically because piano-roll would teach the wrong representation. Evaluated against piano-roll presentation.
- **Transfer:** For correction, visualise *duration / rhythm errors* as lengths and overlaps on the staff itself, and be deliberate about which representation a view teaches — the Studio's editor should never silently train users into a piano-roll mental model if the deliverable is notation.
- **Note:** Companion to W8 (same lineage, WISS 2014). Together they form the Takegawa piano-support line: projection onto the physical instrument + cognition-based decomposition.

### J4. 意味指向インタラクティブ作曲演奏インタフェースの提案 — 意味を奏でる楽器「輪音」
*A Proposal of an Intention-Oriented Interactive Composition Interface — Rin-ne, the Sound Wheel*
- **Author:** 金子 昌賢 (Shoken Kaneko)
- **Venue:** 情報処理学会 インタラクション 2013 (Interaction 2013), paper 3EXB-15
- **URL:** https://www.interaction-ipsj.org/archives/paper2013/data/Interaction2013/interactive/data/pdf/3EXB-15.pdf
- **Technique:** Instead of manipulating concrete notes ("musical representation"), the player manipulates musical *intention* — mode, chord function, abstracted intervals on a wheel summarising music theory — and the system generates the concrete note sequence in real time.
- **Transfer:** Arrangement at the intention level: let arrangers operate on chord functions / voice-leading intentions ("make this phrase a sequence", "reharmonise as ii–V–I") and generate the concrete notes, rather than dragging individual OMR-corrected notes. Two editing levels — surface (notes) and intention (harmony/form) — in one editor.
- **Note:** A useful counterpoint to note-level editors in domestic literature; Interaction (peer-reviewed symposium) rewards this kind of conceptual reframing when backed by a playable instrument.

### J5. 演奏者の触発インタフェースとしての楽譜 — その拡張と可能性
*The Score as an Inspiration Interface for Performers: Its Extension and Possibilities*
- **Authors:** 宮下 芳明 (Homei Miyashita), 西本 一志 (Kazushi Nishimoto) — JAIST
- **Venue:** ヒューマンインタフェース学会論文誌 (Transactions of the Human Interface Society), Vol. 7, No. 2, pp. 215–220 (pp. 37–42 in the prospective special issue pagination per author's list), 2005
- **URL:** NDL record: https://ndlsearch.ndl.go.jp/en/books/R000000004-I7375772 ; handle cited therein: https://dspace.jaist.ac.jp/dspace/handle/10119/18086
- **Technique:** Argues the score should be treated as an *output* interface that inspires performers, not only an input/instruction sheet; prototypes a moving graphic score and a score presented via temperature sensation, and validates both in actual stage performance.
- **Transfer:** Broadens the Studio's output ambition: a corrected score need not be a static replica of the scan — it can be a living performance view (moving cursor, alternative modalities) generated from the same MusicXML. Also a citable domestic source for "score = interface" framing in the paper's introduction.
- **Note:** Prospective (プロスペクティブ) paper — a vision/position genre the Human Interface Society explicitly cultivated. Shows Japanese HCI has a venue for well-argued *concept* papers about notation, not only systems.

### J6. Voice Drummer: A Music Notation Interface of Drum Sounds Using Voice Percussion Input
- **Authors:** Tomoyasu Nakano, Masataka Goto, Jun Ogata, Yuzuru Hiraga
- **Venue:** ACM UIST 2005, Demo, pp. 49–50 (Japanese journal version: 口ドラム認識手法とそのドラム譜入力システムへの応用, IPSJ Journal Vol. 48, No. 1, pp. 386–397, 2007 — SIGMUS lineage)
- **URL:** https://staff.aist.go.jp/m.goto/PAPER/UIST2005nakano.pdf ; project: http://staff.aist.go.jp/t.nakano/VoiceDrummer/
- **Technique:** Sing a drum pattern ("don", "tan" — onomatopoeia); the system recognises voice percussion (onset timing + intended drum type, matched against a pattern database, ~91% at best tuning in the reported experiment), and writes it as a drum score. Modes: practice/adaptation, notation, and arrangement (editing patterns in an existing piece).
- **Transfer:** A second non-keyboard correction modality: *sing / vocalise the correct rhythm* over a mis-recognised measure and let the system align it to notation — especially natural for rhythm errors, which are painful to fix by dragging note values.
- **Note:** Included although UIST is international, because the team, the onomatopoeia formulation, and the IPSJ/SIGMUS journal version make it core Japanese music-HCI heritage — and it explicitly names "composition, arrangement, and score editing" as its applications.

---

## 3. NIME — Selective (notation / score interfaces transferable to editing scanned scores)

NIME is performance-first; the items below were chosen only where the mechanism transfers to *editing/correction*, not for instrument novelty alone.

### N1. Mary Had a Little scoreTable* or the reacTable* Goes Melodic
- **Authors:** Sergi Jordà, Marcos Alonso — Music Technology Group, Universitat Pompeu Fabra
- **Venue:** NIME 2006, Paris, pp. 208–211. DOI: 10.5281/zenodo.1176855
- **URL:** https://nime.org/proc/nime2006_jorda/ ; PDF: https://zenodo.org/records/1176855/files/nime2006_208.pdf?download=1
- **Technique:** scoreTable* turns the reacTable* tangible tabletop into a tangible *score editor*: physical objects on the table represent melodic material, so building the table *is* writing/playing the score; the paper contrasts synchronous (performance) vs. asynchronous (editing/composition) paradigms for the same surface.
- **Transfer:** Tangible / spatial arrangement of measures: laying out corrected measures as movable physical/digital cards on a table to try forms and arrangements (reorder, repeat, cut) before committing in MusicXML — editing form by handling chunks, not by cut-and-paste in a linear staff.

### N2. INScore: An Environment for the Design of Live Music Scores
- **Authors:** Dominique Fober, Yann Orlarey, Stéphane Letz — GRAME, Lyon
- **Venue:** NIME 2011 (file: inscore-nime2011.pdf). Lineage also: "Augmented Interactive Scores for Music Creation", KEAMSAC 2014; "Programming Interactive Music Scores with INScore", SMC 2013.
- **URL:** https://archive2010.grame.fr/ressources/publications/inscore-nime2011.pdf
- **Technique:** An OSC-message-driven environment for *augmented* scores: a score can mix symbolic notation (GUIDO / **MusicXML** rendering), images, text, video and signals as heterogeneous graphic objects; any component can watch events (mouse, time enter/leave) and trigger messages, so the score can modify itself and act as its own user interface. Later versions add score-level expressions (scores as operands that compute new scores) and a WebAssembly web version.
- **Transfer:** The closest existing architecture to what the Studio's front end could be: keep the scanned page image, the MusicXML rendering, playback signals and correction controls as *co-present, synchronised objects in one score scene*, where clicking a scan region and clicking a note are the same kind of event. Also a warning/citation: "augmented score" is an established term — use it precisely.
- **Note:** If the Studio builds a web demo, INScoreWeb (2020) is the prior art to position against for browser-based MusicXML rendering + interaction.

### N3. Score Following: State of the Art and New Developments
- **Authors:** Nicola Orio, Serge Lemouton, Diemo Schwarz — Univ. of Padova / IRCAM
- **Venue:** NIME 2003, Montreal
- **URL:** https://hal.science/hal-02285568v1 ; PDF: http://articles.ircam.fr/textes/Orio03a/index.pdf
- **Technique:** Survey + IRCAM's HMM-based audio/MIDI score follower modelling the expected spectrum of the next score events. Names the two enduring failure sources plainly: performers deviate from the score, and pitch detection is error-prone — followers were not yet reliable unsupervised in concert.
- **Transfer:** The alignment machinery (score-event HMMs, expected-vs-observed matching) is reusable *offline* for verification: play/synthesise the corrected MusicXML, align it back to the scan's measures (or to a reference recording), and flag measures that still diverge — score following turned into a *proofreading* tool.
- **Note:** Pair with Antescofo (below) as the score-following lineage; do not claim alignment-based QA is new without citing this line.

### N4. Integrated Interactive Music Performance Environment (NoteAbilityPro + Max/MSP)
- **Author:** Keith Hamel — University of British Columbia
- **Venue:** NIME 2006. DOI: 10.5281/zenodo.1176917
- **URL:** https://nime.org/proc/nime2006_hamel/
- **Technique:** Extends NoteAbilityPro, a full notation *editor*, so performance attributes and control messages can be embedded in the score and sent to Max/MSP/Pd at performance time; score following (suivi.score) synchronises live performance with the score's embedded events. The same lineage produced IMuSE (Integrated Multimodal Score Following Environment), combining gesture, frequency and amplitude tracking with the augmented NoteAbilityPro.
- **Transfer:** Embed correction provenance *in* the score: OMR confidence, original scan region, and correction history as first-class score annotations carried in/around MusicXML, visible in the editor and usable at playback — rather than a sidecar log that is lost on export.
- **Note:** Demonstrates NIME's expectation that a notation tool is judged in live use, with a performer, not only in offline accuracy metrics.

### N5. Antescofo: Anticipatory Synchronization and Control of Interactive Parameters in Computer Music **[adjacent venue — ICMC, not NIME]**
- **Author:** Arshia Cont — IRCAM
- **Venue:** ICMC 2008 (included here honestly as the canonical score-following system that NIME work builds on; *not* a NIME paper)
- **URL:** https://inria.hal.science/hal-00694803
- **Technique:** Couples a listening agent with a tempo agent to follow a live performance *anticipatorily* (inferring tempo, not only reacting), and executes an "augmented score" — a score in a dedicated language where instrumental events sit next to electronic actions with explicit temporal constraints.
- **Transfer:** For the Studio's play-along verification mode: anticipatory following lets a corrector play through a corrected score at their own tempo while the system tracks position and highlights where their performance and the notation disagree — disagreement points become candidate remaining errors.
- **Note:** Flagged as non-NIME to keep the bibliography honest. If only NIME items are wanted in a final reference list, keep N1–N4 and cite Antescofo separately under score following.

### N6. The Decibel ScorePlayer: A Digital Tool for Reading Graphic Notation **[TENOR, not NIME — included as distributed-score prior art]**
- **Authors:** Cat Hope, Lindsay Vickery — Edith Cowan University / Decibel new music ensemble
- **Venue:** TENOR 2015 (1st International Conference on Technologies for Music Notation and Representation), Paris
- **URL:** https://www.researchgate.net/publication/290428203_The_Decibel_Score_Player_-_A_Digital_Tool_for_reading_graphic_Notation (publisher PDF via TENOR 2015 proceedings)
- **Technique:** iPad app that network-synchronises scrolling proportional colour graphic scores across an ensemble's tablets, with a canvas layer for real-time drawing on the score; built practice-led through the ensemble's own concerts for music where harmony/pulse are not the primary notated elements.
- **Transfer:** Distributed correction/review: synchronise the same corrected score across an ensemble's tablets, let each player annotate their own part (drawing layer), and merge annotations back to the editor — directly relevant to a wind-ensemble / orchestral user base reviewing arranged parts.
- **Note:** Venue is TENOR, the notation-specific conference — for a notation-heavy submission, TENOR itself is worth the author team's attention alongside WISS/NIME. Marked non-NIME for honesty.

---

## Cross-cutting patterns (for the design doc)

1. **Correction without punishment.** Speech Pen (W9), Songle (J2) and the tolerance-graded piano system (W8) all converge: recognition *will* err, so design acceptance to be one gesture, ignoring to be free, and strictness to be adjustable per pass. This is the Studio's strongest domestic-HCI positioning.
2. **The score is a model, not a picture.** BRASS (J1), INScore (N2) and Hamel (N4) all model score objects with behaviour/annotations attached. A scan-image-plus-overlay editor is the weak baseline these papers already superseded.
3. **Alternative representations as features, not gimmicks.** Torus notation (W1), intention-level editing (J4), deformable keyboard (W7): each changes *what is manipulable*. For the Studio, candidate equivalents are loop/wrap views, intention-level arrangement, and focus+context measure stretching.
4. **Play it to fix it.** Piano-as-query (W5), Voice Drummer (J6), score-following-as-QA (N3/N5): performance input is a legitimate, sometimes superior, correction modality — and it demos extremely well live.
5. **Show the evidence and the distribution.** MusicCommentVisualizer (W3) and PrefTolerance (W10): visualise alternatives + justifications, and let the user steer with preference/tolerance controls, rather than presenting a single auto-result as truth.

## Verification & gaps

- Verified in this session via primary PDFs / proceedings pages: W1, W3, W4, W5, W6, W7, W8, J1, J3, J4, N1, N2, N3, N4.
- Verified via authoritative author/institution pages (AIST, JST, NDL, university): W2, W10, J2, J5, J6, N5.
- Partially verified (title/authors/venue confirmed, direct publisher PDF URL not re-opened): W9 (Speech Pen).
- No items were included from SIGMUS (音楽情報科学研究会) as a *separate* entry: the strongest SIGMUS-lineage works found (Goto/Nakano line) are already represented via their Interaction / IPSJ Journal / UIST versions above (J2, J6). A dedicated SIGMUS proceedings trawl (ipsj.ixsq.nii.ac.jp, MUS reports) is the obvious next pass if a SIGMUS-specific citation is required.
- HCI研究会 (IPSJ SIG-HCI) specific score papers were not found in this pass — the Japanese score-interaction centre of gravity in the results is WISS / Interaction / SIGMUS / Human Interface Society, not SIG-HCI. Stated honestly rather than padded.
