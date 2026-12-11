# RESEARCH CLAIMS — MusicXML OMR Studio

*Output of the Claims Deliberation Panel (two adversarial rounds, 2026-12-11).
Panel: proponent, skeptic (devil's advocate, prior-work armed), product
thinker; chair integration. Process record: `DELIBERATION_LOG.md`.
Companions: `PRD.md`, `COMPETITIVE.md`, `DESIGN_SPEC.md`.
Grounding: HCI prior-work report (44 verified papers) at
`~/workspace/research_notes/omr-review-ui-hci-prior-work-20261211-1145/report.md`;
project dossiers at `~/workspace/musicxml_handoff/`.*

**How to read this document.** Every mechanism named here is prior art —
the panel killed all concept-level novelty claims (see §4). What survives,
and what this project actually claims, is: **a philosophy (§1), a set of
controlled measurements nobody has run in this domain (§2), and product
properties that are provable by construction (§3).** Novelty attaches to
the measurements, never to the mechanisms.

---

## 1. Philosophy — one page

### The thesis

> **When generation is cheap and plausible, value migrates from recognition
> to verification.** A transcription system's worth is therefore not how
> much music it produces, but how completely it converts *unlocated*
> uncertainty into *located* uncertainty: every remaining doubt given an
> address — a part, a measure, a source-image crop, a named decider — or
> else honestly labelled UNKNOWN. An artifact is trustworthy not when it
> is error-free, but when its errors are findable and its certainties are
> earned.

**Why this is the thesis, and not the ones we started with.** The panel
began with three candidate theses; two were killed (see §4) and one
survived in weakened form:

- *"Music is a formal, verifiable domain"* — **killed.** Notation's
  well-formedness layer is decidable, but that layer is a linter
  (measure-fill = arithmetic, tie pairing = bracket matching; formalised
  at TENOR 2017). The hard layer — is this pitch what the printed page
  says? — is perceptual fidelity, where the scan is the only oracle. What
  survives is an engineering rationale, used throughout the design:
  *keep the decidable layer and the oracle-only layer visibly separate,
  because they earn different kinds of certainty and deserve different
  repair rights.*
- *"Adjudication UI" / "the unknown stays unknown" as concepts* —
  **killed as contributions** (adjudication is PR-review and radiology
  vocabulary; UNKNOWN is three-valued logic and Trivy's UNKNOWN
  severity). They remain design-rationale *values*, and appear in this
  document only as such.
- *"Warrant, not confidence"* — **survived only as an empirical question**
  (Claim 3 below): warrant *typing* is the Admiralty Code and GRADE;
  whether type labels change reviewer behaviour differently from scalar
  confidence is untested, and the sign of the effect is not guaranteed.

The surviving thesis is deliberately not about a mechanism. It is a claim
about **where value lives** once any engine can produce a fluent,
plausible score: in the conversion of doubt into addresses. It is also
the product's wedge stated philosophically: the enemy named by users is
not inaccuracy — it is *unlocated* inaccuracy ("fixing all the errors
from the upload is taking me hours", PRD §3). And it generates the
project's honesty rule, adopted from PRD §6 as part of the stance, not a
marketing tactic: **measured failures are published per repertoire class,
because for a buyer who must sign her name to a score, a stated miss is
the only credible form of a trust claim.**

**What would falsify the stance** (not a UI variant):

1. If, across repertoire classes, reviewers given the full
   located-uncertainty apparatus (addresses, source crops, decision log)
   sign off scores **no faster and no more accurately** than reviewers
   given a clean apparatus-free transcription of equal engine quality —
   then locating uncertainty buys nothing once generation is good enough,
   verification is not the locus of value, and the product should compete
   on recognition after all.
2. Independently: if users in the field systematically refuse the
   apparatus over a full rehearsal cycle and prefer an unlocated but
   fluent file, the stance fails as a description of where value lives,
   whatever the lab numbers say.

---

## 2. Research claims (ranked)

*Format per claim: Mission / Solution / Evaluation. Ranking is by
novelty × feasibility × product value, as revised after both skeptic
rounds. Shared evaluation base: corpora built from **real multi-engine
outputs** (error cascades preserved — synthetic seeding is invalid for
this domain, per the mutation-validity problem, Just et al. FSE 2014);
wrong-patch prevalence is a manipulated variable, never a fixed
convenience rate; primary endpoint family follows Hajič et al.'s
cost-to-correct (ISMIR 2016) — we manipulate **interface design at fixed
engine output**; Hajič measured tools, we measure review conditions.
Venue guidance from the panel: ISMIR / TENOR are the natural homes;
CHI main track only if Claim 3 or Claim 5 is the factorial centrepiece,
since CHI requires a finding that transfers beyond the domain.*

### Claim 1 — A per-error-type, per-part detection profile for notation review *(foundational baseline)*

- **Mission:** No controlled study of patch-approval review exists in
  OMR, in any vocabulary the panel searched — and nothing else in this
  programme can be powered or priced until we know, per error type and
  per part, what reviewers actually catch. EXP-001 (pilot, 8 bars) showed
  engine failure is concentrated by part (cello F1 0.40 vs. perfect
  violin/viola, overall 0.871); whether *human* detection is equally
  non-uniform, and where the engine-failure map and the human-miss map
  fail to overlap, is unknown.
- **Solution:** A descriptive baseline study: score-literate reviewers
  approve/reject patches drawn from real multi-engine outputs on
  public-domain ensemble excerpts, reporting detection rate,
  false-acceptance rate, and time per error type (pitch, rhythm,
  clef-propagated cascade, articulation, omission) × per part, at both
  deployment-like (low) and experimental (high) wrong-patch prevalence.
- **Evaluation:** The deliverable is the profile itself, with confidence
  intervals honest about the recruitable population, on a released gold
  set (E07: ≥3 works per repertoire class, ≥2 editions, inter-annotator
  agreement reported, holdout preserved). Falsifiable expectation:
  detection is significantly non-uniform across type × part cells (the
  notation analogue of Burgoyne et al.'s word/non-word asymmetry in
  text). If detection turns out uniform, the profile still stands as the
  baseline — and Claims 2–5 lose their assumed structure, which is
  exactly why this study goes first.

### Claim 2 — Verification gating on checkable ground truth

- **Mission:** In every incumbent correction flow, a reviewer can approve
  a patch from the patch alone. The AI-explanations literature (Bansal
  et al., CHI 2021) shows *unverifiable rationales* raise acceptance
  regardless of correctness — but an OMR patch has something most AI
  outputs lack at the moment of decision: checkable ground truth, the
  source-image crop. Whether *requiring a verification act against that
  crop* (gating), rather than merely displaying it, changes false
  acceptance is untested in any domain the panel found.
- **Solution:** Three arms at fixed engine output: (a) patch only;
  (b) patch + evidence crop displayed; (c) patch + **gate** — approval
  disabled until the reviewer performs a crop-anchored verification act.
  The mechanism (gating) is conceded prior art (branch protection,
  four-eyes, SOC 2 change control); the independent variable — gating on
  *independently checkable source evidence*, per Fok & Weld's
  explanation-vs-verification distinction — is the claim.
- **Evaluation:** Pre-registered **co-primary** outcomes, per Buçinca
  et al. (CSCW 2021): false-acceptance rate **and** time, NASA-TLX,
  preference, with Need-for-Cognition as a pre-registered moderator and
  a no-AI control arm on wrong-patch trials (Buçinca's warning: no-AI
  beat every AI condition there). Hypothesis: gating beats display-only
  on false acceptance — forcing, not display, is the active ingredient.
  The claim **fails** if the gain is confined to high-NFC users or is
  bought at time costs breaking the product's time bar; both outcomes
  are publishable and both change the product.

### Claim 3 — Warrant-type labels: a two-sided question

- **Mission:** Reviewers calibrate trust from *something* — a scalar
  confidence, a priority colour, or the kind of warrant a fix rests on
  (rule proof / image evidence / cross-sensor agreement / human
  judgement). Warrant *typing* is conceded prior art (Admiralty Code
  source-reliability × credibility; GRADE in medicine; W3C PROV), and
  binding automation rights to warrant class is a one-line policy in
  existing policy-engine idiom. What has never been measured is whether
  type labels change false acceptance in a verification task with
  checkable ground truth — in either direction.
- **Solution:** At fixed patches and fixed stated confidence, compare
  scalar-confidence labelling vs. warrant-type labelling vs. priority
  only, crossed with patch correctness. The design deliberately includes
  the harm cell: `RULE-PROOF` is an authority label, and the
  label-effects literature predicts authority labels *raise* acceptance
  of rule-passing-but-source-wrong patches (the staff-shift failure in
  COMPETITIVE gap 1: every bar's beats added up, the music was wrong).
- **Evaluation:** Pre-registered **two-sided**: primary outcome is
  false-acceptance rate per warrant class, with RULE-PROOF false
  acceptance registered as a *harm* endpoint, not assumed protective.
  Hypothesis (directional part): type labels reduce false acceptance for
  judgement-only patches relative to scalar confidence; (harm part):
  they increase it for rule-proof-labelled wrong patches. Either result
  dictates a concrete product policy (which classes may display which
  labels, and which may ever enter an AUTO whitelist — a policy the
  product sets by evidence, not by intuition).

### Claim 4 — Listening helps, self-playing hurts: modality by error class

- **Mission:** The naive product instinct for a musician-reviewer is
  "play it through to check it." The music-pedagogy literature says this
  is wrong in a specific way: Nápoles et al. (2017, n=55,
  within-subjects) found participants who *played* a part while
  listening detected significantly **fewer** errors than listeners only;
  conducting also hurt (Montemayor 2023). Pilotti et al. (2004) support
  auditory feedback for *listening*. And a hard epistemic constraint
  bounds the whole idea: audio rendered from the OMR output is generated
  from the hypothesis under test — listening is a **plausibility cue,
  never source evidence**. Which modality helps detection of which error
  class, in a polyphonic approval task, is unmeasured.
- **Solution:** Within-subjects split conditions — visual-only vs.
  visual + listening vs. visual + self-playing — crossed with error
  class and with target-part vs. other-part location, on Claim 1's
  real-output corpus. Predictions pre-registered from the literature,
  headline reversed from this project's Round-1 claim: listening >
  visual-only > self-playing overall, with self-playing specifically
  worst for errors in parts the reviewer is not playing.
- **Evaluation:** Detection rate per condition × class × part-location
  is the primary measure. Success = a signed, class-specific modality
  prescription the product can ship (e.g. "auto-play the suspect part;
  never ask her to play it herself") — and UI copy that labels audio a
  plausibility cue, not evidence. A null interaction refutes the routing
  idea and retires the modality roadmap, pedals included.

### Claim 5 — Disagreement ordering vs. priority ordering (measurement only)

- **Mission:** Satisfaction of search / subsequent search misses
  (radiology, ~50 years) predicts that any ordering which concentrates
  attention early taxes detection later. Ordering by disagreement is
  conceded prior art as an algorithm (query-by-committee, Seung et al.
  1992) — but QBC's assumptions (committee sampled from one version
  space, a training loop consuming labels) do not hold here: the
  "committee" is heterogeneous sensors (deterministic rules, two OMR
  engines, audio) with known asymmetric, part-dependent competence, and
  the consumer is a human reviewer with a severe-error-time budget.
  Whether disagreement ordering helps or blinds that reviewer is
  unmeasured anywhere.
- **Solution:** Same patch set, three queue orders — heterogeneous-
  sensor disagreement-first vs. priority-first vs. source order — with
  omission probes (sensor-quiet measures containing real cascade errors
  from Claim 1's corpus) measured as a **separate** catch-trial
  variable, not conflated with the ordering effect (the skeptic's split:
  disagreement cannot rank an error every sensor missed; if probes do
  the omission work, probes own that claim).
- **Evaluation:** Primary measures paired to the Mission:
  time-to-severe-error at equal review time, **and** miss rate on quiet
  items as a function of position after disagreement-dense blocks.
  Hypothesis: disagreement ordering matches priority ordering on
  severe-error time with a lower quiet-item miss rate; if the miss rate
  rises (satisfaction of search), the shipped queue order follows the
  data. No algorithm novelty is claimed in either outcome.

### Claim 6 — The decision log and delayed self-audit (an open question)

- **Mission:** Every approval in the product writes a citable,
  reversible ledger entry (patch, evidence crop, warrant, reviewer,
  superseded state) — as *infrastructure* this is conceded prior art
  (W3C PROV, git blame, ALCOA+ audit trails), and as a product property
  it is Claim P1 below. The open scientific question is whether the log
  changes what a reviewer can later do: specifically, whether reviewers
  can identify **their own past wrong approvals** better with the log
  than with the source images alone. No supporting study was found in
  any domain; known forces (self-consistency bias, hindsight bias, logs
  that faithfully reproduce not-looking) predict it may not help.
- **Solution:** Two-session design: session 1, gated review per Claim 2;
  session 2, one week later, reviewers audit a sample of their own
  approvals — half with the full decision log, half with source images
  only (no-log control with identical images).
- **Evaluation:** Primary measure: accuracy at identifying own wrong
  approvals, log vs. no-log. The claim is printed as a question, not an
  advantage: without the control arm showing a difference, the product
  may claim auditability (a property) but never improved self-audit
  (an effect).

### Ranking rationale (summary)

| Rank | Claim | Novelty | Feasibility | Product value |
|---|---|---|---|---|
| 1 | 1. Detection profile | First such profile for this QA class | High — descriptive, sizes all else | Directly shapes the QA report |
| 2 | 2. Verification gating | The one IV untested in any domain found | High — 3-arm lab study | The trust mechanism the wedge stands on |
| 3 | 3. Warrant-type labels | Narrow empirical residue after Admiralty/GRADE | Medium — factorial, power-hungry | Sets label & AUTO policy by evidence |
| 4 | 4. Listening vs. playing | Literature-reversed, signed predictions | High — cheap, hard to fudge | A concrete ship / don't-ship prescription |
| 5 | 5. Disagreement ordering | Algorithm conceded; behavioural residue | Medium | Queue order is a free decision — make it from data |
| 6 | 6. Log & self-audit | Most original *question*, zero prior evidence | Medium — two sessions | Supports P1's audit story if it holds |

---

## 3. Product claims

*Wording discipline (binding, from the panel): the words "certified",
"proof", "verified restoration", and the slogan "We sell proof and
time" may **not** appear in user-facing text. What may be said is the
MAY-SAY form: "QA-passed under rule set [version/hash]: N rules, M
findings, all adjudicated or listed as suspect in the attached report.
Human review by [reviewer] on [date] against source images [hash];
decision log [hash]. Audited sample (x% of measures, method stated):
event F1 = y vs. gold." The internal status label "Canonical" is defined
by the log (all findings adjudicated + lock recorded), never as a
fidelity predicate. Persona discipline: discovery persona = ensemble
librarian-arranger (field/time studies only); study population =
recruited expert reviewers; buyer hypothesis = paid copyist/publisher.
No claim may cite evidence from a different row.*

### P1 — The attested edition: zero invented music, fully traceable *(provable by construction)*

- **Promise:** 100% of the notes in a released file are traceable to
  either scan evidence or a named human decision in the decision log,
  and **0 notes were created by the system** to fill a gap, complete a
  slur/tie, or resolve a clef misread — verified by deterministic
  replay. Adjudication coverage is printed on the face of every report.
- **Why it is a claim, not a feature:** every incumbent's deliverable is
  a plausible file with no per-fix provenance; engines routinely emit
  hidden rests/forwards and guessed endpoints (documented for the
  engines in our own adapter notes). The promise is *unverifiable in
  their architecture*; matching it requires analyze/apply separation,
  which contradicts a one-click product. The user-visible form: "Is
  this B♭ in the original?" is answered in one click — crop + approver —
  instead of by re-proofreading the score.
- **How we prove it:** Stage 2/3/4 gates already in `docs/ROADMAP.md`
  (per-patch-type fixture accuracy, zero non-target diff, 100%
  stale-approval rejection, zero unapproved applies, reproducible
  hashes, human sign-off). Test: replay the decision log on the
  immutable raw adapter output and assert semantic equality with the
  released file, with every differing note mapped to ≥1 log entry.
  Publish the replay script with the first dogfood release.

### P2 — Time-to-certified, end to end *(target — unmeasured; do not print numbers until proven)*

- **Promise (internal target):** median human time from upload to a
  signed-off, editor-verified file ≤ 8 min per Class-B page and ≤ 20
  min per Class-C page, and ≥ 50% below the editor-only correction
  baseline on the same raw output — measured **end to end** (scan prep,
  review UI, editor fix time, export/round-trip all included; the
  dominant cost is fixing, and a metric that excludes it is gaming).
- **Why it might be true despite TADR = 0:** the wedge rests on
  detection + triage + located uncertainty, not repair. Located
  uncertainty saves *search* time and residual-error risk; whether it
  saves *total* time is exactly what the study decides — the panel
  notes the inverse-risk: detection value is highest where raw quality
  is already good, i.e. where absolute time saved is smallest.
- **How we prove it:** pre-registered timed study on the E07 gold set
  (≥3 works/class), three arms — Studio workflow vs. editor-only
  correction of identical raw output vs. re-typing — with cost-to-
  correct (Hajič et al. 2016) as the endpoint family and Krings'
  temporal/cognitive/technical split for the time decomposition.
  Baselines must be *measured in the study*: the only existing figures
  (Neumascan's 49 min/page re-typing, 20 min/page checking) are vendor
  assumptions, explicitly not measurements. Any class where the bar is
  missed is published as missed (PRD §6 honesty rule).

### P3 — A bounded, audited residual error rate *(target — to be earned)*

- **Promise (internal target):** after a completed review, ≤ 0.5
  residual pitch/rhythm errors per 100 notes remain, measured by blind
  independent audit — and the release *states its measured rate*
  instead of claiming a headline accuracy percentage.
- **How we prove it:** the E07 gold corpus + unflagged-error probes
  (errors the QA does not flag, planted by using real cascade errors)
  + blind second-reviewer scoring of the released file against gold,
  reported by error type and part. Holdout pages are never used to tune
  QA rules.
- **Risk stated on the claim:** plausible-but-wrong substitutions are
  the class most likely to survive review (Claim 1 measures exactly
  this). If probes show the bound fails for a repertoire class, P3 is
  downgraded for that class and P1 + the located-uncertainty report
  carry the product for that class — in public, per the honesty rule.

---

## 4. Killed ideas — the deliberation record

*Ideas the panel rejected, with the killing evidence. This section is
deliberate: it is the proof the claims above were earned, and the
project's defence against re-proposing them.*

| # | Killed idea | Killed by |
|---|---|---|
| K1 | **Two-axis triage (priority × repair mode) as a concept** | Bugzilla/ISTQB severity vs. priority are independent fields since 1998; Parasuraman–Sheridan–Wickens (2000) formalised type × level-of-automation; Sheridan–Verplank levels 1/5/7 ≈ MANUAL/APPROVAL/AUTO; Snyk severity × patchability; clinical Consequence × Autonomy matrices. Survives only as Claim 3/5-style factorial *measurement*. |
| K2 | **"Music is a formal, verifiable domain" thesis** | The decidable layer is a linter (TENOR 2017 formalised notation quality rules; MusicXML ships an XSD). The fidelity layer is perceptual — the scan is the only oracle. The thesis described the solved layer and misdescribed the hard one. |
| K3 | **Embodied verification by self-playing** | Nápoles et al. (2017): playing while listening detected significantly *fewer* errors; conducting also hurt (Montemayor 2023). The planted-error paradigm is 60+ years old in aural-skills pedagogy. Replaced by Claim 4's split-modality design with reversed predictions. |
| K4 | **Warrant/repair labels and rights-binding as inventions** | Admiralty Code (reliability × credibility, incl. "cannot be judged"); GRADE; W3C PROV; OPA-style policy engines; JMIR 2026 autonomy gradient binding execution authority to evidence level. Also vacuous in the MVP while the AUTO whitelist is empty. Residue = Claim 3's measurement. |
| K5 | **Disagreement ordering as a method** | Query-by-committee (Seung, Opper & Sompolinsky 1992); ensemble disagreement is the standard drift-monitoring signal; disagreement sampling is routine in annotation. Residue = Claim 5's behavioural measurement under heterogeneous sensors. |
| K6 | **Ledger/approval-as-citation as a concept, and "the log improves self-audit" as an assertion** | W3C PROV / CWLProv, git blame, ALCOA+ audit trails. No study anywhere shows audit trails improve *retrospective self-detection*; self-consistency and hindsight bias predict the opposite. Demoted to Claim 6's controlled question; the ledger itself is infrastructure (P1). |
| K7 | **"Adjudication UI" and "unknown stays unknown" as contributions** | Adjudication is PR-review / radiology double-reading vocabulary with no standard of proof, precedent, or appeal actually specified; UNKNOWN is three-valued logic, SQL NULL, Trivy's UNKNOWN severity. Retained as design values only. |
| K8 | **"Certified" / "proof" / "verified restoration" wording, incl. the slogan "We sell proof and time"** | The deterministic QA checks internal rules — the same sin the PRD convicts Dorico 6's Proofreading of. Fidelity rests on fallible human review and on an *audited sample*; extrapolating a sample pass to a movement is induction, not certification. Replaced by the MAY-SAY wording in §3. |
| K9 | **EXP-001 generalised into product quality bars** | One excerpt, one engine, eight bars; the cello figure is 8/20 events (95% interval ≈ ±0.22). PRD §6's per-class bars are aspirations until the E07 multi-work gold set exists. EXP-001 may be cited only as: "in a single 8-bar pilot, errors were concentrated in one part — motivating per-part reporting." |
| K10 | **Priority ordering and omission probes as inventions** | Satisfaction of search / subsequent search misses (radiology, ~50 years) owns the phenomenon; probes are standard catch trials. Residue = effect sizes in score review (Claim 5). |
| K11 | **Automated repair as a near-term product promise (TADR lineage)** | TADR produced 0 applicable changes on the real excerpt. The wedge is detection + triage + located uncertainty; repair is Stage-2-gated research. Any claim smuggling repair efficacy back in is out of bounds until per-patch-type gates pass. |
| K12 | **Pedal approval as a standalone claim; rotary dial, e-ink second screen, gaze, haptics** | Pedal survives only as an enabler *inside* Claim 4's design (continuation of listening verification; false-trigger rate) — and Claim 4's literature makes even that doubtful. Dial/e-ink/gaze/haptics: no focused Mission can be written (no measured bottleneck they relieve); e-ink is absorbed into Claim 2 as a display variant. Exploration shelf, not claims. |
| K13 | **"Nobody…" competitive absolutes** | ScanScore's Scan Assistant does fix-first triage; Soundslice elicits clarification instead of deciding silently; PhotoScore does scan-over-output compare. The defensible sentence is checkable and narrow: "No incumbent in our 2026-12-11 survey publishes a deterministic, exportable QA report with a decision log, or a measured fidelity figure against a public gold set." |

---

## 5. Standing constraints on all future claims

1. Novelty attaches to controlled measurements in this domain, never to
   mechanisms. Cite the mechanism's owner (Admiralty/GRADE, QBC, Hajič,
   PSW 2000, satisfaction of search) before a reviewer does it for us.
2. Every Evaluation measures exactly what its Mission claims, with the
   named baseline, a falsifiable prediction (direction or interaction),
   and the harm/co-primary endpoints the skeptic demanded.
3. Corpora are real multi-engine outputs; prevalence is manipulated;
   seeded-synthetic corpora are not evidence about OMR review.
4. Numbers from EXP-001 are a labelled pilot. Product numbers are
   internal targets until the E07 gold set and the end-to-end time
   study exist.
5. Audio is a plausibility cue, never source evidence — in papers and
   in UI copy.
6. Wording: §3's MAY-SAY discipline; persona: §3's three-row discipline.
