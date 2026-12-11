# SKEPTIC MEMO — Research Round 2

*Devil's-advocate attack on Round-2 candidate material (C-A…C-G), under the
Round-1 standing rules (`RESEARCH_CLAIMS.md` §5): novelty attaches to
controlled measurements, never mechanisms; every claim needs a named
baseline, a falsifiable prediction (direction/interaction), and harm /
co-primary endpoints; corpora are real engine outputs (Just et al., FSE
2014); EXP-001 is a labelled 8-bar pilot only; audio is a plausibility cue,
never source evidence; K1–K13 stay dead without genuinely new evidence.*

*Verdicts: **KILL** = do not carry forward in any form. **WOUND** = the
stated form dies; a narrowed form survives, specified below. **SURVIVES** =
carries forward as stated. Summary: no candidate survives as stated.
C-A WOUND · C-B WOUND · C-C WOUND · C-D WOUND · C-E KILL (as a claim;
absorbed into Claim 4) · C-F WOUND · C-G WOUND (Claim 2's framing, not
Claim 2). Citation spot-checks in §8 — one track gloss is materially
overstated (Thomae), one is minorly wrong (de Reuse), the rest checked out.*

---

## C-A. PLAUSIBLE — internal-model plausibility scorer + MaxSAT repair proposer (Track 3 §5)

**Verdict: WOUND.** The architecture is fine as engineering. As a research
claim it survives only as a *harm-bounded detection measurement on real
engine outputs*. The evaluation centrepiece as designed — the injected
coherent-misread benchmark — is demoted to a regression suite.

**Strongest single objection — the centrepiece benchmark grades the
student with the teacher's own answer key.** Track 3 §5 specifies that
(a) the proposer's candidate generation uses "edit templates mined from
real OMR confusions (dot deletion/addition, duration halving/doubling…)",
(b) training pairs are created by "apply[ing] the mined OMR confusion
templates to clean scores", and (c) the canonical evaluation *injects the
same class* (dot-flattening, figure regularisation) into held-out scores.
Holding out *works* (Op.18) does not fix holding-in the *template family*:
recall on the injected set measures template coverage, not coherent-misread
detection. This is the seeded-corpus problem in its exact Just et al. form —
the mutants are the experimenter's model of the fault, and here the model
under test was literally built from that model. Worse, the "mined from real
OMR confusions" premise is asserted, not evidenced: Track 3 cites no
published confusion matrix, no mined template set, no counts. The one real
coherent misread anyone has actually observed is EXP-001 — one excerpt,
one engine (homr), one figure type, 8 bars (K9: a labelled pilot). We do
not know the *prevalence* of coherent misreads in real multi-engine output,
which classes they take beyond dot-flattening, or whether they matter at
all next to incoherent errors. Building an evaluation centrepiece on an
unmeasured error class whose only specimen is the pilot is inverted
sequencing: Claim 1's profile on real outputs must first show coherent
misreads exist at non-trivial rates. If they are 0.5% of errors, PLAUSIBLE
is a solution touring for a problem.

