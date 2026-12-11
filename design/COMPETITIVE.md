# COMPETITIVE — MusicXML OMR Studio vs. the field

*Research date: 2026-12-11. Every factual claim carries a source URL. Prices are
stated only where a cited page verified them; conflicts and stale figures are
flagged inline. "Gap" statements are our analysis, grounded in the cited
product scopes. Companion document: `PRD.md`.*

**Our position in one sentence:** every incumbent sells *recognition* plus
manual editing inside its own editor; nobody sells *proof* — a deterministic,
evidence-linked verification that a digitised score matches its printed
original. That is the layer MusicXML OMR Studio occupies.

---

## Summary table

| Product | Input | Target user | Pricing (verified) | Verification story |
|---|---|---|---|---|
| MuseScore Studio + NoteVision | PDF/image/audio (cloud) | Everyone; schools, hobbyists | Editor free (GPLv3); musescore.com Pro ~$29.99–39.99/yr (sale pricing, unstable) | None — black-box conversion, fix by eye in editor |
| Audiveris | Scan/PDF | Technical, patient users | Free, AGPL-3.0 | Glyph-level editor; no musical-semantic QA advertised |
| Soundslice | PDF/photo scan | Practising musicians, teachers | Free / Plus $5/mo / Teacher $20/mo | Scan-time clarification prompts only; page-capped |
| Flat.io | PDF/image (1 credit/page) | Classrooms, collaborators | Power $9.99/mo or $49.99/yr | Instrument-confirmation prompt only |
| ScanScore | Scan/phone/PDF | Tiered: hobby → professional | 1-yr $19/$49/$99; lifetime $49/$129/$249 | Measure over/under-fill flags + guided assistant — closest rival |
| PhotoScore & NotateMe | Scan/PDF | Sibelius-centric publishers/arrangers | Ultimate 2020 bundle $249 (retail) | Scan-over-output visual compare; no QA report; product frozen at 2020 |
| StaffPad | Handwriting, audio | Composing on tablet | $49.99 one-time + IAP | No printed-score input at all |
| Dorico | MIDI import (no OMR) | Professional engravers | SE free / Elements $99.99 / Pro $579.99 | Proofreading panel checks *rules*, never a *source* |
| AnthemScore | Audio only | Musicians transcribing recordings | Desktop $29–$99 one-time; web $9.99–$29.99/mo | Manual note editing vs spectrogram |
| Klangio (incl. Scan2Notes) | Audio; Scan2Notes: photo/PDF | Creators, educators | Pro $14.99/mo etc.; single song $4.99 | Scan2Notes drops dynamics/articulations/lyrics silently |

---

## 1. MuseScore Studio + NoteVision (Muse Group)

- **Target user:** composers, students, schools, hobbyists — a full notation
  editor for piano, guitar, choir, band, jazz ensemble or orchestra
  https://exedepot.com/en/soft/musescore/
- **Core promise:** free, professional-grade notation editing, playback,
  printing.
- **Pricing:** MuseScore Studio is free and open source (GPL v3), "no
  limitations"; the Pro/Pro+/Premium plans belong to the separate
  musescore.com sharing site https://github.com/musescore/MuseScore ;
  https://www.lilachbullock.com/is-musescore-free/ . Pro sale pricing seen at
  $29.99/yr, Pro+ $39.99/yr (promotional, unstable)
  https://musescore.com/pro/ua-landing/test/?utm_medium=DP&utm_source=facebook&utm_campaign=MU_WW_DP_FB_WEB_ALL_240823_LANDING&utm_content=MU_WW_DP_FB_WEB_ALL_240823_LANDING&utm_term={{ad.name}}
