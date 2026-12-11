# Round 2 — Track 2: Engraving / Music-Editing Expert Knowledge

**Project:** MusicXML OMR Studio — an OMR verification/correction system (engines draft
MusicXML; deterministic QA + human reviewers localise and fix errors before sign-off).
**Purpose of this track:** Supply the professional tradition the project lacked in Round 1 —
what errors actually occur in professionally produced scores, how professional
proofreaders / copyists / engravers / editors work, and which errors are *invisible to
rule-based checks*. Deliverables: (§4) an expert-derived error taxonomy for OMR review,
(§5) design requirements "a professional would recognise", (§6) source list with
verification status.

**Verification convention:** VERIFIED = bibliographic fact or quoted content confirmed
from a publisher, library catalogue, journal, or the source's own site in this round.
UNVERIFIED = plausible / commonly cited but not confirmed from a primary or catalogue
source here; do not cite it downstream without checking. Page numbers quoted from
secondary quotation are marked as such.

**Headline correction to the brief (important):** The brief attributes
*Music Notation in the Twentieth Century* (1978) to Gardner Read. That is wrong on both
author and date. The book is by **Kurt Stone**, *Music Notation in the Twentieth Century:
A Practical Guidebook* (W. W. Norton, **1980**, ISBN 0393950530, 357 pp.) — confirmed via
Google Books, Harvard/OpenLibrary MARC record, Pima CC catalogue and Yale's Kurt Stone
Papers note. Gardner Read's notation book is *Music Notation: A Manual of Modern Practice*
(Allyn & Bacon 1964; 2nd ed. Taplinger, 1979). Read *did* publish a book in 1978 —
*Modern Rhythmic Notation* (Indiana University Press, 1978, ISBN 0253338670) — which is
the likely source of the conflation. Any Round-1 or design text citing "Read 1978,
*Music Notation in the Twentieth Century*" must be corrected to Stone 1980 / Read 1964/1979.

---

## 1. Canonical texts — what they standardise, and what they say about error

### 1.1 Elaine Gould, *Behind Bars: The Definitive Guide to Music Notation* (Faber Music, 2011)

- Bibliography VERIFIED: London: Faber Music Ltd, 2011, xviii + 676 pp. of content
  (704 pp. total in some listings), ISBN 978-0571514564. Review: *College Music Symposium*
  51 (symposium.music.org). Author's own site: behindbarsnotation.co.uk.
- Author authority VERIFIED: Gould was Senior New Music Editor at Faber Music from 1987
  (c. 25 years at publication), previously a freelance copyist specialising in contemporary
  music for leading British publishers; she edited Adès, Anderson, Benjamin, Harvey,
  Knussen, Matthews. Foreword by Simon Rattle. The book is therefore not an academic
  theory text — it is a *house editor's distilled production practice*.
- Scope VERIFIED (Symposium review + publisher brochure): three parts —
  (I) **General Conventions** (stave, clefs, noteheads, stems, beams, ledger lines, octave
  signs, rests, barlines, spacing, accidentals, …), (II) **Idiomatic Notation**
  (woodwind/brass, percussion, keyboard, harp, guitar, strings, vocal — including
  transposing instruments, harmonics, word division for vocal music),
  (III) **Layout and Presentation** (score/part layout, page size, stave size, rehearsal
  conditions, title pages). ~1,500 music examples, many showing **correct / alternative /
  incorrect** layouts side by side — the brochure explicitly says the comparative examples
  "aim to train the editorial eye."
- What it standardises: present-day mainstream practice as *recommendations with
  rationale*, not absolutes. The Symposium review stresses Gould "often gives multiple
  ways of notating to accommodate multiple scenarios" and is "not dogmatic". This matters
  for OMR QA design: a Gould-derived rule set is a **house-style profile with graded
  severity**, not a binary validator. The same notational object can be correct,
  acceptable-alternative, or incorrect *depending on context* (idiom, density, period).
- Proofreading / error-proneness content: *Behind Bars* is a *prevention* manual, not a
  proofreading manual — it contains no dedicated multi-pass proofreading protocol that
  could be confirmed in this round (UNVERIFIED if claimed otherwise). Its contribution to
  error work is definitional: it fixes what counts as an error in the first place.
  Two quotable, independently confirmed rules illustrate the granularity:
  - "An accidental holds good for the duration of a bar. It applies only to the pitch at
    which it is written: each additional octave requires a further accidental." (p. 78,
    as quoted in TromboneChat forum discussion of Gould — secondary quotation, VERIFIED
    as a quotation in that source, page number not independently checked against the book.)
  - "An accidental that is repeated later in a bar, even though it is not strictly
    necessary, is called a 'cautionary' (or 'reminder' or 'courtesy') accidental.
    Cautionary accidentals confirm the pitch of a note that might otherwise be
    questioned […] Atonal and highly chromatic idioms should include cautionary
    accidentals to assist accurate reading." (quoted on the MEI-L mailing list,
    lists.uni-paderborn.de, 2016-04-04 — secondary quotation.)
  - Brochure extract VERIFIED: "Except for percussion, each stave must begin with a clef.
    Never omit the clef…" — i.e. clef presence is a hard rule; clef *choice* is contextual.
- Notable gap (Symposium review): Gould deliberately says almost nothing about
  computer notation tools after the introduction. *Behind Bars* therefore cannot be cited
  as authority on software/OMR behaviour — only on the target notation the software
  must produce.

### 1.2 Ted Ross, *The Art of Music Engraving & Processing* (Hansen Books, 1970)

- Bibliography VERIFIED: Ted Ross, *Teach Yourself the Art of Music Engraving &
  Processing: A Complete Manual, Reference and Text Book on Preparing Music for
  Reproduction and Print*, Hansen Books / Hansen House, Miami, 1970, 278 pp.;
  3rd edition 1987 (LilyPond documentation literature list). Out of print; Internet
  Archive lending copy (archive.org/details/artofmusicengrav0000tedr); CD-ROM edition
  sold by npc Imaging (UNVERIFIED whether still sold).
- Character: where Gould is judgement, Ross is **measurement**. Multiple secondary
  accounts (LilyPond essay literature list; Ooloi project essay, ooloi.org) agree Ross
  specifies stem lengths, beam angles/slopes, optical spacing, ledger-line dimensions in
  tabular, implementable form — LilyPond's spacing algorithms reference Ross directly.
  Ross devotes ~50 pages to beaming alone (Ooloi essay; also notes Ross contradicts
  himself within that span — a warning against treating any single authority as a
  consistent rule base).