**Novelty audit (Round-1 rule 1).** Every layer is conceded prior art, and
Track 3 is honest about it — so the claim must not be allowed to drift
back into mechanism language ("a calibrated viewpoint-ensemble scorer with
a solver gate" is a description of ASR rescoring + GER, transplanted):
IDyOM/viewpoints = Conklin & Pearce; masked resampling = DeepBach/Coconet;
LM rescoring with over-correction gated by confidence = the GER literature
Track 3 §2.4 itself summarises; MaxSAT repair = program repair. The
*detector* half is additionally pre-empted in-domain: de Reuse & Fujinaga
(ISMIR 2022, Track 1 §1.4) already trained a learned "musically unlikely"
flagger on OMR output. PLAUSIBLE's detector is de Reuse with better
features and a short-term model. That is fine — if the claim is the
measurement.

**The Urtext problem sinks the product form, and the harm endpoint is
mis-specified.** Track 3 §6 risk 1 concedes the model is a normaliser and
risk 5 concedes ΔScore thresholds tuned on synthetic corruptions "may not
transfer" — i.e. the auto-propose threshold, the only product-relevant
operating point, is calibrated on the invalid corpus. But the deeper miss:
Track 3's harm test (§5, item 3) measures *machine* harm (proposals on
clean scores). In this product a proposal is not applied — it is *shown to
a reviewer*, and the Round-1 evidence base (Bansal et al.; Kim et al. CHI
2025, Track 1 §2.1) says fluent, explained suggestions raise acceptance
regardless of correctness. A PLAUSIBLE proposal in the queue is an
anchoring device aimed at exactly the passages where the reviewer has no
independent signal (that is why the model flagged them). The harm endpoint
must therefore be **reviewer false-acceptance of PLAUSIBLE proposals**,
measured in a Claim 2/3-style arm — not proposal rate on clean scores.
Until that is measured, PLAUSIBLE proposals for A7-class passages are
Claim 3's harm cell wearing a solver certificate. Note also K11: TADR
produced 0 applicable changes on the real excerpt; a repair proposer —
however gated — is Stage-2 research, and any product copy implying repair
efficacy is out of bounds until per-patch-type gates pass on real outputs.

**What survives (narrowed form).** A measurement, stated as: *on real
multi-engine outputs (OLiMPiC gold pairs; de Reuse-style alignment-derived
labels from real corrections), a scorer with a within-piece short-term
model detects coherent misreads at higher recall than (i) long-term-only
IDyOM and (ii) an unconstrained deep-LM corrector, at a false-proposal
rate on gold-clean passages below a pre-registered bound — with the
no-short-term-model ablation as the headline falsifiable prediction
(Track 3 §5's own ablation list is the best thing in the proposal; promote
it from item 5 to the claim).* The injected benchmark survives as an
engineering regression suite (it is a fine unit test — EXP-001 must never
regress) and as a *training* aid, never as evidence. Template families used
in training must be disjoint from any injected evaluation families if the
injected set is reported at all.

**Evidence that would change the verdict.** (1) Claim 1's real-output
profile showing coherent misreads are a material share (say ≥5%) of
residual errors in ≥2 engines; (2) a published/mined confusion-template set
with counts from real engine pairs, so injection is distributionally
anchored; (3) detection results on real pairs (not injections) beating the
two baselines above. Any one of (1)+(3) upgrades this to SURVIVES as a
Claim-1-dependent study.

---

## C-B. Expert taxonomy as a research claim (Track 2 §5)

**Verdict: WOUND.** As stated — "an engraving-derived error taxonomy
changes what a detection-profile study should measure" — this is a
codebook auditioning as a contribution. It survives as Claim 1's *coding
instrument*, and earns claim status only by passing three measurements
nobody has run yet.