- **OMR-adjacent import:** musescore.com's PDF conversion was historically
  backed by Audiveris; the current engine is Muse Group's own **NoteVision**
  ("Muse Group's own recognition engine (not Audiveris)… free with an upload
  limit; unlimited with MuseScore Pro Plus")
  https://playablenotes.com/sheet-music-scanner-pricing . NoteVision launched
  July 2025 and outputs an editable .mscz opened in MuseScore Studio;
  "MuseScore Studio itself doesn't open PDFs"
  https://www.sheetmusicapps.com/guides/pdf-to-musicxml/ . Community reports
  from 2026 describe the previously free PDF import becoming paywalled and
  confusing ("now I get a message saying that i have to pay to upload")
  https://www.facebook.com/groups/451086145074737/permalink/3107769116073080/
- **Strengths:** (1) best free destination editor, full MusicXML/MIDI/MEI
  import/export; (2) huge distribution and community catalogue; (3) now has
  first-party OMR + audio import, so casual users never leave the ecosystem.
- **Gap:** conversion is a black-box cloud funnel — users report output "full
  of weird errors that take forever to find and fix," with no deterministic QA
  pass and no link from an error back to the source image region
  https://www.facebook.com/groups/musescore/permalink/37669581172641405/ .
  **Our exploit:** be the pre-MuseScore trust layer — engine-agnostic import
  (including NoteVision/Audiveris output), deterministic QA with source
  evidence, clean proven MusicXML out. We complement MuseScore; we do not
  compete with it as an editor.

## 2. Audiveris

- **Target user:** technical, patient users working from IMSLP scans or
  out-of-print editions, "willing to correct the output by hand, including
  large multi-hundred-page scores" https://hysenlabs.com/projects/audiveris-audiveris
- **Core promise:** free, open-source OMR: scanned score image → symbolic
  MusicXML.
- **Pricing:** free, $0; licence **AGPL-3.0** (network copyleft — a hosted
  modified version must offer source) https://github.com/Audiveris/audiveris ;
  https://audiveris.github.io/audiveris/_pages/handbook/
- **Strengths:** (1) scale/openness — hundreds of pages, documented .omr
  format and Java API; (2) hybrid engine plus built-in correction editor,
  designed around the admission that "a 100% recognition ratio is simply out
  of reach in many cases"; (3) MusicXML 4.0 export.
  https://grasppy.com/radar/repo/Audiveris/audiveris/
- **Weaknesses in evidence:** MusicXML export is a lossy subset of the .omr
  record https://hysenlabs.com/projects/audiveris-audiveris ; in a cited 2024
  study over 52,884 measures, Audiveris produced 45,822 — ~13% of measures
  missing, from pages with no output at all (per a librarian training module
  citing Torras, Biswas & Fornés 2024)
  https://ai-for-music-libraries.vercel.app/pdfs/module-06-scores-and-parts-omr.pdf ;
  users call cleanup "pretty painful" with limited correction options
  https://trombonechat.com/viewtopic.php?t=23603
- **Gap:** correction is glyph-level, not musical-QA-level; no triaged
  worklist of incomplete measures / dangling ties / unclosed slurs is
  advertised. **Our exploit:** Audiveris is one adapter among several; our QA
  + review layer is exactly what its users do by hand today, inefficiently.
  (AGPL caution for any hosted use — see PRD risks.)

## 3. Soundslice

- **Target user:** practising musicians, teachers, and sites embedding
  interactive notation — plans segmented "for yourself, your students or your
  website" https://www.soundslice.com/plans/
- **Core promise:** interactive sheet music synced to real audio/video for
  practice and teaching.
- **Pricing (official plans page, opened 2026-12-11):** Free $0; Plus
  $5/month; Teacher $20/month for 100 students; Licensing $100/month. Scan
  allowance: Free 2, Plus 100, Teacher/Licensing 200 pages/month; free scans
  limited to 1 page and 32 bars https://www.soundslice.com/plans/ ;
  https://www.soundslice.com/sheet-music-scanner/
- **Strengths:** (1) best-in-class practice player (slow-down, looping, part
  soloing); (2) strong proprietary OMR that "asks you for help… instead of
  just making a (possibly incorrect) automatic decision" — the closest
  analogue to a review step in this set, but framed as scan-time
  clarification, not post-hoc QA https://www.soundslice.com/sheet-music-scanner/ ;
  (3) teaching/embedding business with an API tier.
- **Gap:** scanning is metered and captive (max 200 pages/month, max 25
  pages/scan on Plus) — book-length or full orchestral restoration is
  impractical on published tiers, and archival fidelity is not its promise.
  No deterministic QA report or audit trail.
  **Our exploit:** unlimited-length, restoration-first projects with a
  provable QA pass, exporting out to the user's real editor.

## 4. Flat.io (Tutteo)

- **Target user:** composers, students, and especially educators/classrooms
  wanting browser-based collaborative notation
  https://blog.flat.io/flat-vs-sibelius/
- **Core promise:** Google-Docs-style collaborative notation in the browser.
- **Pricing:** Flat Power $9.99/month or $49.99/year (a $299 lifetime option
  appears on Flat's blog; minor discrepancy across Flat pages)
  https://www.thegeeksclub.com/platforms/flat/ . OMR is credit-metered:
  "Scanning costs one AI credit per page"; packs of 30 pages $9.99, 70 pages
  $17.99, 300 pages $49.99 https://help.flat.io/en/music-notation-software/omr/
- **OMR:** now a proprietary in-house AI model ("an AI model we designed and
  trained from scratch, in-house") claiming layout fidelity on large scores
  and a review step that asks the user to confirm uncertain instruments
  https://blog.flat.io/scan-sheet-music-flat-own-model/ . Limits: engraved
  Western notation only, max 50 pages per scan
  https://help.flat.io/en/music-notation-software/omr/ . A developer OMR API
  exists, also credit-per-page https://flat.io/developers/docs/api/omr/
- **Strengths:** (1) real-time collaboration on every plan; (2) education
  moat (Classroom/Teams/Canvas/LTI, assignments); (3) rapidly improving
  first-party OMR with a public changelog (vendor benchmarks, not
  independently verified) https://flat.io/changelog/omr
- **Gap:** OMR review is instrument/title confirmation only — no
  deterministic musical QA, no evidence-linked audit; the centre of gravity
  is composing/teaching in Flat's own format, not faithful restoration for
  Finale/Dorico/MuseScore. **Our exploit:** sell the verification Flat
  doesn't — QA issue list per score, source evidence for every fix, engine
  choice — to editors/archivists Flat for Education will never prioritise.

## 5. ScanScore

- **Target user (official tiering):** Melody "for hobby musicians, students,
  band members and instrumentalists"; Ensemble "for choir singers, piano
  players, music teachers and educators"; Professional "for professional
  musicians, choir / ensemble directors and composers… from a single melody
  to a full orchestra" https://scan-score.com/en/products/
- **Core promise:** dedicated desktop scan → play → edit → export, without a
  full notation suite.
- **Pricing (official shop, opened 2026-12-11):** 1-year, no auto-renewal —
  Melody $19 (1 staff), Ensemble $49 (≤4 staves), Professional $99
  (unlimited); lifetime $49/$129/$249. ⚠️ Third-party comparisons from
  Oct–Nov 2026 list older $9/$39/$79 1-year prices — superseded; official
  figures above are current https://scan-score.com/en/products/ ;
  https://playablenotes.com/sheet-music-scanner-pricing
- **Workflow/strengths:** side-by-side source vs. recognised score; purple
  underline = incomplete bar, blue = too many notes (a primitive measure-fill
  flag); playback to hear errors; new in 3.5 (Sept 2026) a **Scan Assistant**
  that "shows you what to fix first and guides you to a clean score"
  https://scan-score.com/en/products/ ; independent review:
  https://colindorman.com/horn/scanscore-review/
- **Gap:** its QA stops at measure-fill inside a closed, single-engine
  desktop app — no cited support for dangling ties, unclosed slurs,
  cross-system staff continuity, or an exportable QA report; if its engine
  fails on a score there is no alternative path inside the product.
  **Our exploit:** ScanScore *validates willingness to pay for correction*.
  Outflank it with deeper deterministic QA, multiple engines via adapters,
  and a shareable, evidence-linked review instead of a single-user silo.

## 6. PhotoScore & NotateMe (Neuratron)

- **Target user:** Sibelius-centric composers, arrangers and publishers;
  PhotoScore "sends music directly to Sibelius, or saves MusicXML for
  importing into Finale, Dorico and other editors"
  https://www.neuratron.com/photoscore.htm
- **Core promise:** scan printed sheet music/PDFs into editable notation at a
  vendor-claimed "over 99.5% accurate on most PDFs and originals."
- **Pricing:** paid desktop licence; Sweetwater lists the PhotoScore &
  NotateMe Ultimate 2020 Bundle at $249 https://www.sweetwater.com/store/detail/PhotoScr2020--neuratron-photoscore-and-notateme-ultimate-2020-bundle
- **Status — stale, not formally discontinued:** no discontinuation
  announcement from Neuratron/Avid was found (any such claim is *unverified*
  at vendor level). Verified: the current version is still "ULTIMATE 2020"
  https://www.neuratron.com/photoscore.htm ; B&H lists Sibelius-bundled
  PhotoScore editions as "Discontinued"
  https://www.bhphotovideo.com/c/product/1186664-REG/sibelius_99006567900_photoscore_notateme_ultimate.html ;
  PhotoScore Lite remains bundled free with Sibelius
  https://secure.sibelius.com/products/photoscore/lite.html
- **Strengths:** (1) breadth — slurs, dynamics, lyrics, grace notes, tuplets,
  repeats, guitar tab, percussion staves; Sibelius's page claims "up to 64
  staves per page" for complex orchestral arrangements
  https://secure.sibelius.com/products/photoscore/lite.html ; (2) on clean
  engraved originals, independent testing found many scans "analysed
  flawlessly" https://www.soundonsound.com/reviews/neuratron-photoscore-notateme-ultimate-2020?amp ;
  (3) mature correction-in-place editor with the original scan above the
  output.
- **Gap:** the 99.5% figure is a vendor claim with no independent test, and
  "the full output still needs proofreading" https://stavewave.com/best-sheet-music-scanner ;
  on poorer originals accuracy "go[es] off a cliff"
  https://www.soundonsound.com/reviews/neuratron-photoscore-notateme-ultimate-2020?amp .
  A tool that *proves* fidelity bar-by-bar instead of asserting a headline %
  has no incumbent here. The professional orchestral-scanning niche is
  effectively abandoned by its only credible occupant.

## 7. StaffPad (Muse Group)

- **Target user:** composers writing original music by hand on a tablet
  https://apps.apple.com/us/app/staffpad/id1442074103 ; "part of Muse Group
  since 2021" https://en.wikipedia.org/wiki/StaffPad
- **Core promise:** write notation with a pencil; it becomes typeset,
  playable notation instantly. Also converts piano playing/recordings to
  notation with on-device ML.
- **Pricing:** $49.99 one-time + in-app sound libraries (US App Store,
  current) https://apps.apple.com/us/app/staffpad/id1442074103
- **Gap for us:** StaffPad is an *origination* tool — no scan/PDF OMR of
  printed scores in its feature set; no source document exists, so no
  source-vs-output verification is possible. Not a direct competitor; it
  shows Muse Group's gravity well (StaffPad + MuseScore + NoteVision under
  one owner).

## 8. Dorico (Steinberg)

- **Target user:** professional composers, arrangers, engravers, publishers
  https://www.kvraudio.com/product/dorico-pro-by-steinberg
- **Core promise:** fastest path from composition to publication-quality
  engraved score and parts.
- **Pricing:** Dorico SE free; Elements 6 $99.99; Pro 6 $579.99 (perpetual)
  https://praisetracks.com/perfect-scores-faster-with-dorico-6-available-now/
- **Transcription reality:** Dorico's "transcription" is MIDI-domain (smart
  MIDI import, polyphonic MIDI transcription). "An arbitrary audio recording
  still needs a transcription step before it becomes editable notes," and it
  has **no scanned-score OMR** https://musicianstack.com/music-transcription-software/
- **The QA landmark:** Dorico 6's **Proofreading panel** — "an entirely new
  framework that allows Dorico to check your project for dozens of potential
  issues" (metrical problems, superfluous/repeated markings, impractical
  instrument changes, string playability)
  https://download.steinberg.net/automated_updates/sda_downloads/c2180b3c-bfcb-4cd1-afc5-ea41e618c728/Dorico_6.0_Version_History.pdf
