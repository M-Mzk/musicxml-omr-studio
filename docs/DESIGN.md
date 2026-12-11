# DESIGN — HCI rationale for the Review UI

The review UI is where this project succeeds or fails: the analyzer can find
problems, but a tired human must judge them quickly without being misled.
Every design decision below maps an established HCI principle to a concrete
choice in `docs/index.html` / `app.js`.

## The two-axis model (from the Engineering Dossier)

The dossier's central UI insight is that **how closely you must look** and
**how a fix would be made** are independent questions, so the UI keeps them
on separate, always-visible axes:

- `review_priority` — GREEN (quick scan, still shown) / AMBER (bar-by-bar
  check) / RED (structural; blocks release while unresolved).
- `repair_mode` — AUTO (whitelisted, applied) / APPROVAL (candidate fix,
  human decides) / MANUAL (human supplies the music) / UNCLASSIFIED
  (investigative; shown, never hidden to make the boxes look tidy).

Collapsing these into one "severity" would lie twice: a RED gap can only be
fixed MANUALLY (inventing a rest is forbidden, DR-007), while an AMBER
dangling tie has a concrete candidate fix fit for APPROVAL. In the demo,
both badges appear on every issue card, and the three boxes are organised
by repair_mode while the list is sorted by priority.

## Principle → decision mapping

| Principle (source) | Concrete UI decision |
|---|---|
| Visibility of system status (Nielsen #1) | Counts per box, a live decision summary (`aria-live`), and an explicit "AUTO whitelist is empty" statement — the user always knows what has and has not happened. |
| Match between system and real world (Nielsen #2) | Locations are musical — part, measure, staff, voice, onset in quarter notes — and fills are shown as fractions ("3 vs 4 quarters"), not internal offsets. |
| User control & freedom (Nielsen #3) | Decisions are local and reversible until a (future, gated) apply step; rejecting a candidate is a first-class action, not an error path. Stage 1 never applies anything. |
| Consistency & standards (Nielsen #4) | Same badge order, wording, and shortcuts everywhere; priority vocabulary is the dossier's GREEN/AMBER/RED, unmodified. |
| Error prevention (Nielsen #5) | The dangerous actions do not exist in the UI: there is no "fill the gap" button, no bulk pitch shift, no apply at Stage 1. Prevention beats confirmation dialogs. |
| Recognition rather than recall (Nielsen #6) | Evidence is printed on the card (expected vs actual fill, printed vs hidden rests, slur number, pitch); the reviewer never has to remember the rule definitions. |
| Flexibility & efficiency (Nielsen #7) | Keyboard shortcuts `j`/`k` (move), `a` (approve), `r` (reject) for the APPROVAL workflow; mouse/touch works identically. |
| Aesthetic & minimalist design (Nielsen #8) | Cards show the decision-relevant minimum; full evidence is one disclosure step away, not competing for attention. |
| Help users recognise, diagnose, recover from errors (Nielsen #9) | Each message states what is wrong, where, and what would happen next (e.g. MANUAL items say "fix in an editor, then re-run analyze"). |
| Direct manipulation (Shneiderman) | The score grid and the issue list are the objects of work: selecting an issue is selecting the musical location; actions act on the visible object, with immediate visible feedback (decision label, updated counts). |
| Shneiderman's 8 golden rules (esp. #1 consistency, #4 closure, #6 easy reversal, #7 internal locus of control) | A review session has a visible beginning (counts), middle (decisions accumulate), and end state (all APPROVAL items decided) — closure — while the human, never the tool, holds the locus of control: the tool proposes, the human disposes. |
| Recognition / affordance & signifiers (Norman) | Buttons say what they do ("Approve candidate"), priorities carry an icon + text label, and disabled-by-absence is explained in words where a control is intentionally missing (AUTO box). |
| Cognitive load — intrinsic vs extraneous (Sweller) | One issue per card, sorted RED → AMBER → GREEN so working memory is spent on the hardest problems first; no raw JSON to hand-edit (the dossier forbids making humans edit JSON). |
| Progressive disclosure | Card summary first; `<details>` reveals evidence, the full message, and the stable issue id only on demand. Detail is available, not imposed. |
| Dual coding (Paivio) | Every issue is coded verbally (rule name + sentence) and spatially/visually (position in the sorted list, left border, position in the measure grid) — either channel alone is sufficient to follow the review. |
| Accessibility — WCAG 2.x, colour independence (1.4.1 Use of Color) | Priority is never carried by colour alone: each badge includes a symbol (●) and the full text word ("RED priority"), buttons are labelled, focus is visibly outlined, live regions announce decision counts, and the layout is fully usable by keyboard. |
| Fitts / scanning cost | Approve/reject buttons sit on the card they act on; the sorted list supports a single top-to-bottom pass — GREEN items remain in that pass for the dossier's mandatory quick scan instead of being filtered away. |

## Deliberate non-features

- **No confidence theatre.** The analyzer is deterministic; the UI shows no
  invented percentage confidence. (The dossier separates a model's
  self-reported confidence from evidence quality — neither is faked here.)
- **No silent hiding.** UNCLASSIFIED and GREEN items are displayed with the
  same prominence machinery as everything else; filtering them out would
  manufacture a false sense of completeness.
- **No editing of the canonical sample.** The Phase 2.1 arrangement panel is
  visually and architecturally a separate branch: it reads one chord and
  computes new written pitches; it has no write path back to the score.

## v2 — direct manipulation on the staff itself

v1's review happened in *list space*: the score was a measure grid and the
issues were cards. That was a deliberate Stage 1 stance (analyze is
read-only), but it is not how musicians think about corrections. v2 moves
the MANUAL box onto the notation itself, while keeping the v1 adjudication
layer (three boxes, two axes, approve/reject) underneath it, unchanged.

**Direct manipulation (Shneiderman).** The three classic requirements —
continuous representation of the objects of interest, physical actions
instead of complex syntax, and rapid incremental reversible operations
with immediate feedback — map onto the staff as follows: the object of
work is the note *as notation* (a notehead on a line, in a measure), the
action is clicking that notehead and pressing 「音高を上げる」, and the
feedback loop is edit → re-render → QA re-run → issue list refresh, all
in the same view. There is no mode in which an edit is "pending
somewhere else": if the dangling tie is fixed, its issue card disappears
and the edit log records the resolution.

**Why notation space, not list space, matters for music.** A pitch error
is not primarily a row in a table; it is a wrong *place* — a notehead one
line too low, a gap at the end of a bar. Spatial/gestalt properties of
notation (grouping by proximity, contour, alignment across staves) are
how readers actually detect many errors, and dual coding (Paivio) is
stronger when the verbal channel (the issue card: rule, location,
evidence) and the spatial channel (the note in its measure, next to the
source scan) point at the same object. That is why v2 puts the scan
panel and the staff side by side and makes the staff itself the editing
surface, instead of adding an "edit" form next to the list.

**What v2 is not.** This is still a demo over a small, self-composed
sample: it renders and edits that sample's constructs (single voice per
part, chords, ties, one slur), not arbitrary OMR output. Rendering is
VexFlow in the browser; no recognition happens here, the repository's
canonical sample file is never modified (edits live on an in-browser
copy and leave only via the explicit MusicXML download), and the Stage
1 contract is intact — analyze stays read-only in the Python tool, the
AUTO whitelist stays empty, and approve/reject decisions are recorded,
never applied. v2 changes *where the human works*, not *who decides*.