- Relevance to OMR: Ross is the closest canonical analogue to *deterministic QA* — the
  layer of engraving that *is* reducible to numbers (geometry, spacing ratios, beam
  slope). His production workflow (punches, plates, photographic reproduction) is dead;
  the geometry is not, because the five-line staff has not changed. Design lesson:
  separate the QA rule base into a **Ross layer** (measurable geometry — automate fully)
  and a **Gould layer** (contextual judgement — flag, don't auto-fail).
- Proofreading content: no specific Ross proofreading protocol could be confirmed from
  accessible sources in this round — UNVERIFIED. Do not attribute one to him.

### 1.3 Gardner Read — corrected bibliography, and Stone

- Gardner Read (1913–2005), professor of composition at Boston University 1948–78
  (Sibley Music Library, Gardner Read Collection finding aid, esm.rochester.edu).
  Notation works VERIFIED from library/bibliography sources:
  - *Music Notation: A Manual of Modern Practice* (1964; 2nd ed. Taplinger, 1979) —
    the general manual, the true "Read" counterpart to Gould/Stone.
  - *Modern Rhythmic Notation* (Indiana University Press, 1978) — catalogues standard
    and experimental rhythmic notation: syncopation, irrational groupings, new time
    signatures, polymeter. Directly relevant to OMR: rhythm notation is where
    "unusual but correct" and "wrong" are hardest to separate.
  - *Source Book of Proposed Music Notation Reforms* (Greenwood Press, 1987 — date
    UNVERIFIED in this round) and *20th-Century Microtonal Notation* (Greenwood, 1990).
- Kurt Stone, *Music Notation in the Twentieth Century* (Norton, 1980) VERIFIED
  contents (Harvard MARC 505 field): Part 1 "Basic procedures" — general conventions,
  **Pitch** (accidentals, clefs, clusters, harmonics, microtones, **transpositions**),
  **Duration and rhythm** (beaming, dotted notes, …); Part 2 instrument-specific notation
  incl. winds, piano (hand-crossing, pedals, tied notes between hands). Stone was a
  working publisher's editor (Schirmer, Associated Music Publishers, Broude, Boonin) and
  head of the Index of New Musical Notation (Yale). His stance, per Norton copy:
  describe *and recommend* standard procedures, integrating new devices with traditional
  practice — again a judgement tradition, not a formal grammar.
- House style, synthesised across Gould / Ross / Read / Stone / MPA (below): there is
  **no single standard**. Authorities disagree on live points — e.g. accidental scope
  across octaves and when a courtesy accidental is required (see §3.4). A professional
  workflow therefore *declares* a house style (publisher, edition, period) and judges
  against it. OMR QA that hard-codes one convention as universal truth will manufacture
  false positives exactly where professionals disagree.

### 1.4 The institutional short standards

- **MPA (Music Publishers' Association of the United States), *Standard Music Notation
  Practice*** (© 1966, rev. 1993; free PDF at mpa.org) VERIFIED: prepared by the MPA
  Production Committee; basic document by Maxwell Weaner, with Walter Boelke ("one of
  the leading music engravers"); revised edition by Arnold Broido and Daniel Dorff.
  Its own framing is the key quote for our purposes: notation practice had "traditionally
  been transmitted by word of mouth and trial and error", most rules "are not necessarily
  rigid, and clarity to the performer's eye is always a consideration." Covers placement
  of general matter, stem rules (middle-line-and-above stem down etc.), beams,
  notehead/accidental placement, dynamics, time spacing, barlines.
- **MPA Paul Revere Awards criteria** (mpa.org, 2020–21 guidelines) VERIFIED — the
  profession's own quality checklist for notesetting: not overcrowded/overspaced; notes
  spaced in proportion to duration; conventional rules followed but innovation allowed
  where it improves readability; elements within the performer's peripheral vision;
  cues used to facilitate performance; layout accommodates page turns; edition size
  minimises page turns. Note category **2I "Collated Music"** (band/orchestra score
  *and parts together*) — collation is an award-level quality dimension in its own right.
- **Clinton Roemer, *The Art of Music Copying: The Preparation of Music for
  Performance*** (Roerick Music, Sherman Oaks, 1973) VERIFIED bibliographically
  (Curtis Institute library catalogue, MT35.R715 A7 1973; cited in MOLA bibliography).
  The copyist's (not engraver's) manual — the tradition of the person who *extracts parts
  from a score by hand*, i.e. the historical human process whose error profile (§3)
  most resembles an OMR engine's: read a dense source, re-emit it in a new layout,
  under time pressure.

---

## 2. Urtext editorial practice and professional proofreading workflows

### 2.1 The Urtext method: collect → evaluate → edit → document

- Henle's process, as presented by editor Norbert Gertsch (MTNA 2011 session report,
  colorinmypiano.com — secondary report of a primary talk): **(1) COLLECT** everything —
  sketches, autograph working manuscripts, autograph fair copies, print proofs, first
  edition, composer's own copy of the first edition, corrected first edition, revised
  editions; **(2) EVALUATE** the sources' relationships and authority; **(3) EDIT**.
  Henle aims to be simultaneously *Urtext* and *practical* (versions with and without
  fingering; editorial footnotes informing the performer).
- Henle's own "Mysteries of Urtext" explainer (Hal Leonard PDF of Henle material)
  VERIFIED content: an Urtext is **not** a facsimile of the autograph. Composers revised
  in rehearsal parts and in printing proofs without updating the autograph; therefore
  "solely looking at the autograph manuscript for the 'truth' is […] a sometimes
  shortsighted approach." Editorial work is source *criticism*: establishing which
  witness carries the composer's final intention for each passage.
  **OMR translation:** the scan is a *witness*, not the truth. A reviewer correcting
  "what the scan seems to say" vs "what the music must be" is doing exactly the Urtext
  editor's job, and the system must let them record *which* they did and why.
- Bärenreiter (publisher's own "Bärenreiter and the evolution of Urtext", via
  Sheet Music Plus blog, 2022) VERIFIED: "The work of an Urtext editor is much like that
  of a detective. 'Source tracing' is the magic phrase" — locate sources in libraries,
  archives, private collections; define interrelationships; decide relevance. Bärenreiter
  Urtext performing editions derive from the scholarly complete editions (Neue
  Bach-Ausgabe, Neue Mozart-Ausgabe, Neue Schubert-Ausgabe, Hallische Händel-Ausgabe).
- **Critical report (Kritischer Bericht / Critical Commentary)** VERIFIED as standard
  apparatus: the NMA (Bärenreiter) provides for every volume a Critical Commentary "in
  which the source situation, variant readings or Mozart's corrections are presented and
  all other special problems discussed" (NMA Editorial Principles, dme.mozarteum.at).
  NMA editorial principles also codify *how interventions are made visible in the score
  itself*: editorial additions in small print / italics / broken-line slurs / square
  brackets for grace notes, etc. — i.e. **the printed text visually distinguishes
  source content from editorial content**. Bärenreiter complete-edition pages (Tartini,
  Schubert, Schütz) confirm the pattern: source descriptions, variant readings,
  emendations listed, critical report per volume.
- James Grier, *The Critical Editing of Music: History, Method, and Practice*
  (Cambridge University Press, 1996, xiv + 267 pp.) VERIFIED (library catalogue with
  contents): chapters on the nature of the musical source, stemmatic filiation,
  **"Errors, variants and editorial judgement: the establishment of the text"**,
  shared error as evidence of filiation, conjectural emendation, contamination.
  Grier's thesis (p. xiii, quoted in catalogue): "editing is an act of criticism" — even
  Henle (Günter Henle) and Georg Feder conceded the editor's critical involvement.
  Grier's Grove article "Editing" (doi:10.1093/gmo/9781561592630.article.08550):
  style is a critical guide for deciding between variant readings (after Friedländer
  1922); the ideal edition "need not have all the answers but should control all the
  questions" (Sheveloff, quoted by Grier).
  **OMR translation:** when two readings are both graphically plausible, the decider is
  *style knowledge* (voice-leading, idiom, parallel passages) — precisely the layer
  deterministic QA lacks, and precisely what a decision log must capture.

### 2.2 Henle's proofreading workflow — the best-documented multi-pass system found

Source: G. Henle Verlag official blog, "No error in the system. In praise of our
proofreaders", 2018-03-12, henle.de/blog — VERIFIED, fetched in full this round.
This is the single most directly transferable workflow description found:

1. Editor finalises the editorial decisions in an **"engraver's model"** (the marked-up
   source the typesetter works from). The newly set text can then be "teeming with wrong
   notes and accidentals due to copying errors" — i.e. *transcription itself is a named
   error-generating step*, independent of editorial quality. (OMR engine = the typesetter
   in this analogy.)
2. **Every Urtext score undergoes at least six proofreadings by various proofreaders**;
   more for complex texts (their example: Alban Berg string quartet).
3. **Parts are extracted only from the already-proofread score, then proofread at least
   three more times** — because extraction is a second error-generating step: "wrong
   transpositions, lost or misplaced indications, erroneous cues, poor page turns, and
   much more."
4. Proofreaders are **external** to the production of the text: "a select team of
   external proofreaders: trained musicians, music teachers and musicologists" with "a
   keen eye for […] the rules of music engraving." Their work is explicitly **not**
   mechanical comparison — Henle calls it **"intelligent reading"**: they flag
   differences in parallel passages, doubtful passages, and suggest line/page-break and
   optical improvements. The **editor reviews and adjudicates** every proofreader note.
5. **Play-through pass:** "if possible, we also prefer to have musicians carefully play
   through our editions to test their practical usability (easy to read, practical page
   turns)" and catch errors/problem passages. Fingering specialists (for piano editions)
   act as a further detection layer — they "can thus detect one or the other overlooked
   accidental."
6. **Post-publication loop:** errors reported by users are recorded immediately in an
   editorial copy; every reprint is checked against accumulated reports — the edition
   is a living errata-managed document.

Design invariants to steal: (a) independence of proofreader from producer;
(b) multiplicity — different readers, different passes, different *kinds* of pass;
(c) extraction gets its own proofreading budget; (d) a performing pass catches a class
silent reading misses; (e) adjudication by a named editor; (f) errata persist across
versions.

### 2.3 MOLA — orchestra librarians: proofreading as a contractual duty, errata as an institution

- **MOLA, *Guidelines for Music Preparation*** (Major Orchestra Librarians' Association;
  1993 ed., rev. 2001/2004; current PDF via mola-inc / American Composers Forum)
  VERIFIED content. Its **Proofreading** clause is blunt and quotable:
  > "It is mandatory that prior to reproduction the parts be proofread by a qualified
  > proofreader and NOT only by the composer or the copyist who prepared the parts.
  > Please do not expect orchestra librarians to provide additional proofreading
  > services."
  This is the profession formally encoding the *self-proofreading prohibition* (§4).
- The same guidelines specify the part-extraction quality surface in detail: parts for
  transposing instruments must be written in the transposed key; clefs and key signatures
  at the beginning of each line; **cautionary warning at the end of the previous line when
  clef/key/time signature changes at a line start**; measure numbers at each line start;
  avoid 8va/8vb where possible; full score must carry measure numbers per movement,
  rehearsal letters at landmarks *in conjunction with* measure numbers; instrumentation
  page listing doublings and transposing keys; percussion listed high-to-low; standard
  staff order (woodwind, brass, timpani/percussion/harp/keyboard, vocal, strings).
- **MOLA errata system** VERIFIED: MOLA maintains an errata catalogue (c. **900 titles**
  per "Errata and the Orchestra Librarian", Eastman/IML Polyphonic archive article —
  figure as of that article, date-stamp it as historical). Errata lists are shared
  artefacts with a fixed format (see §2.4). The 2020 MOLA session "Proofreading and
  Errata: Mitigating Mistakes" (reported in Harp Column) defines errata broadly:
  **not only wrong notes, but bad page turns, poor fonts, inappropriate clefs —
  anything that can hinder or stop a rehearsal** — and names the **"Frankenstein set"**:
  score and parts from mismatched printings under the same catalogue number, some
  corrected, some not. Version-consistency is thus a first-class error category.
- "Errata and the Orchestra Librarian" (Eastman) VERIFIED claims: "Every piece of
  printed music contains errors, from misprinted dynamics to incorrect pitches"; many
  errors originated "when the copyist created parts from the composer's manuscript";
  reprint houses (Kalmus etc.) faithfully reprint original publishers' engraving errors;
  resolution method = consult other sources (manuscript/facsimile, piano editions, other
  publications) — and "there is not always an answer." Errata sources ecosystem: MOLA
  catalogue, Orchestra Librarians Information group, Norman Del Mar, *Orchestral
  Variations* (Eulenburg, 1981), Journal of the Conductors Guild lists.

### 2.4 The MOLA errata list as a concrete artefact — format anatomy

Two real lists examined (VERIFIED):

**A. Previn, *Music for Wind Orchestra* — MOLA errata list, G. Schirmer (digital.schirmer.com).**
Header: composer, publisher, title, "post-premiere errata". Columns:
**Status Code | Instrument | Mvt. | Reh.#/Letter | Meas. # | Beat | Correction**.
Corrections are terse imperatives in a controlled vocabulary: "F♭ s/r F♮", "A♯ s/r C♯
(col Flutes 1/2)", "Add slur", "Add slur for entire measure".
**Status codes (printed on the form):**
- `*` = critical; would stop rehearsal
- `X` = necessary; should be done prior to performing the piece
- `?` = questionable correction; conductor's decision
- blank = "in the best of all worlds, this correction would be in place"
- `s/r` = "should read"
Footer: "Prepared by: [initials] Date: 22 October 2014" + "MOLA welcomes any additions,
corrections, or comments to this errata list."

**B. Sibelius, Violin Concerto Op. 47 — MOLA errata list (Florida West Coast Symphony;
Kalmus reprint L359).** Subtitle: **"Corrections for Differences between Score and
Parts found by players"** — i.e. this list's *genre* is collation discrepancies.
Entries: "Add tie from beat 1 to beat 2", "s/r quarter note", "s/r dotted half-note",
"Rhythm s/r half tied to 8th, 16th rest…", "Add quarter rest, half rest", "B♮ s/r B♭",
"Add cresc. mf", "Remove blob", "Add rehearsal 5", "pizz or arco?" (an *open question*
recorded as an erratum-class item), "Delete dot/speck". Prepared by named librarians,
dated 02/12/2008, same status-code legend.

**C. Poulenc, *Gloria*** (Hickman, *Choral Journal*, Nov 1999, ACDA) VERIFIED narrative:
decades of performance problems; librarians (Jeffry Moyer, NC Symphony) built an errata
list (1986) circulated via MOLA; John Rutter contributed a further list from recording
preparation; unresolved problems included "wrong notes, missing dynamic and articulation
markings, incorrect accidentals"; the Salabert materials were so bad one major-orchestra
librarian secretly maintained his own corrected set while renting the official one.
Lesson: **errata knowledge accumulates communally and outlives editions** — and a
correction nobody can find again is a correction that will be re-made forever.

### 2.5 A worked practitioner taxonomy: Wulfhorst, *The Orchestral Violinist's Companion*

Martin Wulfhorst, *The Orchestral Violinist's Companion* (2012), ch. 9.24
"'Is My Part Accurate?' — Misprints, Mistakes, Inconsistencies, 'Improvements'"
(free PDF, orchestermusiker.org) VERIFIED content — the closest thing found to a
practitioner error taxonomy written for the *reader* of parts:

- First type: **score↔part discrepancy**. "Engravers and copyists make deliberate changes
  when they write out parts from a score — such as leaving out metronome markings. They
  may also inadvertently omit or distort information."
- Copyist error profile, verbatim in substance: "They **misplace pitches (most commonly
  by a third)**, omit or **misspell accidentals**, and **distort rhythms**. They omit,
  misplace, or distort **rehearsal numbers or letters, repeat signs, ottava signs, mute
  signs, articulation signs, dynamic signs, expression markings, [sul] pont. markings,
  divisi indications**, etc."