- **Gap:** Dorico proofreads a score against *musical rules*, never against
  a *source document*, and has no OMR front-end. It is also the
  Finale-refugee destination (Finale crossgrade to Dorico Pro at $149.99 in
  the 2026 sale) https://www.scoringnotes.com/news/black-friday-2026-deals/ .
  **Our position:** the verified front-end that feeds Dorico — source-
  fidelity QA that rule-based proofreading does not attempt.

## 9. AnthemScore (Lunaverus)

- **Target user:** musicians who want a score from a recording and expect to
  tidy it https://www.thegeeksclub.com/platforms/anthemscore/
- **Core promise:** drop in an MP3, get editable sheet music, MIDI and tab.
- **Pricing:** desktop Lite $29 / Professional $39 / Studio $99 one-time;
  web Plus $9.99/mo, Pro $29.99/mo (per Lunaverus's pages as reported Nov
  2026; some third-party listings show $44/$110 — conflict flagged)
  https://techpilot.ai/tools/anthemscore/
- **Gap:** audio-only — no printed-score input, so nothing can be *restored*
  from paper; its FAQ concedes vocals/chords are not detected and non-A440
  music may be processed inaccurately
  https://www.thegeeksclub.com/platforms/anthemscore/ . Correction is manual
  editing against a spectrogram with no QA report and no authoritative
  original to be faithful to.