**Strongest single objection — a taxonomy is a claim only if it does
measurable work, and this one currently does none that is demonstrated.**
Three tests, all standard, all unmet: (i) **Reliability** — can two
independent coders assign the same real error to the same category?
No kappa is reported or planned; several categories are defined so as to
guarantee disagreement (A7 "plausible-but-wrong note" is not a category
parallel to A1/A2 — it is the *stealth property* of an A1/A2 instance;
the same wrong note is A1 in one row and A7 in another, so the scheme is
not mutually exclusive and cell counts in a detection profile will be
coder-dependent). (ii) **Coverage** — applied to a real multi-engine
corpus, what fraction of observed errors land in a named cell vs. spill
into "other"? Untested. (iii) **Incremental prediction** — do the
categories predict detection rate or correction cost *beyond* the
existing OMR-NED category breakdown (Track 1 §3.3), which the field
already has? If the taxonomy merely renames OMR-NED's cells in
engraver's vocabulary, it is a translation, not a contribution.
Additional internal damage: the F-class (F1–F3) are not error types at
all — they are workflow/provenance states of *our system*; mixing them
into an OMR error taxonomy conflates the object level with the process
level, and A6 (courtesy-accidental absence) is, by Track 2's own §3.4, a
house-style *disagreement* among authorities — coding it as an "error"
in a detection profile manufactures false gold. (Also, housekeeping
that matters because this panel counts things: the candidate describes
"21 categories"; the table in Track 2 §5 contains **29** rows —
A1–A8, B1–B5, C1–C5, D1–D5, E1–E3, F1–F3. If we cannot count our own
taxonomy, a reviewer's first move writes itself.)

**On the two flagship examples.** *Parallel-passage inconsistency (C3)
as a new deterministic QA check:* computable, yes; new, no claim until
its precision is measured — varied repetition is a compositional *norm*
(sequences, varied reprises, first/second endings, ossias), so a naive
pattern-diff will flag compositional intent at a rate that could make it
a net attention tax; and Henle's proofreaders catching parallel-passage
differences is evidence about *human intelligent reading*, not about a
deterministic checker's precision. *Silent omissions (C1) and
plausible-but-wrong notes (A7) as worst-detected classes:* this is
probably true and is *already* Round-1 doctrine — it follows from
Track 2 §3.2/§4's word-error analogy (Burgoyne et al.) and is the stated
risk on P3. The taxonomy does not add evidence for it; Claim 1 measures
it. A taxonomy cannot "predict" what it was built by rearranging.

**What survives (narrowed form).** The taxonomy as the coding scheme for
Claim 1, published *with* its validation: inter-coder kappa per category
(with A7 re-specified as a cross-cutting attribute, not a row; F-class
moved to the workflow spec where it belongs; A6 coded as house-style
note, never gold error), coverage on the real corpus, and a registered
prediction that category membership explains detection-rate variance
beyond OMR-NED categories. C3 survives separately as a candidate QA rule
whose claim is a precision/recall measurement on real outputs — nothing
more. In that form the taxonomy is genuinely useful: it is the first
coding scheme for OMR review derived from the professional tradition
rather than from engine internals, and *that* provenance is worth one
paragraph, not a claim.

**Evidence that would change the verdict.** Kappa ≥ ~0.7 on the major
classes from independent coders on real errors; coverage ≥95% without an
"other" bucket; and a demonstrated detection-rate or cost interaction
(e.g. taxonomy class predicts human miss rate where OMR-NED class does
not). Then it is a measurement instrument paper (TENOR/MEC-shaped), and
I will sign it.

---

## C-C. Henle-style typed multi-pass protocol as review protocol (Track 2 §2.2, §6 R2)

**Verdict: WOUND.** As stated ("multi-pass proofreading as a review
protocol vs single-pass review") it is the unfalsifiable "more review =
better" — of course six passes by several external professionals beat one
pass; Henle is what unlimited budget looks like. It survives only as an
*equal-time, pass-type × error-class interaction* claim, and even then it
is on probation for cost realism.

**Strongest single objection — the comparison as framed confounds dose
with kind, and the source protocol's active ingredients are the ones we
cannot afford.** Henle's system (Track 2 §2.2) is not "passes"; it is
*independent external proofreaders* + *a named editor adjudicating* +
*separate budgets for score and parts* + *a play-through by musicians*.
Strip those to fit a product and you have kept the word "pass" and lost
the mechanism. The independence ingredient is doing heavy lifting in the
tradition (MOLA's clause is a *prohibition on self-proofreading*, Track 2
§2.3), and Track 2's own analogy section (§4) reports the lab version of
that effect is *fragile* — Burgoyne et al. 2022 failed to replicate a
robust self-generation effect. So the protocol claim cannot borrow
strength from either direction without measurement: the practice is
strong but its mechanism is unisolated, and the lab effect is weak.
Meanwhile the persona discipline (RESEARCH_CLAIMS §3) forbids the quiet
borrow: Henle's proofreaders are publisher-side professionals; our
discovery persona is a lone ensemble librarian working weekend hours,
and our study population is recruited expert reviewers. A protocol whose
minimum viable form is "Pass 1–4, plus Pass 1–2 again for parts"
(Track 2 R2) collides head-on with P2's internal time targets (≤8/≤20
min per page, end-to-end) — nobody has shown the arithmetic in which
both survive. If the protocol only fits the buyer persona
(copyist/publisher), say so and scope it there; do not let Henle's
prestige launder it into the librarian's workflow.

**What survives (narrowed form).** A falsifiable interaction, at *equal
total review time*: typed-pass allocation (collation pass → markings
pass → intelligent-reading pass) vs. the same minutes of unstructured
re-review, predicting a *crossover* — the markings pass raises detection
of C-class omissions (Track 2 taxonomy) relative to a second collation
pass, the intelligent-reading pass raises C3/A7-class detection, and
neither helps B1-class errors (already QA-caught) — with total time and
residual error rate as co-primaries, and a registered null region: if
typed allocation wins uniformly across classes, the "typing" story is
dead and it was just structured attention (publishable, but a different
paper). The play-through pass is *not* part of this claim — it belongs
to Claim 4's modality design, where Nápoles et al. already complicate it
(Henle's play-through is performed by musicians who are not the
proofreader; Claim 4's self-playing condition is the reviewer playing —
do not cite Henle as support for the latter). Independence (reviewer ≠
producer, Track 2 R1) survives unconditionally — as a *product/workflow
rule* borrowed from MOLA, i.e. a design requirement, not a research
claim.

**Evidence that would change the verdict.** The equal-time interaction
study above, run on Claim 1's real-output corpus, showing the predicted
crossover; plus a costing showing the protocol fits at least one
persona's real budget (e.g. passes scoped to flagged systems only, with
the scoping itself measured). Absent the equal-time control, no result
in this space will be believed — including by us.