- Worked example in the chapter: a part excerpt where self-detectable errors include
  missing dynamics (mm. 8, 13), no indication where a concertmaster solo ends, and
  **too many beats in the last measure** — while "further omissions and mistakes can
  only be identified through a careful comparison with the full score."
  → Wulfhorst's implicit two-tier model: **Tier 1, internally detectable** (metre
  arithmetic, missing entry dynamics, unmarked structural boundaries) vs **Tier 2,
  detectable only by collation** (everything silently omitted/distorted). This maps
  directly onto OMR QA (internal rules) vs OMR review (source-image collation).
- Also: principals/players share the duty of identifying misprints in rehearsal —
  detection continues *in performance preparation*, not only pre-publication.

### 2.6 Other practitioner checklists found

- **ASMAC (American Society of Music Arrangers and Composers), "Common Notation Flaws"**
  (asmac.org) VERIFIED list: slurs extending to end of tied note; woodwind runs notation;
  tremolo = 3 slashes not 4; percussion rolls by slashes not trills; collisions;
  misaligned dynamics; too few/too many measures per stave (layout by phrases, default
  ~4); rehearsal numbers placement; clef conventions per instrument (bassoon bass/tenor,
  trombone bass, viola alto/treble, cello bass/tenor/treble-in-old-editions);
  transposition conventions (piccolo 8vb, glockenspiel 15vb, celesta 8vb, double bass
  8va — as stated on that page for score *and* parts).