## 10. Klangio — Transcription Studio, Piano2Notes, Scan2Notes

- **"Klavier AI" — not verified.** No Klangio product by that name was found;
  the piano product is **Piano2Notes** (family: Piano2Notes, Guitar2Tabs,
  Drum2Notes, Sing2Notes, Violin2Notes, Wind2Notes)
  https://karlsruhe.digital/en/2025/09/klang-io-ki-musik/
- **Target user:** musicians, educators, creators turning recordings into
  playable notation https://techpilot.ai/tools/klangio/
- **Pricing:** subscription-with-allowance + pay-per-song + non-expiring
  ticket packs: Instrument Pro $14.99/mo (50 transcriptions/mo), Studio Pro
  $19.99/mo, Ultimate $29.99/mo (250/mo), single full song $4.99
  https://techpilot.ai/tools/klangio/ ; tickets "from 3 for €5.99"
  https://pianotosheetmusic.com/blog/klangio-pricing
- **Strengths:** widest instrument breadth, true multi-instrument full-mix
  transcription, exports PDF/MIDI/MusicXML/Guitar Pro, DAW plugin and API
  https://klang.io/blog/klang-io-vs-songscription-ai/
- **Its OMR arm, Scan2Notes:** browser OMR for piano and other instruments at
  Pro $14.99/mo, 50 scans/month https://playablenotes.com/best-sheet-music-scanners-for-piano —
  but "Dynamics, articulations, grace notes and lyrics aren't read" by
  Scan2Notes (same source). **Gap:** exactly the markings that define a
  faithful restoration are silently dropped, with no QA report flagging their
  absence.