---

## C-D. Persistent reference display — fixed co-visibility vs toggle/scroll (Track 4 #1)

**Verdict: WOUND.** Not killed by Krupinski — but not supported by her
either, for the contrast actually claimed. What survives is an
*efficiency* claim with accuracy as a non-inferiority co-primary. The
accuracy/missed-error claim in Track 4's Mission (§5, prediction (b))
is the part that dies.

**Strongest single objection — the load-bearing study does not test the
claimed contrast, and its actual result caps the plausible effect at
"faster, same accuracy".** Spot-checked against the primary source
(Krupinski 2017, *J Digit Imaging* 30:144–147; PMC5359202): 6
mammographers, 60 cases, single 8 MP vs dual 5 MP — viewing time 62.04
vs 68.99 s (p = .0002), fixations 134.47 vs 154.29, between-image scans
6.83 vs 8.22, **diagnostic accuracy not significantly different**
(ROC Az 0.823 vs 0.849, p = .089 — numerically favouring the *dual*
displays). Both of Krupinski's conditions had both images *co-visible*;
the manipulated variable was the bezel/split, not co-visibility vs
toggle. So: (1) the claim "co-visible beats toggle" has, from this
source, *no* direct evidence — a good toggle on one seamless surface is
closer to her winning condition than a bezel-split dual setup is;
(2) where display configuration was manipulated, the accuracy effect
was null and the time effect ~10% — the honest prior for our study is
an efficiency effect, and powering a *miss-rate* claim on this base is
fantasy with our recruitable N. Track 4's Mission prediction (b) —
fewer missed errors, "especially second errors in a system" — welds the
display claim to satisfaction-of-search, but nothing cited connects
layout to SOS; SOS is a within-search termination phenomenon
(Track 4 §1.1 itself concludes "no device relieves this" and files it
under software/protocol). Importing SOS into the display Mission is
exactly the smuggling Track 4 warns against elsewhere. The remaining
supports are transfers: Delgado et al.'s g = −0.21 is *reading
comprehension of text*, expository prose under time pressure — a
plausible analogy for comparison work, labelled as such, not evidence
about notation collation; the translator switching costs (Teich et al.)
are observational workplace data. And Track 4 §7 concedes the terminal
point itself: the active ingredient is a *layout guarantee in
software*; calling it a device claim inflates a UI-design decision into
hardware novelty, against Round-1 rule 1.

