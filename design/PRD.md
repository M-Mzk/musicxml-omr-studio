# PRD — MusicXML OMR Studio (product)

*Version 0.1, 2026-12-11. Companion: `COMPETITIVE.md` (evidence for every
market claim below). Internal evidence: `experiments/` (EXP-001),
`docs/ROADMAP.md` (stage gates E00–E09), dossiers in `~/workspace/musicxml_handoff/`.*

## 1. Product vision (3 lines)

OMR output is a draft; nobody today can prove a digitised score matches its
printed original — so scores get re-typed by hand, or trusted blindly.
MusicXML OMR Studio is the verification layer between any OMR engine and any
notation editor: deterministic QA, evidence-linked human correction, and a
certified Canonical MusicXML out.
We sell *proof and time*, not recognition.

## 2. Primary persona

**"Ensemble librarian-arranger" — one specific person.**
Part-time (often volunteer or per-season) music librarian for a community /
semi-professional orchestra or wind ensemble of 30–80 players. She owns the
physical scores, prepares parts before each concert cycle, and already uses
a notation editor (today: Finale 27 — a discontinued product — or
MuseScore). She is musically expert but not a software engineer; her scarce
resource is weekend hours before rehearsals start.

Why this persona, from evidence: librarians' conventional options are
print/photocopy/collate ("takes a librarian hours"), rental parts ("may not
exist or may cost more"), or re-entering the whole score ("an enormous
amount of work and guaranteed to introduce errors")
https://unscore.me/guides/how-to-prepare-orchestra-parts . Professional
training material for music librarians already teaches OMR judgement —
run Audiveris + MuseScore, sort errors into categories, "decide when manual
entry is simply faster" — as a core skill
https://ai-for-music-libraries.vercel.app/pdfs/module-06-scores-and-parts-omr.pdf .
She also sits on the Finale-migration fault line: Finale was discontinued
in August 2024, support has ended, and MusicXML is the only migration
bridge to Dorico/MuseScore
http://makemusic.zendesk.com/hc/en-us/articles/25843888130839-Finale-Sunset-FAQ .

**Secondary segments (not the MVP target):** independent arrangers (today
they hire out re-typing at $10–$30/page
https://musicnotationhub.com/sheet-music-services/music-engraving/),
educators transposing for students, musicologists (who additionally want
MEI/provenance — later), hobbyists (price-sensitive, one-off — later,
self-serve only).

## 3. Job to be done

> When the only usable copy of a piece my ensemble will perform is a printed
> score (or a scan of one), I need an editable score and correct parts for
> our actual line-up, **that I can trust without proofreading every note
> myself**, before rehearsals start — so I spend my hours on music, not on
> hunting silent OMR errors.

The pain is measured in the user's own words across forums: "Transposing
only takes 3 seconds. But fixing all the errors from the upload is taking me
hours" https://musescore.org/en/comment/1226841 ; on dense pages, fixing
OMR output "takes longer than typing the music out"
https://medium.com/@jusimpple/best-pdf-to-musicxml-converters-2026-818b15b4069b ;
"Every time I've tried [scanning], the results were so bad that I would end
up programing the music in myself. Eventually, I just gave up on scanning
altogether" http://forum.makemusic.com/pr334c.html?f=6&m=454731 .
The enemy is not inaccuracy — it is *unlocated* inaccuracy.

## 4. The wedge

**Wedge: verified restoration of one public-domain ensemble work at a time,
for ensemble librarians — scan in, certified MusicXML + parts-ready file
out, with a QA report that lists every remaining suspect measure.**

Concretely, the first use case we must beat everyone on:

> A librarian uploads a scan/PDF of a public-domain orchestral or band score
> (one movement, ≤ ~30 pages). She gets back: (a) MusicXML that opens in
> Dorico/MuseScore/Finale, (b) a deterministic QA report — every measure
> checked for fill per part/staff/voice, dangling ties, unclosed slurs,
> missing/stale key & time signatures, cross-system staff continuity — each
> issue pinned to its source-image location, and (c) a review session where
> she adjudicates only the flagged spots (approve / direct-edit / leave as
> unknown), ending in a signed-off "Canonical" file with a full decision log.

Why we win this wedge and incumbents don't:

- **PhotoScore**, the only credible orchestral scanner, is a frozen 2020
  product with an untested "99.5%" claim and no QA report
  (`COMPETITIVE.md` §6).
- **Audiveris** is free but its correction is glyph-level and "pretty
  painful"; a cited 2024 study found ~13% of measures missing outright on
  its test set (`COMPETITIVE.md` §2).
- **ScanScore** validates the correction-UX market but stops at
  measure-fill underlines in a closed single-engine app (§5).
- **MuseScore/NoteVision, Flat, Soundslice** meter by page, cap length,
  and keep correction inside their own editors (§1, §3, §4).
- **Dorico 6's Proofreading panel** proves demand for QA — but it checks
  rules, never a source (§8).

Why the wedge is *ours* technically — it is exactly the project's
correction-method research, productised:

1. **Deterministic QA over a Fraction-exact event model** (already built:
   Stage 1 analyzer; seeded defects detected; output deterministic). This
   catches the error classes users actually name — broken rhythms, lost
   triplets, staff-shifted systems — including errors a beat-count check
   misses (documented staff-shift case study, `COMPETITIVE.md` gap 1).
2. **Two-axis triage (priority × repair-mode) + evidence-linked approval:**
   the reviewer sees the source image region next to every issue; nothing
   is silently "fixed"; unknowns stay unknown (no invented rests, no
   wholesale pitch shifts). This is the HCI research claim of the project —
   and the reason correction time can drop without trust dropping.
3. **Engine-agnostic adapters with immutable raw output + hashes:** if one
   engine fails on a dense page (EXP-001: homr scored F1 0.871 on Beethoven
   Op.18 No.1 mm.1–8, with *all* errors concentrated in the cello part —
   8/20 events correct — while the other three parts were perfect), the
   librarian re-runs or cross-checks instead of being trapped. Cross-engine
   disagreement becomes review evidence, never an automatic patch.

## 5. Scope

### MVP (the demo, productised — "prove the wedge on real data")

In:
- Upload one score (PDF or page images), one movement at a time.
- Run ≥ 2 adapters (homr + Audiveris) server-side; immutable raw + hashes.
- Deterministic QA (Stage 1 rules as shipped) + issue list with
  source-image evidence per issue.
- Direct-manipulation correction on rendered staff notation + two-axis
  adjudication (the current demo's interaction model, on real excerpts).
- Export Canonical-candidate MusicXML + QA report (JSON/PDF) + decision log.
- Public-domain/CC0 repertoire only, with per-work source & licence record
  (as in `data/exp001/SOURCES.md`).

Explicitly **cut** from MVP:
- Accounts, payments, team collaboration, cloud library.
- Arrangement features (Phase 2 is a separate branch by project law —
  arrangement never flows back into the canonical score).
- Handwriting OMR; audio transcription (Legato2 stays an experimental
  sensor lane behind its E-LEGATO gates, never a patch authority).
- AUTO repair of any kind (whitelist stays empty until Stage 2 gates pass
  per patch type).
- MEI export; parts extraction/transposition (that is the editor's job —
  we deliver a trustworthy score, Dorico/MuseScore make the parts).

### v1.0 (first sellable product)

- Accounts, projects, storage: multi-movement works, full scores of
  arbitrary length (no page caps — this is a differentiator), versioned
  canonical releases with reproducible hashes (Stage 4 gate).
- Stage 2/3: per-patch-type AUTO where fixtures+gold prove 100% accuracy
  with zero non-target diff; approval-apply with stale-approval rejection.
- GPU adapter (LEGATO-class engine) behind the same adapter contract.
- Cross-engine disagreement view; cross-page/system continuity QA.
- Reviewer hand-off: a second person can review; decisions are attributable.
- Pricing experiment (see §8 open questions): per-work or librarian-season
  subscription; must undercut the $10–$30/page human-copying benchmark on
  *time*, not necessarily on sticker price.

### Later

- MEI export + facsimile alignment for musicologists/archives.
- Publisher/API tier: batch restoration with QA certificates (the
  auditability no incumbent offers).
- Audio-sensor lane (Legato2-class) as anomaly evidence *if* E-LEGATO
  gates pass.
- Arrangement branch (Phase 2) as a clearly separate product surface,
  starting only from locked Canonical scores.

## 6. Quality bars (measurable)

Repertoire classes: **A** = clean typeset, 1–2 staves; **B** = chamber,
3–6 staves; **C** = orchestral, ≥ 7 staves / dense engraving. Event match =
exact (part, measure, onset, pitch, duration) multiset comparison on a
Fraction time axis — the EXP-001 method.

| Bar | Target | Baseline / evidence |
|---|---|---|
| Raw adapter event F1, class A | ≥ 0.97 | Project TC03 (Clara Schumann, piano): 0.9624 — close, not met |
| Raw adapter event F1, class B | ≥ 0.92 per part, no part < 0.80 | EXP-001 (homr, Op.18 No.1 mm.1–8): overall 0.871; Vn/Va parts 1.00, **cello 0.40** — the "no part left behind" clause exists because of this |
| Raw adapter event F1, class C | ≥ 0.85, measured on a published gold set | No incumbent publishes such a number; our gold set (E07) is the asset |
| QA detection | 100% of seeded mutations detected; every finding located or explained | Stage 1 gate (already the repo's acceptance rule) |
| Post-review canonical fidelity | Event F1 = 1.00 vs. gold on the audited sample before a release may be called Canonical | Stage 4 gate; human sign-off, movement-level Music Lock |
| Time-to-canonical | Median human review+correction ≤ 8 min per class-B page, ≤ 20 min per class-C page, measured in the review UI | Vendor *assumption* for hand re-typing a full-score page is 49 min (Neumascan, explicitly "not a measurement") — we must publish *measured* numbers |
| Export fidelity | MusicXML opens in Dorico, MuseScore Studio and Finale 27 with zero import errors; semantic diff after round-trip = 0 non-target events | Finale round-trip is the project's own historical acceptance test (TC01/TC04) |
| Determinism | Same input hash → byte-identical QA report | Stage 1 property, already implemented |

Any bar missed on a repertoire class is stated on the product page for that
class. Publishing our own measured failures (e.g. the EXP-001 cello part)
is part of the trust positioning — incumbents publish only headline claims.

## 7. Demo-to-product path

**What the GitHub Pages demo already proves** (https://m-mzk.github.io/musicxml-omr-studio/):
the interaction thesis — deterministic QA issues triaged on two axes,
evidence-linked adjudication, direct staff-notation editing, live re-QA —
running on a real public-domain excerpt (OpenScore CC0 Beethoven Op.18
No.1) with measured EXP-001 numbers, not a synthetic toy.

**What it does not prove:** throughput, multi-page works, accounts, engine
orchestration, or that strangers will pay.

Next steps, in order:
1. **OMR worker service:** job queue + pinned engine containers (homr,
   Audiveris on CPU; LEGATO-class on GPU later), adapter contract enforced
   (immutable raw, settings hash, timing, warnings). Demo's browser-side QA
   is re-implemented server-side from the same deterministic core.
2. **Storage & provenance:** object storage for scans/raw/canonical with
   content hashes; per-work licence record is a required field (PD
   composition ≠ PD edition — see risks).
3. **Accounts & projects:** one user, one ensemble, many works; reviewer
   hand-off. Auth via standard OAuth; no bespoke credential handling.
4. **Gold corpus & evaluator as a public asset (E07):** independent 8–16-bar
   golds per repertoire class + holdout protocol — this is both the quality
   gate and the marketing proof.
5. **Payments last:** only after time-to-canonical is measured with real
   librarians (design partners: 3–5 community ensembles).

## 8. Risks and open questions

**Risks**
- **Engine ceiling on dense scores.** EXP-001's cello-part collapse (F1
  0.40 in that part) shows single-engine raw quality can fail by *part*, not
  uniformly. Mitigation: multi-engine adapters + per-part quality reporting;
  residual risk remains the project's core research problem.
- **Licensing of components.** Audiveris is AGPL-3.0 — running a modified
  Audiveris as a hosted service triggers source-offer obligations; adapter
  isolation must be reviewed by counsel before v1.0 (legal interpretation
  here is unverified). LEGATO's base model is gated; Legato2's licence is
  stated GPL-3.0 but its repo has no LICENSE file (project record).
- **Copyright of editions.** A public-domain composition can sit in a
  copyrighted modern edition. Mitigation: MVP accepts PD/CC0 sources with
  recorded provenance; user-uploaded scans need a rights attestation flow
  (open question below).
- **Incumbent catch-up.** Dorico has shipped rule-based proofreading; Flat
  and Muse Group are training proprietary OMR and could add source-QA.
  Our moat is the gold corpus, the audit trail, and engine neutrality —
  all perishable; speed matters.
- **Correction method may not generalise.** EXP-001's first repair method
  (TADR) produced 0 applicable changes on the real excerpt — an honest
  negative result. The wedge therefore rests on *detection + triage* value
  first; automated repair is Stage-2-gated research, not an MVP promise.

**Open questions**
- Willingness to pay: no source validates a paid "verified restoration"
  tier between $5–$15/mo consumer tools and $10–$30/page human copying.
  Needs primary research with design-partner librarians before v1.0
  pricing is set.
- Rights model for user uploads of in-copyright editions (fair-use /
  private-study variance by jurisdiction, esp. JP/US/EU) — needs legal
  review; MVP sidesteps it with PD-only intake.
- Is the QA certificate itself a deliverable anyone pays for (publishers,
  archives), or only a trust feature? Test with the publisher/API tier
  later; do not build it for MVP.
- Market size: **unknown.** No sourced TAM for OMR/score-scanning exists in
  our research (published "music recognition" figures describe audio
  identification — a different market). We plan bottom-up from ensemble
  counts we can enumerate, not top-down from invented TAM.