## 11. PlayScore 2 (Organum Ltd / Dolphin Computing)

- **Lineage:** built by Organum (Oxford) with interface from Dolphin
  Computing; Organum's CEO created the handwriting-recognition engine used
  in NotateMe/PhotoScore https://www.sheetmusicapps.com/reviews/playscore/
- **Target user:** practising musicians, students, choirs, teachers who want
  to *hear* a printed page — "a scanning and practice tool"
  https://www.sheetmusicapps.com/reviews/playscore/
- **Pricing:** free for single pages; Productivity $5.99/mo or $34.99/yr;
  Professional $6.99/mo or $59.99/yr (App Store, Oct 2026)
  https://apps.apple.com/us/app/playscore-2/id1449591118?platform=mac
- **Strengths:** genuine full-notation OMR breadth including chamber, band
  and orchestral; MusicXML export with text, dynamics, articulation;
  Sound On Sound: "a fabulously useful, easy-to-use app"
  https://www.soundonsound.com/reviews/playscore-2?amp
- **Gap:** playback-first; PDF import and MusicXML export need Professional,
  and "its exported files are licensed for non-commercial use unless you
  arrange otherwise with the developer" https://blog.flat.io/opuscan-vs-playscore-2/ —
  that licence restriction alone excludes publishers, archives and commercial
  restoration. No correction/verification workflow aimed at a provably
  faithful edition.

## 12. Ecosystem (not competitors — building blocks and precedents)

- **music21** — open-source Python toolkit for computer-aided musicology,
  BSD-licensed (bundled corpus has separate terms)
  https://music21.org/music21docs/about/about.html#about . Role: analysis
  layer precedent — parse MusicXML into objects and check programmatically.
  This project uses the same pattern with its own Fraction-exact event model
  rather than depending on music21's float-friendlier model.
- **Verovio** — open-source MEI engraving library (LGPLv3) rendering MEI to
  interactive SVG, with MusicXML import; "designed… for interactive
  applications, such as music notation editors or interactive digital
  editions" https://www.verovio.org/index.xhtml ;
  https://github.com/rism-digital/verovio . Role: candidate renderer for
  source-aligned review (clickable SVG notes) beyond the demo's VexFlow.
- **MEI** — community XML encoding for musical documents (ECL v2.0),
  supporting editorial markup and facsimile integration that MusicXML does
  not; "The goal of MusicXML is to be an interchange format… MEI… can also
  encode information about the notation and its intellectual content"
  https://mei.fepoulpa.net/about/ . Role: optional scholarly/archival export
  (v1.0+), not the MVP interchange format.