**What survives (narrowed form).** "Fixed co-visible layout (source
system + transcription, paged, fixed positions, single surface) vs
toggle/scroll reference, at fixed software and fixed engine output:
primary endpoints = artefact switches per corrected error, time per
corrected error, NASA-TLX; accuracy (per-class detection, incl.
second-error-in-system rate) as a pre-registered *non-inferiority*
co-primary with an explicit margin." If accuracy superiority shows up,
it is a bonus finding to be replicated before it is claimed. Ship the
layout because it is cheap and the efficiency prior is decent — do not
ship the claim that it catches more errors.

**Evidence that would change the verdict.** Any controlled study — ours
or another domain's — in which co-visibility vs toggle/scroll (not
bezel vs no-bezel) moves *detection accuracy* on a comparison task at
adequate power. Eye-tracking showing toggle users lose their place
(re-acquisition fixations on the transcription after each switch) would
upgrade the mechanism story from analogy to evidence.

---

## C-E. Pedal transport in the listening loop (Track 4 #2)

**Verdict: KILL as a standalone claim. Reaffirm K12.** It survives
exactly where Round 1 left it: as a *condition variant inside Claim 4*,
reported as a secondary outcome. Track 4's own evidence audit is the
executioner — read its §2.3 and §4 honestly and there is nothing left
to deliberate.

**Strongest single objection — there is no measured bottleneck the
pedal relieves, and Track 4 says so three times.** (i) The transcription-
pedal tradition, the closest practice analogue, has *no* independent
study of pedal vs keyboard shortcuts (Yap review, quoted in Track 4
§2.3); every percentage in circulation is vendor lore, which Track 4
itself marks UNVERIFIED/rejected. (ii) The one controlled pedal study
(Marky et al. 2021) is about *page turning while playing piano*, n = 10,
adjunct venue — a different task (the hands are on a keyboard
instrument; that is the genuine hands-busy case, Track 4 §3.3), and its
transfer to desk verification is precisely what may not be assumed.
(iii) Nápoles et al. cut against comfort: the listening condition's
advantage is attentional, and whether a foot motor task stays on the
"listening" side of the line is, in Track 4's own words, "a testable
claim, not an established one". A claim whose own track rates it
Strength B on the back of an n = 10 adjunct paper about a different
task does not clear the Round-1 bar; it *is* the Round-1 kill reason
("ergonomic accessory in search of a study") with better footnotes.
The surgical-microscope evidence (Track 4 §1.4) is irrelevant by its
own framing: surgeons' hands hold instruments and cannot leave the
field; a desk reviewer's hands are free, and the keyboard transport
key is one keystroke — the "bottleneck" is a gaze shift that has never
been measured in this task.

**If it is studied anyway (inside Claim 4), the honest design is:**
listening arm split by transport (pedal vs keyboard), primary endpoint
= planted pitch/rhythm error detection rate in the listening condition
(the Claim 4 endpoint family), secondaries = false-trigger rate,
NASA-TLX, gaze-off-score time if eye-tracking is already running.
Pre-register it as secondary so a null costs nothing and a positive is
a footnote with data. Do not power a separate study for it: expert
participants are this programme's scarcest resource (Round-1
feasibility wound; Cavez n = 9 is the cautionary tale), and spending
them on a transport accessory while Claims 1–3 are unpowered would be
malpractice against our own sequencing.

**Evidence that would change the verdict.** Pilot eye-tracking from
Claim 4 showing keyboard/mouse transport measurably breaks the
listening condition (gaze leaves the score, detection drops vs
hands-free listening) — i.e. a *measured* bottleneck first, device
second, per this track's own stated method. Then the pedal becomes the
named relief for a demonstrated cost and I will re-open K12 myself.

---

## C-F. Building E07 on OSSQ-OMR + reporting MCR (Track 1 §6)

