# DELIBERATION LOG — Claims Panel, MusicXML OMR Studio

*Two adversarial rounds, 2026-12-11. Panel: Proponent, Skeptic
(devil's advocate), Product Thinker; Chair (integration, plus two
independent evidence checks). Final integrated output:
`RESEARCH_CLAIMS.md`. This log records positions, the strongest
objections, and what changed because of them — including everything the
panel killed.*

## Inputs

- HCI prior-work report (44 verified papers):
  `~/workspace/research_notes/omr-review-ui-hci-prior-work-20261211-1145/report.md`
  — its §6 held five paper-shaped ideas and §5 six gap claims.
- Project dossiers (Ver.4.0.1) in `~/workspace/musicxml_handoff/`;
  repo `README.md`, `docs/DESIGN.md`, `docs/ROADMAP.md`.
- Mid-deliberation product input: `design/PRD.md`,
  `design/COMPETITIVE.md` (persona, wedge, EXP-001, TADR), forwarded to
  both Round-2 panelists with integration/attack instructions.
- Chair's independent checks: Hajič et al., ISMIR 2016 (cost-to-correct
  testbed, 1,000+ human judgments); a 2026 ED-triage systematic review
  (most ML triage UIs show a risk score with no action guidance).

## Round 1

**Proponent** proposed three theses — (T1) the decidable-domain thesis
(notation's grammar partitions errors into provably-invalid vs.
plausible-but-wrong; score correction as the cleanest HCI testbed),
(T2) warrant-not-confidence (fixes rest on qualitatively different
warrants; compressing them into a scalar destroys calibration
information), (T3) the score as a ledger of adjudicated claims — and
five claims: warrant-typed triage; partitioned verification (embodied
verification for the plausible class); evidence-linked approval as
ledger entry; disagreement-first ordering with omission probes;
two-axis separation tested orthogonally. Pedal demoted to an enabler.

**Product Thinker** grounded the payer (professionals/institutions who
must *sign* for a digitised score; RNIB's braille replacement revolving
around in-house MusicXML production), the competitor table (Audiveris,
SmartScore, PhotoScore, Soundslice, Klangio, MuseScore/NoteVision…),
and product claims P1 time-to-certified, P2 bounded residual rate,
P3 zero invented music / defensible file, plus a stop-claiming list.

**Skeptic** verdicts (the round that shaped everything):

| Target | Verdict | Killing / wounding evidence |
|---|---|---|
| Two-axis triage concept | **KILLS** | Bugzilla/ISTQB severity≠priority (1998); Parasuraman–Sheridan–Wickens 2000 type×level matrix (a paper the research report never cited); Sheridan–Verplank ≈ MANUAL/APPROVAL/AUTO; Snyk, moderation, clinical matrices |
| Evidence-linked approval | **WOUNDS** | Mechanism = branch protection / four-eyes / SOC 2. Bansal does *not* predict failure (their explanations were unverifiable; a source crop is checkable — Fok & Weld). Real threat: Buçinca — forcing least preferred, high-NFC advantage, no-AI beat all AI conditions on wrong-AI trials |
| Embodied verification (playing) | **KILLS** | Nápoles et al. 2017 (n=55): playing *impaired* detection vs. listening; Montemayor 2023 (conducting). The planted-error paradigm is 60+ years old in aural-skills pedagogy — a literature the research report never searched |
| Formal-domain thesis | **KILLS** | The QA is a linter; notation rules formalised at TENOR 2017; fidelity is perceptual, not formal. Panko: word errors ~66% vs. non-word ~81% — the asymmetry is a quantified text result |
| Priority ordering / omission | **WOUNDS** | Satisfaction of search (radiology, 50 years) owns the phenomenon; probes are catch trials. Residue: measurement only |
| Feasibility of the programme | **WOUNDS** | Real OMR errors are correlated cascades; seeded corpora invalid (Just et al. FSE 2014); prevalence trap; interaction power vs. tiny population (Cavez n=9); 8–16-bar gold cannot support per-type profiles; demand characteristics |
| Philosophy vocabulary | **KILLS as contribution** | "Adjudication" = PR review / double reading; UNKNOWN = three-valued logic, Trivy's UNKNOWN severity |

Skeptic's **unkillables**: (i) no controlled patch-approval study exists
in OMR, in any vocabulary searched; (ii) verification gating on
checkable source evidence as an independent variable; (iii) the
per-error-type detection profile as a descriptive baseline.

## Product-team input (between rounds)

PRD/COMPETITIVE landed: primary persona = ensemble librarian-arranger
(Finale 27, forced migration, weekend hours); wedge = verified
restoration of one PD work at a time; enemy = *unlocated* inaccuracy;
EXP-001 measured (homr, Op.18 No.1 mm.1–8, F1 0.871, cello part 0.40);
TADR repair = 0 applicable changes, so the wedge rests on detection +
triage. The Chair forwarded this to the Proponent (integrate; connect
Evaluations to persona/wedge; no repair-efficacy smuggling) and to the
Skeptic (attack the joins: "certified" wording, 8-bar evidence base,
detection-only time economics, gap-as-kind-vs-degree, persona realism).

## Round 2