- **Finale (MakeMusic) — discontinued, and it matters.** Finale was
  developed "from 1988 until 2024, when it was discontinued"; MakeMusic
  announced on 2024-08-26 that it would "no longer be developed or sold,"
  with support ending a year later, and a Steinberg/Dorico partnership as
  the alternative https://en.wikipedia.org/wiki/Finale_(scorewriter) ;
  http://makemusic.zendesk.com/hc/en-us/articles/25843888130839-Finale-Sunset-FAQ .
  Dorico cannot open .mus/.musx directly — MusicXML export from Finale is
  the migration bridge (same FAQ). A large installed base of Finale-era
  scores and users is in forced migration, and MusicXML is the only road.
- **Neumascan (adjacent, per-page service)** — pure per-page pricing (first
  line free, then $1.99/page per a 2026 roundup) and business pages aimed at
  schools/choirs, arrangers, bands and publishers
  https://neumascan.com/en/business ; https://neumascan.com/en/blog/best-sheet-music-scanner-apps .
  Its published time assumptions (hand re-typing 49 min per full-score page
  vs. 20 min checking OMR — explicitly "our assumption, not a measurement")
  mark the economic gap a *measured* correction-time advantage could claim
  https://neumascan.com/en/business .

---

## The three biggest cross-cutting gaps (the opening)

1. **Nobody guarantees — or even measures — fidelity to the printed
   original.** PhotoScore markets an untested "99.5%"; Scan2Notes silently
   drops dynamics, articulations, grace notes and lyrics; PlayScore 2 is
   built to *sound* right, not to *be* right. No incumbent issues a
   deterministic, reproducible QA report (per-measure/per-symbol
   discrepancies vs. the source) or anything like a fidelity certificate.
   Users know it: "fixing all the errors from the upload is taking me hours"
   https://musescore.org/en/comment/1226841 ; "fixing it takes longer than
   typing the music out"
   https://medium.com/@jusimpple/best-pdf-to-musicxml-converters-2026-818b15b4069b ;
   "Bite the bullet and enter the notes. You'll spend less time in the long
   run" https://www.facebook.com/groups/dorico/permalink/4480949492182768/ .
   And beat-count checks alone don't catch structural errors — a documented
   case study found a whole system shifted down one staff (violin notes in
   the piano RH, LH replaced by rests) while every bar's beats added up
   https://dev.to/yubo_wang_347f4bb0b2798ef/your-omr-result-has-the-right-beats-in-every-bar-and-is-still-wrong-checking-musicxml-with-python-5d57 .

2. **Correction is trapped inside each vendor's editor and engine, and is
   unaudited.** Dorico 6's Proofreading panel — the category's best QA
   feature — checks rules, not sources. PhotoScore offers scan-over-output
   eyeballing with no issue list, triage queue, or accept/reject audit
   trail. Every other tool's correction is note-level manual editing. A
   purpose-built verification layer — discrepancies ranked by severity,
   side-by-side source proofing, logged human decisions, engine-agnostic —
   is unoccupied territory, and it avoids a head-on accuracy arms race with
   Muse Group and Flat, both now training proprietary OMR models.

3. **Orchestral / multi-staff restoration for professional delivery is
   underserved and its incumbent is frozen.** The only tool credibly
   claiming complex orchestral scanning (up to 64 staves/page) is a 2020
   product being marked discontinued by major retailers. Page caps
   (Soundslice 200/month, Flat 50/scan, MuseScore free-upload limits) and
   practice/classroom positioning leave ensembles, publishers and archives
   restoring long orchestral scores with no workflow for cross-page
   consistency, reviewer hand-off, or auditability. Meanwhile the human
   alternative costs $10–$30/page with 2–5 business-day turnaround
   https://musicnotationhub.com/sheet-music-services/music-engraving/ —
   the price ceiling a verified machine pipeline must beat on time, not
   just price.

**Market size:** no sourced TAM figure for OMR/score-scanning specifically
was found; published "music recognition market" reports describe *audio*
identification (Shazam-type), a different market, and must not be cited as
OMR TAM https://www.coherentmarketinsights.com/industry-reports/music-recognition-app-market .
TAM is therefore stated as **unknown** in the PRD.