**Verdict: WOUND.** Adopt both — with handcuffs. OSSQ-OMR as a *docking
subset* of E07, MCR as a *secondary reported metric*. Either one as a
foundation is a hostage situation.

**Strongest single objection — MCR is an author-validated metric whose
validation does not meet the standard this panel applies to everyone
else.** Spot-checked (ISMIR 2026 programme page, poster_520): MCR's
human validation is **46 samples** of *estimated* correction effort —
estimates, not measured corrections; compare Hajič et al.'s 1,000+
human cost-to-correct judgements, the corpus Round 1 already treats as
the field's ground truth. The metric's authors simultaneously hold the
paper's SOTA claim *on that metric* (their model: 6.38% MCR on SMB vs
the prior SOTA's 35.92%) — the circularity is not my invention; it is
on the public review record on the programme page itself, where
reviewers raise the self-metric concern, question the canonical event
representation's limits, and the paper lands at "weak accept" from at
least one reviewer, with post-review additions (§3.3: which notational
elements MCR scores *and which it ignores*; §4.3: MCR used post hoc
only) patching exactly the holes a skeptic would name. That last point
is load-bearing for us: a metric that *ignores* some notational elements
cannot be the primary endpoint for a programme whose taxonomy (C-B)
cares precisely about easily-ignored elements (articulations, dots,
courtesy accidentals). If E07's headline number is MCR, our evaluation
is blind in the same places MCR is, and non-comparable with everything
we published before the adoption. Track 1 §6.1's actual recommendation
— report MCR *alongside* TEDn + OMR-NED + strict note F1, canonicalisation
pinned — is correct and is the narrowed form; the candidate's phrasing
("reporting MCR") must not be allowed to drift into "scored by MCR".

**On OSSQ-OMR:** the citation is clean (spot-check §8) and the resource
is real — but two structural cautions. (1) *Genre capture:* OSSQ-OMR is
string quartets only. E07's spec (≥3 works per repertoire class, ≥2
editions) is broader; an E07 "built on" OSSQ-OMR quietly redefines the
programme's repertoire to the one genre with a benchmark — the tail
wagging the corpus. (2) *Circularity for our incumbent engine:* OSSQ-OMR
is built on OpenScore String Quartets, and Track 3 §3 flags OpenScore
corpora as homr's training data ("beware leakage into homr eval").
Evaluating homr-derived review corpora against a gold set drawn from
homr's training distribution inflates everything downstream, including
Claim 1's profile. Hold out at the *work* level and disclose homr's
training overlap per excerpt, or Claim 1's numbers carry an asterisk
forever. What OSSQ-OMR genuinely buys: aligned scans, per-staff splits,
three encodings, external comparability — worth having, as a subset.

**What survives (narrowed form).** Track 1 §6 items 1–3 verbatim, plus:
primary endpoints remain the cost-to-correct family (Hajič) and strict
note F1 with published canonicalisation; MCR reported secondarily with
tool/version pinned, and any MCR-vs-our-metrics divergence *reported*,
not resolved silently; E07 = OSSQ-OMR subset + SMB-overlap subset +
our own multi-class excerpts, with per-excerpt engine-training-overlap
disclosure.

**Evidence that would change the verdict.** Independent replication of
MCR against *measured* (not estimated) correction time, on systems
whose authors did not propose the metric, with the ignored-elements
list shown not to cover any class our taxonomy treats as primary.
Then MCR can be promoted. Until then it is a 2026 preprint-grade metric
with 46 estimated samples, and we cite it the way we would want to be
cited.

---

## C-G. Thomae et al. ISMIR 2022 vs Round-1 Claim 2 (Track 1 §1.2, §5.1)

**Verdict: WOUND — to Claim 2's framing, and also to Track 1's gloss of
Thomae.** Claim 2 survives; its centre of mass moves. But Track 1
overstates the study it is (correctly) afraid of, and the correction
matters because it changes what the control arm has to be.