- **Coulon, "Repository of music-notation mistakes / Essay on the true art of music
  engraving"** (Jean-Pierre Coulon, 2011, MusiXTeX documentation) VERIFIED existence and
  scope: a catalogue of incorrect-vs-correct notation examples aimed at typesetting
  software users *and developers* — spacing, page-turn placement ("place page-turns at
  places acceptable for the musician, otherwise he will require a page-turner"),
  non-proportional spacing (√2 ratio per doubling of duration as his personal rule).
- **University course summary of proofreading method** (university2u.com, MUS228
  Notation and Engraving — a course-notes site; treat as UNVERIFIED tertiary, but the
  method it states matches Henle/MOLA practice): separate passes by type — (1) pitches
  and rhythms against the source, (2) dynamics/articulations/slurs, (3) layout and page
  turns, (4) text (titles, instrument names, tempo marks, lyrics); common errors listed:
  wrong accidentals (esp. missing naturals), beaming that obscures the beat (6/8 beamed
  2+2+2 reads as 3/4), bars not adding up, symbol collisions, missing dynamics at entries
  after rests, hairpins without end dynamics, inconsistent articulation in parallel
  passages, transposition mistakes, octave errors across clefs, wrong clef changes,
  misaligned lyrics; part-extraction errors: missing cues, wrong multi-bar rests,
  rehearsal marks out of step, lost dynamics, impossible page turns.
- **Harp Column, "Things Are Not as They Appear"** (harpcolumn.com) VERIFIED practitioner
  account: editor Carl Swanson on composers' own manuscript errors — Debussy's Sonata
  for Flute, Viola and Harp autograph: forgotten key change mid-movement, forgotten 8va,
  a viola note written a step too high because Debussy "momentarily forgot that the viola
  line was in the C clef". Moral for OMR: **the source itself contains errors of exactly
  the types OMR produces** (clef-context slips, omitted transposition signs) — a reviewer
  cannot assume scan-faithfulness equals correctness, and an editor's hardest calls are
  pattern-completion judgements ("accents stop after two bars of a continuing melody —
  continue the pattern, or copy exactly?").

---

## 3. Cross-cutting findings

### 3.1 The three detection modes (how professionals actually catch errors)

| Mode | What it is | Catches | Misses | Sources |
|---|---|---|---|---|
| **Collation** | Symbol-by-symbol comparison against a source (engraver's model, autograph, full score) | Omissions, distortions, wrong pitches/accidentals, extraction losses | Errors *in* the source; plausible-but-wrong readings present in both; anything about playability | Henle workflow; Wulfhorst Tier 2; MOLA Sibelius list ("differences between score and parts") |
| **Intelligent reading** | Reading the text as music: parallel passages, pattern completion, style, doubtful-passage instinct | Inconsistencies between parallel passages, implausible readings, house-style violations, optical/layout faults | Errors that are internally consistent and stylistically plausible | Henle ("intelligent reading", parallel passages); Grier (style as arbiter of variants) |
| **Playing / rehearsing** | Performing the part; rehearsal use by principals and librarians | Unplayable/impossible turns, wrong-but-plausible notes that clash in ensemble, missing cues, range problems, "sounds wrong" pitches | Errors in passages that sound fine; anything in parts nobody plays through | Henle play-through + fingering pass; Wulfhorst (players/principals in rehearsal); MOLA errata "found by players" |

No single mode suffices; the professional system is the *composition* of all three,
by *different people*, in a *fixed order* (collate the score → extract → collate the
parts → read intelligently → play).

### 3.2 The "musically plausible but wrong" error

The most dangerous class, named in several guises across the sources:
- Grier: variant adjudication requires style criticism precisely because both readings
  can be *possible*; filiation theory uses **shared error** to trace source descent —
  errors are data, not just defects.
- Wulfhorst: copyists misplace pitches **most commonly by a third** — a third-shifted
  note frequently remains inside the chord/scale, i.e. plausible, consonant, and wrong.
  (This is also the classic staff-position misread: line↔space confusion shifts by a
  step; line-to-next-line by a third.)
- Swanson/Debussy: a note a step too high written under a momentary clef misreading —
  diatonically plausible, factually wrong.
- Henle: the fingering/play-through pass exists because some wrong accidentals survive
  *six* silent readings and surface only under the fingers/ear.
**For OMR this is the central risk category:** engines, like copyists, fail by local
visual similarity (notehead one position off, accidental from the wrong octave/register,
beam-group misread), producing outputs that pass metre checks and harmony heuristics.
Rule QA *cannot* clear this class; only collation against the source image, parallel-
passage comparison, or playback can. Any Round-1 claim that humans detect such errors
"by reading" should be re-specified: they detect them by *collating* or *playing*, and
detection-by-reading-alone for plausible-wrong notes should be assumed poor (see §4
analogy evidence on word-errors vs non-word errors).

### 3.3 Extraction is a separate error generator

Henle (≥3 extra proofreadings for parts), MOLA (mandatory independent proofreading of
parts), Wulfhorst (score↔part discrepancy as error type #1), and the Sibelius MOLA list
(an entire errata genre = score/part differences) converge: **deriving parts from a
verified score creates new errors** — transposition, cues, rests, rehearsal marks,
page turns. OMR analogue: any derived artefact (extracted parts, transposed exports,
re-layouts, MusicXML→notation rendering) needs its *own* QA pass; verification does
not inherit across transformations.

### 3.4 Where the authorities disagree (house-style relativity)

- Accidental scope across octaves: Gould's strict rule (accidental applies only to its
  own octave; each octave needs its own accidental, p. 78 as quoted) vs practitioner
  practice of expecting courtesy accidentals in other octaves; Stone's note-for-note
  system for some contemporary music (accidentals affect only the note they precede).
- Courtesy accidentals: required / customary / omitted varies by publisher, idiom
  (atonal & highly chromatic → more, per Gould), and situation (after tie over barline,
  first note of a bar after an altered previous bar, cross-relations between parts).
- Stem direction on the middle line: Roemer (1973) categorically down; Gould (p. 13 as
  quoted in reviews) context-determined.
Implication: QA rules must be **parameterised by declared house style / edition
profile**, with severity levels (error / warning / house-style note), or the system
will fight its reviewers on exactly the points professionals treat as judgement.

### 3.5 Severity is rehearsal economics, not error typology

MOLA's status codes grade by *consequence*: `*` stops a rehearsal; `X` must be fixed
before performance; blank = fix in the best of all worlds; `?` = a human authority
(conductor) must decide. Henle similarly prioritises by usability (page turns,
readability) alongside correctness. A wrong note in a tutti unison is `*`; the same
wrong note doubled elsewhere may be blank. **Severity = f(error, musical context,
redundancy, detectability in rehearsal)** — a professional would not recognise a
severity model that grades the error type alone.

---

## 4. Analogous proofreading science (ANALOGY — text proofreading, not music)

*Included per brief because music-specific experimental proofreading research is thin;
everything in this section is a labelled transfer from verbal proofreading research.*

- **Daneman & Stainton (1993)**, "The generation effect in reading and proofreading",
  *Reading and Writing* 5(3), 297–313 (VERIFIED via APA PsycNet record + Burgoyne et al.
  review): participants detected **~20% fewer errors in their own essays** than in a
  familiar essay by someone else; familiarity with *another's* text *helped*; the
  self-disadvantage is attributed to **extreme familiarity** of self-generated text, and
  it **decayed after a 2-week delay** (own essays then proofread about as accurately as
  familiar others').
- **Burgoyne, Saba-Sadiya et al. (2022)**, "Revisiting the self-generation effect in
  proofreading", *Psychological Research*, doi:10.1007/s00426-022-01699-3 (VERIFIED,
  publisher PDF): two eye-tracking experiments **failed to find a robust self-generation
  effect** (Expt 2: weak, non-significant) — the effect is real in the literature but
  fragile. Robust findings that *do* transfer: **word errors (real-word substitutions)
  are detected less often than non-word errors** — the verbal twin of the
  plausible-but-wrong note; function-word errors < content-word errors; more fixations
  and more time → more detections; fluid intelligence predicted performance.
- **Pilotti & Chodorow (2009; 2012)** (VERIFIED via PsycNet records): familiarity can
  cut both ways ("perceptual salience" vs predictability accounts); as delay between
  memorising and proofreading increased, errors detected per minute increased.
- **Transfer statement (analogy, not music evidence):** (i) the MOLA rule "NOT only by
  the composer or copyist" and Henle's external-proofreader team are the profession's
  institutional answer to the same familiarity problem the lab studies measure — the
  practice is older and stronger than the lab effect size; design should follow the
  *practice* (independence, delay, multiple readers) while citing the lab work only as
  supporting analogy. (ii) The word-error < non-word-error detection gap is the best
  available experimental warrant for assuming plausible-but-wrong notes are the
  hardest class for unaided reading. (iii) "Change the surface to break familiarity"
  (print it, change the font — practitioner advice) has an OMR analogue: re-render the
  MusicXML in a *different* notation layout/font for the review pass, so reviewers read
  the transcription, not their memory of the scan.

---

## 5. DELIVERABLE (a) — Expert-Derived Error Taxonomy for OMR Review

Columns: **Rule QA?** = can deterministic MusicXML rule checks catch it (Yes / Partial /
No). **OMR?** = do OMR engines plausibly produce it (High / Med / Low, by failure-mode
analogy to copyist/engraver errors and known engine behaviour — judgement, not measured).
**Pro catch** = the professional detection mode (§3.1): C = collation, R = intelligent
reading, P = playing/rehearsal, G = geometry/layout inspection.

### A. Pitch-content errors

| # | Category | Definition | Example | Rule QA? | OMR? | Pro catch |
|---|---|---|---|---|---|---|
| A1 | Staff-position pitch displacement | Notehead read/written one staff position off — step (2nd) or, classically, a **third** (line→line) | Copyist's commonest error per Wulfhorst: pitch misplaced by a 3rd; C5 emitted as E5 | No (metre & often harmony still pass) | High | C, P |
| A2 | Clef-context pitch error | Notes interpreted under the wrong clef (missed clef change, alto/tenor clef misread) — all pitches shifted by a clef interval | Debussy's viola note a step high after forgetting C clef (Swanson); OMR missing a mid-staff clef change | Partial (range/parallel checks) | High | C, R |
| A3 | Octave / transposition error | Correct pitch class, wrong octave; or written↔sounding confusion for transposing instruments, 8va/8vb lines missed or invented | Henle part-extraction: "wrong transpositions"; piccolo/glock/celesta/bass octave conventions (ASMAC) | Partial (instrument range) | High | C, R, P |
| A4 | Accidental omission (functional) | A required ♯/♭/♮ absent — note defaults to key signature / previous-bar state | Missing natural cancelling last bar's sharp (course-notes' #1 accidental error) | Partial (only with source or parallel passage) | High | C, P |
| A5 | Accidental misspelling / wrong accidental | Wrong accidental type or enharmonic misspelling (E♯ vs F♮) — pitch may even be right, spelling wrong | Wulfhorst: copyists "misspell accidentals" | Partial (key/harmony spelling rules) | Med | C, R |
| A6 | Courtesy-accidental absence | Pitch correct by rule, but no cautionary accidental where house style expects one (after tie over barline, new bar, new octave, system break, cross-relation) | F♯ in bar 12, F in bar 13 with no ♮ — players carry the sharp over | Partial (encodable per house-style profile; authorities disagree → warning, never hard error) | High (engines rarely emit courtesy signs) | R, P |
| A7 | Plausible-but-wrong note | A pitch that fits key, chord and voice-leading but is not the source reading | Third-displaced note inside the chord (A1's stealth form); step error in C clef | **No** | High | C (only reliable), P (if it clashes in ensemble) |
| A8 | Source-error faithfully reproduced | The scan/print itself contains an error; faithful OMR transmits it | Debussy autograph's forgotten key change; Kalmus reprints preserving original engraving errors | No | Med (inherited, not generated) | R, P + editorial adjudication |

### B. Rhythm / metre errors

| # | Category | Definition | Example | Rule QA? | OMR? | Pro catch |
|---|---|---|---|---|---|---|
| B1 | Bar-arithmetic error | Voice/bar contents don't sum to the metre | Wulfhorst's worked example: "too many beats in the last measure" | **Yes** | High | QA, C |
| B2 | Rhythm distortion | Durations individually legal, collectively wrong (dot missed, tie↔dot confusion, tuplet misread) | Wulfhorst: copyists "distort rhythms"; MOLA Sibelius: "Rhythm s/r half tied to 8th, 16th rest…" | Partial (sums may still pass) | High | C, P |
| B3 | Beaming that lies about the beat | Beam groups obscure metre — rhythm correct, reading wrong | 6/8 beamed 2+2+2 reads as 3/4 (course notes; Gould beaming rules) | Partial (encodable per metre) | High (engines beam by duration runs) | R, G |
| B4 | Rest errors in parts / multi-bar rests | Wrong rest values, miscounted multi-measure rests, rests that don't match score | MOLA extraction failures; Sibelius list: "Add quarter rest, half rest", "LL: add rests" | Partial (bar sums; score↔part diff) | High | C |
| B5 | Tie/slur confusion & extent | Tie read as slur or vice versa; slur starts/ends on wrong note | ASMAC flaw #1: slurs extending to end of tied note; MOLA Previn: repeated "Add slur" errata | Partial (tie pitch-match rule) | High | C, R |

### C. Markings / expression errors (the silent-omission class)

| # | Category | Definition | Example | Rule QA? | OMR? | Pro catch |
|---|---|---|---|---|---|---|
| C1 | Omitted dynamics / articulations / expression marks | Marks present in source absent in output — nothing in the output signals the loss | Wulfhorst list: dynamics, articulations, mute signs, sul pont., expression marks omitted/distorted; Poulenc Gloria: "missing dynamic and articulation markings" | **No** (absence is invisible internally) | High | C only |
| C2 | Misplaced / misassociated marks | Mark attached to wrong note, part, or beat; hairpin without terminal dynamic | Henle parts: "lost or misplaced indications"; hairpins without end dynamics (course notes) | Partial (hairpin pairing, alignment) | High | C, R, G |
| C3 | Inconsistent parallel passages | Same figure treated differently at its repetitions (articulation, dynamics, beaming, spelling) | Henle proofreaders specifically "point out differences in parallel passages"; Swanson's vanishing accents | Partial (pattern-diff is computable — an underused QA opportunity) | High | R (+QA assist) |
| C4 | Structural-marker errors | Rehearsal letters/numbers, repeat signs, ottava signs omitted, misplaced, or out of step between score and parts | Wulfhorst list; MOLA: rehearsal letters must match landmarks + measure numbers | Partial (sequence checks; score↔part diff) | Med | C, R |
| C5 | Text / lyrics errors | Syllable misalignment, wrong word division, tempo/instrument text garbled | Gould vocal word-division rules; Honegger *King David* score's misspelt English text by a copyist "unfamiliar with English" | Partial (syllable-note count) | High | C, R |

### D. Score↔part / derivation errors

| # | Category | Definition | Example | Rule QA? | OMR? | Pro catch |
|---|---|---|---|---|---|---|
| D1 | Extraction divergence | Part differs from (verified) score after extraction/transposition/layout | The entire MOLA Sibelius list genre: "Corrections for Differences between Score and Parts" | **Yes, if** score is ground truth (diff) | High (for any derived export) | C (diff) |
| D2 | Cue errors | Cues missing, wrong instrument, wrong pitch/transposition, cue notes in wrong octave | Henle: "erroneous cues" in extracted parts | Partial | Med–High | C, P |
| D3 | Page-turn / layout failure | Turn during continuous playing; overcrowded or overspread systems; collisions | MOLA 2020: bad page turns *are* errata; Coulon on page-turn placement; MPA Revere criteria | Partial (turn-at-rest is computable from layout; readability is not) | Med (only when system renders parts) | G, P |
| D4 | Version mismatch ("Frankenstein set") | Artefacts from different versions/printings combined; corrections applied to some parts, not others | MOLA's Frankenstein sets under one catalogue number | Partial (version stamps/hashes) | Med (regeneration drift) | C, librarian check |
| D5 | Clef/key presentation in parts | Missing cautionary clef/key/time warnings at line starts; wrong clef choice for instrument/range | MOLA guidelines' cautionary-warning rule; ASMAC per-instrument clef table | Partial | Med | G, R |

### E. Engraving-geometry / readability errors (Ross layer)

| # | Category | Definition | Example | Rule QA? | OMR? | Pro catch |
|---|---|---|---|---|---|---|
| E1 | Spacing distortion | Horizontal spacing not proportional-ish to duration; cramped/empty systems | Ross spacing tables; MPA Revere: "neither overcrowded nor overspaced" | Partial (in rendered output; N/A to raw MusicXML) | Med (renderer-dependent) | G |
| E2 | Beam angle / stem geometry faults | Wrong beam slope, stem lengths, collisions of elements | Henle: "even wrong beam angles do not remain undetected"; ASMAC: collisions, misaligned dynamics | Partial | Med | G |
| E3 | Wrong notation for the idiom | Correct pitches in non-idiomatic notation (tremolo slashes, percussion rolls as trills, unplayable notation) | ASMAC: tremolo = 3 slashes; rolls by slashes not trills | Partial (idiom rule packs) | Med | R, P |

### F. Editorial-status errors (unique to a verification system)

| # | Category | Definition | Example | Rule QA? | OMR? | Pro catch |
|---|---|---|---|---|---|---|
| F1 | Unmarked editorial intervention | Reviewer/system silently alters a reading; output no longer distinguishes source content from emendation | What NMA typography (small print, brackets, dashed slurs) exists to prevent | **Yes** (provenance data model) | n/a (system design) | Editor audit |
| F2 | Undecided reading signed off | A doubtful passage resolved by default/timeout rather than adjudication | MOLA `?` items are conductor decisions — they must reach a named human | Yes (workflow state) | n/a | Editor |
| F3 | Lost errata knowledge | A found error/correction not recorded in a reusable, versioned errata record | Poulenc Gloria: corrections re-derived for decades before lists circulated | Yes (workflow) | n/a | Librarian/editor |

**Taxonomy takeaways for Round-1 claims:** (1) The classes split cleanly into
*internally checkable* (B1, D1, parts of B/C/D) vs *collation-only* (A7, C1, A4 in
isolation) vs *judgement-only* (A6, A8, C3, E3). Any detection-rate claim must state
which mode the reviewer was using; "human detection rate" without a mode is meaningless.
(2) Omission errors (C1) and plausible-wrong notes (A7) — both High-plausibility for OMR —
are the two classes silent reading is worst at, by both practitioner testimony and the
§4 analogy. (3) Parallel-passage inconsistency (C3) is the highest-value *new*
deterministic-QA opportunity the expert literature points to: professionals catch
errors this way constantly, and it is computable over MusicXML.

---

## 6. DELIVERABLE (b) — Design requirements "a professional would recognise"

**Workflow (from Henle + MOLA):**
- **R1. Independence rule.** The reviewer of a page/part must not be its producer
  (engine operator / importer). Encode MOLA's clause in workflow: sign-off requires a
  *qualified reviewer ≠ producer*. Where staffing forces self-review, require a
  time-delay and a changed-surface re-render (analogy §4) and log the exception.
- **R2. Budgeted multi-pass protocol, by pass type, not by vibes.** Minimum viable
  Henle: Pass 1 collation vs source image (pitch/rhythm); Pass 2 markings pass
  (dynamics/articulation/slurs/text — the C-class); Pass 3 intelligent-reading pass
  (parallel passages, doubtful passages, house style); Pass 4 (where feasible)
  playback/play-through pass (MIDI/audio rendering listened to against expectation, or
  an actual player for parts). Parts/derived exports get their own Pass 1–2 (Henle's
  +3). Each pass is a separately logged, separately assignable task.
- **R3. Adjudication role.** Reviewer flags are *notes to an editor*, not edits:
  a named editor adjudicates doubtful passages (Henle model; MOLA `?` → conductor).
  Statuses must include an explicit **"questionable — authority decision required"**
  state that blocks silent sign-off (F2).

**Views / tooling:**
- **R4. Collation view as the primary review surface.** Source image and transcription
  synchronised at measure/note level, with a score↔part diff mode (the Sibelius-list
  genre) and a parallel-passage diff mode (C3). Collation is how professionals catch
  A7/C1; a review UI without tight image↔XML alignment forces reviewers into the
  weakest detection mode (unaided reading).
- **R5. Changed-surface re-render.** Offer review rendering in an alternate font/layout
  (and transposed/concert toggle for parts) to break familiarity and to expose
  transposition/octave errors (A3) — check parts at concert pitch against the score.
- **R6. Playback pass built in.** One-click audio rendering per part and per score,
  with follow-along highlighting; log that the pass happened (Henle's play-through,
  made cheap). Range/playability flags per instrument (ASMAC clef/transposition tables
  as data).
- **R7. House-style profiles.** QA rule packs parameterised by declared profile
  (publisher/period/idiom): accidental-scope convention, courtesy-accidental policy,
  beaming rules, clef tables. Findings graded **error / warning / house-style note**
  (MPA: rules "not necessarily rigid"; Gould: alternatives exist). No universal
  hard-fail on contested conventions (§3.4).

**Outputs / records:**
- **R8. Errata-list export in MOLA format.** Columns: Status code (`*` critical —
  would stop rehearsal / `X` necessary before performance / `?` questionable —
  authority decision / blank nice-to-fix) | Part/Instrument | Movement | Rehearsal
  mark | Measure | Beat | Correction in "s/r (should read)" controlled vocabulary |
  Prepared by | Date. This is the format orchestra librarians already consume; a
  proprietary JSON alone would not be recognised as an errata deliverable.
- **R9. Critical-report-style decision log.** Every non-mechanical correction records:
  location, source reading, adopted reading, rejected alternative(s), evidence
  (source image region / parallel passage / other edition), rationale class
  (collation / style / playability / house style), decider, date — the Kritischer
  Bericht pattern (NMA/Bärenreiter/Henle). The log ships with the edition, not in a
  side database nobody exports.
- **R10. Visible intervention marking.** In rendered output, editorial emendations are
  visually distinguishable (NMA convention: small print / brackets / dashed slurs) with
  a toggle to view the diplomatic (as-scanned) text. Never silently overwrite (F1).
- **R11. Version integrity.** Every artefact (score, each part, errata list, decision
  log) carries edition/version ID + hash; the sign-off screen lists the exact set —
  the anti-Frankenstein check (D4). Re-exports after any correction re-run derivation
  QA (D1) automatically.
- **R12. Living errata.** Post-sign-off error reports append to the same errata record
  and trigger re-issue notes (Henle reprint loop; Poulenc lesson). Errata are a
  cumulative public artefact of the edition, not tickets that close and vanish.
- **R13. Severity by consequence.** Triage queues sort by MOLA-style consequence
  (stops rehearsal → must fix → questionable → cosmetic), computed with musical context
  (tutti vs doubled vs solo, redundancy across parts), not by error-type alone (§3.5).

---

## 7. DELIVERABLE (c) — Source list with verification status

**Canonical / standards**
1. Gould, Elaine. *Behind Bars: The Definitive Guide to Music Notation*. Faber Music,
   2011. ISBN 978-0571514564. — VERIFIED (publisher brochure behindbarsnotation.co.uk;
   review: College Music Symposium 51, symposium.music.org/51/reviews-1752877057/behind-bars-the-definitive-guide-to-music-notation).
   Quoted rules pp. 78/86 via secondary quotation (MEI-L; TromboneChat) — page-level
   UNVERIFIED against the book itself.
2. Ross, Ted. *Teach Yourself the Art of Music Engraving & Processing*. Hansen Books,
   1970 (3rd ed. 1987), 278 pp. — VERIFIED (LilyPond documentation literature list,
   lilypond.org; bookseller/catalogue records). Content characterisation via LilyPond
   essay + Ooloi essay (ooloi.org/home/do-we-still-need-ross) — secondary.
3. Stone, Kurt. *Music Notation in the Twentieth Century: A Practical Guidebook*.
   W. W. Norton, 1980. ISBN 0393950530. — VERIFIED (Google Books; Harvard MARC via
   OpenLibrary; Yale Kurt Stone Papers). **Corrects the brief's "Gardner Read, 1978".**
4. Read, Gardner. *Music Notation: A Manual of Modern Practice*. 1964; 2nd ed.
   Taplinger, 1979. — VERIFIED (Univ. at Buffalo bibliography; Denemo/LilyPond docs).
5. Read, Gardner. *Modern Rhythmic Notation*. Indiana University Press, 1978.
   ISBN 0253338670. — VERIFIED (publisher/bookseller records).
6. Music Publishers' Association (US). *Standard Music Notation Practice*. ©1966,
   rev. 1993. PDF: https://www.mpa.org/wp-content/uploads/2018/06/standard-practice-engraving.pdf
   — VERIFIED (fetched via search extract).
7. MPA. Paul Revere Awards guidelines 2020–21 (notesetting criteria). mpa.org —
   VERIFIED.
8. Roemer, Clinton. *The Art of Music Copying: The Preparation of Music for
   Performance*. Roerick Music, 1973. — VERIFIED bibliographically (Curtis Institute
   catalogue). Content not directly read — treat content claims as UNVERIFIED.

**Editorial practice / proofreading workflows**
9. G. Henle Verlag (blog, Norbert Gertsch et al.). "No error in the system. In praise
   of our proofreaders", 2018-03-12.
   https://www.henle.de/blog/en/2018/03/12/no-error-in-the-system-in-praise-of-our-proofreaders/
   — VERIFIED, read in full. (≥6 score proofreadings; ≥3 more for parts; intelligent
   reading; play-through; reprint errata loop.)
10. Henle. "The Mysteries of Urtext Revealed" (Hal Leonard-hosted Henle PDF,
    halleonard.com/bin/MiscClassicalHenleurtext2012.pdf) — VERIFIED via search extract.
11. Gertsch MTNA 2011 Henle session report (Joy Morin, colorinmypiano.com, 2011-04-07)
    — VERIFIED as a report; secondary for Henle's collect/evaluate/edit steps.
12. Bärenreiter. "Bärenreiter and the evolution of Urtext" (Sheet Music Plus blog,
    2022-03-11) — VERIFIED via search extract (publisher-authored).
13. Neue Mozart-Ausgabe, Editorial Principles + Critical Commentary description
    (dme.mozarteum.at PDF) — VERIFIED via search extract.
14. Bärenreiter complete-edition pages (Tartini / Schubert / Schütz, emag.baerenreiter.com)
    — VERIFIED via search extract (critical-report apparatus pattern).
15. Grier, James. *The Critical Editing of Music*. Cambridge University Press, 1996.
    — VERIFIED (library catalogue incl. contents + p. xiii quotation).
16. Grier, James. "Editing", Grove Music Online. doi:10.1093/gmo/9781561592630.article.08550
    — VERIFIED (article record + PDF extract).
17. Strings Magazine. "The Changing Role of Music Editors in Classical Music"
    (stringsmagazine.com) — VERIFIED via search extract (Henle/Bärenreiter editors
    Woodfull-Harris, Jost; years-per-edition; fingering policy change).

**MOLA / librarians / errata artefacts**
18. MOLA. *Guidelines for Music Preparation* (1993; rev. 2001, 2004; current PDF).
    https://mola-inc.s3.eu-west-1.amazonaws.com/files/mola3/MOLA-Guidelines-for-Music-Preparation.pdf
    and https://composersforum.org/wp-content/uploads/2017/04/MOLA-Guidelines-for-Music-Preparation.pdf
    — VERIFIED (proofreading clause quoted from the guidelines text).
19. MOLA errata list: Previn, *Music for Wind Orchestra* (G. Schirmer, 2014).
    http://digital.schirmer.com/webleafs/Previn-MUSIC-FOR-WIND-errata.pdf — VERIFIED,
    format and status codes read directly.
20. MOLA errata list: Sibelius, Violin Concerto Op. 47 (Florida West Coast Symphony,
    2008; Scribd copy) — VERIFIED via search extract; Scribd is a re-upload, content
    matches MOLA form — cite with that caveat.
21. "Errata and the Orchestra Librarian" (Eastman School / IML Polyphonic archive,
    iml.esm.rochester.edu) — VERIFIED via search extract (MOLA catalogue c. 900 titles
    as of writing; reprint-error analysis).
22. Hickman, Joe. "A New Edition of Poulenc's Gloria: Review and Errata List",
    *Choral Journal*, Nov 1999 (ACDA PDF) — VERIFIED via search extract.
23. Harp Column. "Things Are Not as They Appear" (harpcolumn.com) — VERIFIED via search
    extract (MOLA 2020 session definition of errata; Frankenstein sets; Swanson/Debussy
    examples). Journalistic, practitioner-grade.
24. Wulfhorst, Martin. *The Orchestral Violinist's Companion* (2012), ch. 9.24.
    https://www.orchestermusiker.org/Chapter_9.24_Misprints.pdf — VERIFIED, read via
    search extract (copyist error profile; score↔part discrepancy; worked example).

**Practitioner checklists**
25. ASMAC. "Common Notation Flaws". https://asmac.org/education/music-prep/common-notation-flaws/
    — VERIFIED via search extract.
26. Coulon, Jean-Pierre. "Repository of music-notation mistakes" (2011, MusiXTeX docs)
    — VERIFIED existence/scope via search extract.
27. MUS228 Notation and Engraving course notes (university2u.com) — UNVERIFIED tertiary;
    used only where its proofreading-pass description converges with Henle/MOLA.

**Analogy (text proofreading science — labelled transfer, §4)**
28. Daneman, M. & Stainton, M. (1993). *Reading and Writing* 5(3), 297–313.
    doi via PsycNet record 1994-00403-001 — VERIFIED.
29. Burgoyne, A. P., Saba-Sadiya, S., et al. (2022). *Psychological Research*.
    doi:10.1007/s00426-022-01699-3 — VERIFIED (publisher PDF, Georgia Tech mirror).
30. Pilotti, M. & Chodorow, M. (2009) *Reading and Writing* 22(3), 245–260; (2012)
    *Journal of Research in Reading* 35(2), 204–214 — VERIFIED via PsycNet records.

**Not verified / not used as evidence:** any specific proofreading protocol attributed
to Ross or Gould personally (none found — their books are normative, not procedural);
Gradus Music "engraving rulebook" pages (gradusmusic.com) — a commercial site whose
Gould/Ross/Read attributions could not be independently confirmed; used only as a lead
to the octave-accidental disagreement, which is independently documented in MEI-L and
forum quotation of Gould p. 78. Hindemith — excluded per brief.