**Proponent's revision memo** conceded every Round-1 kill without
relitigation, ran two self-stress-tests — warrant-typing vs. the
Admiralty Code and database provenance (labels conceded; residue =
automation-rights binding as a variable + per-class false-acceptance
profile), disagreement ordering vs. query-by-committee (algorithm
conceded; residue = behavioural measurement under heterogeneous
sensors) — positioned against Hajič ("our variable is interface design
at fixed engine output"), restructured feasibility (real-output
corpora, prevalence manipulated, profile study first), and proposed
the surviving thesis: *value migrates from recognition to
verification; located vs. unlocated uncertainty*, with two stance-level
falsifiers. Six revised claims, ranked: profile → gating →
time-to-certified → listening-vs-playing → warrant factorial →
disagreement ordering.

**Skeptic's Round-2 report** attacked the new material and the PRD
joins:

- Warrant labels **KILLED** again, harder (Admiralty, GRADE, W3C PROV,
  fact-check verdict scales); rights-binding **KILLED** (OPA policy
  engines; JMIR 2026 autonomy gradient A0–A4) and noted it is vacuous
  while the AUTO whitelist is empty. The interaction prediction
  **WOUNDED**: no supporting study for source-type labels; label-effects
  literature predicts `RULE-PROOF` may *raise* false acceptance —
  demanded two-sided pre-registration with a harm endpoint.
- Disagreement ordering: novelty **KILLED** (QBC, Seung et al. 1992);
  omission prediction **WOUNDED** — disagreement cannot rank an error
  all sensors missed; split probes from ordering. Narrow OMR test
  **survives** (time-to-severe-error at equal review time).
- Ledger: novelty **KILLED** (PROV/CWLProv, git blame, ALCOA+);
  delayed-audit *advantage* **KILLED** as an assertion (zero supporting
  studies; self-consistency/hindsight bias) — but the delayed-audit
  *question* **survives** as the most original question of the round.
- Routing: separable from Nápoles for listening (conceded fairly), but
  the audio lane is **circular** — a rendering of the hypothesis cannot
  verify fidelity to the source. Audio demoted to plausibility cue.
- Hajič: **KILLS** evaluation-design novelty (time-to-canonical *is*
  cost-to-correct renamed); **fails to kill** the product use of the
  metric as a controlled-study endpoint.
- Venue bars, specifically: CHI main track = workshop-grade as stated
  (first-in-domain needs a transferable factorial mechanism); ISMIR
  publishable as stated; TENOR the natural home; WoRMS/LBD the
  small-N fallback.
- PRD joins: "certified/proof" wording **KILLED** (the QA is
  rules-checking — the PRD's own Dorico criticism; sample F1 extrapolated
  to a movement is induction), with a MAY-SAY replacement box and a
  coverage-on-the-face rule. EXP-001 generalisation to product bars
  **KILLED** (n=20 events, CI ≈ ±0.22; class-C bar has no data at all).
  Time bars **KILLED as stated** (no measured baseline; Neumascan's
  checking assumption equals our class-C bar; "measured in the review
  UI" excludes the dominant fix cost = metric gaming); wedge
  **WOUNDED** (detection saves search, not fix time; value is inverse
  to need). Competitive "nobody" **WOUNDED** to degree-not-kind
  (ScanScore's Scan Assistant, Soundslice's clarification, PhotoScore's
  compare all exist) with a checkable replacement sentence. Persona
  **WOUNDED**: librarian (story) vs. copyist/publisher (customer and
  subject pool) must be split into three rows; no claim may borrow
  evidence across rows.

## What changed because of the deliberation (Chair's integration)

1. **All mechanism novelty is gone, on purpose.** The final document
   claims measurements, a conjunction (first controlled patch-approval
   study in OMR), and product properties — nothing else.
2. **The philosophy shrank to one falsifiable stance** (located vs.
   unlocated uncertainty) with two stance-level falsifiers, including a
   field revealed-preference falsifier.
3. **Two claims changed sign or kind:** embodied verification became
   "listening helps, self-playing hurts" (Claim 4); warrant-typing
   became a two-sided question with a registered harm endpoint
   (Claim 3).
4. **Two claims were split:** disagreement ordering vs. omission
   probes (Claim 5); ledger-as-infrastructure (P1) vs. ledger-as-effect
   (Claim 6, question only).
5. **Product language was put under discipline:** "certified/proof"
   banned externally; MAY-SAY wording with adjudication coverage on the
   face of every report; all minute/F1 bars re-labelled internal,
   unmeasured targets; the time metric redefined end-to-end.
6. **Sequencing changed:** the descriptive profile (Claim 1) now goes
   first because it sizes every other study; corpora must be real
   multi-engine outputs; prevalence is a manipulated variable.
7. **Persona split** (discovery / study population / buyer) is binding
   on all claims.

## Open items the panel leaves to the project

- Systematic pre-submission search (ACM DL / ISMIR / NIME) — all gap
  statements are keyword-search-grade, per the research report's own
  "Could not verify" section.
- E07 gold set (≥3 works/class, ≥2 editions, IAA, holdout) is the
  critical path for Claims 1–5 and P2–P3 alike.
- PRD revision to absorb §3's wording and persona discipline
  (owned by the product team; this panel's demands are recorded in
  `RESEARCH_CLAIMS.md` §3 and §5).