**What the spot-check found (primary source read in full this round).**
Thomae, Cumming & Fujinaga (ISMIR 2022, pp. 501–508) is real, and its
abstract does say marking illegal dissonances made correction "more
efficient by reducing the time taken and improving the accuracy". The
*study underneath the abstract* is: **one experimenter** — a Bachelor of
Music student — correcting pieces in two datasets (DF vs NDF) composed
of *different pieces* (no counterbalancing of the same material across
conditions), times **self-reported** per piece, and "accuracy" adjudicated
against CPDL transcriptions which the authors themselves state "cannot
be considered ground truth", with discrepancies resolved by a rule that
*favoured the reading that removed true illegal-dissonance labels* —
i.e. the accuracy criterion is partly defined by agreement with the tool
being evaluated. The headline time result (12.4 → 6.8 min) improves to
"almost a third" only after post-hoc removal of a 30-minute outlier
piece. The authors are honest about scale ("although this experiment
was small"); Track 1's gloss — "a controlled comparison", "the closest
existing study", display-with-flags as "the known-good baseline" — is
stronger than the paper. There is a second mismatch Track 1 underplays:
Thomae's task is open-ended *editorial correction of voice alignment and
scribal errors in mensural notation*, with flags labelling dissonances
*in the score*; it is not patch approval, not CWMN, not OMR-error-first
(the OMR-error catches were a side benefit), and it has no
false-acceptance endpoint, no prevalence manipulation, no gate. Calling
its condition "our display arm, established" is an analogy — a good one,
but an analogy.

**What survives of "verification gating" — nearly all of it, relocated.**
Thomae, even at full strength, tests *flag display vs no flag display*.
Claim 2's independent variable is *display vs forced verification act
against the source crop*, with false acceptance as co-primary. Nothing
in Thomae touches the gate, the crop, or false acceptance; Kim et al.
CHI 2025 (Track 1 §2.1) independently motivates the gate (displayed
sources mostly never opened). So the narrowed Claim 2 framing is:
"flag display helps correction (Thomae et al. 2022, n = 1 case study,
mensural repertoire — cited at its true strength); whether *gating* on
checkable source evidence beats display on false acceptance is
untested." The display arm of Claim 2's design should be *modelled on*
Thomae-style in-score flagging (that much of Track 1 §6.5 stands), and
P2 may cite Thomae as prior evidence that flagging can help — with the
n = 1 attached, in print, every time. One more thing Thomae gives us,
which Track 1 missed: it is in-domain evidence for Claim 3's *harm*
cell and for Track 2's house-style parameterisation — the Dissonance
Filter's false positives and its failure on the one 18th-century mass
(the experimenter burned 30 minutes chasing *legal* dissonances the
filter called illegal) are precisely a RULE-PROOF-style authority label
misleading a reviewer whose style model differs from the tool's. Cite
it there; it is worth more to Claim 3 than to Claim 2.

**Evidence that would change the verdict.** A multi-editor,
counterbalanced replication of the DF/NDF comparison (same pieces both
conditions, measured times, independent gold) showing the time/accuracy
effect at inferential strength. That would harden display-with-flags
into a genuinely established control, squeeze Claim 2's contribution to
the gate alone (where, I note, it comfortably lives), and force P2's
baseline section to treat flagging gains as the number to beat rather
than a suggestive precedent.

---

## 8. Citation spot-checks (this round, primary sources)

| Source | Status |
|---|---|
| **Thomae et al., ISMIR 2022** (Track 1 §1.2) | Bibliographically exact; abstract claims as quoted. **Evidentiary gloss overstated** — n = 1 experimenter, non-counterbalanced pieces, self-reported times, CPDL-not-ground-truth accuracy with a tool-agreeing adjudication rule, post-hoc outlier removal. Downgrade every downstream use to "small case study". See C-G. |
| **Hornbogen & Valentin, MCR, ISMIR 2026** (Track 1 §3.2) | Verified: title, authors, venue, 46-sample human study, measure-level note-localised scoring — all as Track 1 reports, including the self-metric concern. Track 1 *omits* that programme-page reviews include a "weak accept" and that post-review §3.3 lists notational elements MCR ignores — both material to C-F. |
| **Kim et al., OSSQ-OMR, ISMIR 2026** (Track 1 §3.5) | **Verified, not mis-cited** — flagged here because arXiv:2608.10978 *looks* future-dated; it is real (submitted 11 Aug 2026), and every number in Track 1 (24,544 systems / 98,172 staves / 116 scores; OMR-NED 3.6% synthetic, 5.9% scanned; ~2.6× LSTM-vs-Transformer degradation) matches the abstract exactly. |
| **Krupinski 2017** (Track 4 §1.1) | Verified to the decimal (62.04 vs 68.99 s; 134.47 vs 154.29 fixations; 6.83 vs 8.22 scans; Az 0.823 vs 0.849, p = .089 ns). Track 4's *reporting* is accurate; its Mission's use of the result is the problem (see C-D). |
| **de Reuse & Fujinaga, ISMIR 2022** (Track 1 §1.4) | **Minor mis-gloss:** Track 1 implies training on real PhotoScore output; the abstract states real-error data was *limited* and training used "extensive data augmentation to add errors into training data in a way that mimics how OMR would modify the score". Evaluation was on real output; training was substantially synthetic-augmented. Ironic given our seeded-corpus rule — and, for C-A, a useful precedent distinction: injection for *training* a detector is field-accepted; injection as *evaluation evidence* is the contested move. Correct the gloss. |
| **Stone vs Read** (Track 2 headline) | Track 2's correction stands: *Music Notation in the Twentieth Century* is Kurt Stone (Norton, 1980); Read's 1978 book is *Modern Rhythmic Notation*. Any project text citing "Read 1978" for the former must be fixed. |
| **Kim et al., CHI 2025** (Track 1 §2.1) | Numbers (21.8% → 17.2%; 31.8%) **not independently re-verified this round**; they are load-bearing for Claim 3's harm framing and should be checked against the arXiv:2502.08554 text before the next claims revision. |
| **Hanging-protocol −31%** (Track 4 §1.1) | Secondary-source only (RAD365 summary; primary not opened) — Track 4 flags this itself. Do not let it bear weight in any claim; it currently appears in Track 4's Mission paragraph, where it should be bracketed as indicative. |

---

## 9. Cross-cutting rulings

1. **Sequencing is the real Round-2 output.** C-A, C-B, and C-C all
   try to spend evidence that only Claim 1 (run on real multi-engine
   outputs, prevalence manipulated, taxonomy-coded) can mint:
   coherent-misread prevalence (C-A), category-level detection rates
   (C-B), class-targeted pass effects (C-C). Until Claim 1 reports,
   all three stay in their narrowed forms. No new claim enters the
   ranked list ahead of it.
2. **Nothing in Round 2 resurrects a killed idea.** K11 (repair
   efficacy) is the nearest miss — PLAUSIBLE's proposer language must
   stay behind the Stage-2 gate. K12 stands (C-E). K9 stands: EXP-001
   remains a pilot; Track 3's use of it as PLAUSIBLE's "motivating
   failure" is legitimate *as motivation* and illegitimate as prevalence
   evidence — the memo's C-A ruling turns on keeping those apart.
3. **Persona discipline check.** C-C (publisher workflow) and the
   librarian's weekend hours cannot share a protocol claim; C-D's
   layout is persona-neutral and safe; C-E's pedal, if it ever ships,
   ships to the study population's workflow, not as a librarian promise.
4. **The one unqualified win in Round 2** is Track 1 §5's own ranking:
   its threats list is honest, and its §6 methodology adoptions
   (four-metric reporting, OMR-NED-mirrored categories, OSSQ/SMB
   docking, Kim et al. process measures for Claim 2) survive this
   attack intact — *as methodology*. The moment any of them is phrased
   as a finding, it re-enters this memo's jurisdiction.

*— Skeptic, Research Round 2. Verdicts are revisable on the evidence
specified per candidate, and on nothing else.*
