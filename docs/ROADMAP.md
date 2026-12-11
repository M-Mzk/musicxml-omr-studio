# ROADMAP — Engineering backlog E00–E09 → this repository

Source: Engineering Dossier Ver.4.0.1, Part I §11 (workstreams) and §12
(stage gates). Phase = feature roadmap; Stage = implementation/acceptance
gate. Stage 1 deliverable = QA Baseline; Operational MVP v1 = Stages 1–4.

| ID | Deliverable | Status in this repo | Suggested milestone / issue |
|---|---|---|---|
| E00 | Read-only inventory of existing implementation, tests, contract deviations | ✅ Done as the basis for this repo (dossier read; no prior code existed in this workspace — the Ver.4.0.1 package contained documents only, no program, XML, or logs) | Milestone "Stage 0/1" — close on publication |
| E01 | Secure parser, rational-event QA, fixtures, semantic diff, CLI (`python -m musicxml_qa analyze`) | ✅ **Implemented (Stage 1 subset)**: secure parsing (DOCTYPE rejected), `Fraction` time axis, measure-fill / tie / slur / duration-type / signature checks, deterministic `issues.json`, seeded fixture + 8 unit tests. Semantic diff / compare not yet included. | Milestone "Stage 1 — QA Baseline" |
| E07 | Independent reference, evaluator, gold/holdout, known-mutation tests | 🟡 Partial: seeded-mutation fixture exists (the sample). Independent human-made paper gold (8–16 bars), evaluator (exact pitch@onset F1 with Fraction), and holdout still planned. | Milestone "Evaluation" — issues: `gold-corpus`, `evaluator-f1`, `holdout-protocol` |
| E06 | Image-coordinate analysis (slur arcs, clefs, noteheads, ledger lines) | ⬜ Planned (R&D). Acceptance: endpoint-miss precision/recall on a separate holdout. | Milestone "R&D — image evidence" |
| E08 | OCR / text, dynamics, articulations, repeats | ⬜ Planned (P1). OCR alone never certifies musical symbols. | Milestone "R&D — text & notation" |
| E02 | Other OMR adapters (LEGATO, Opuscan/Soundslice, SmartScore/ScoreMaker…) | ⬜ Planned, separate branch. Same input hash / TC fixtures; cost, time, notation coverage, and external-transfer terms compared before any contract or upload. LEGATO additionally needs a GPU worker (~20 GB) and gated-model access. | Milestone "Adapters" — one issue per engine |
| E03 | Other AI executors/reviewers | ⬜ Planned, separate branch. Blind fixtures (e.g. known TC03 misjudgements) with answers withheld; environment reproducibility, cost, human time measured. | Milestone "Adapters" |
| E04 | Audiveris / MuseScore GUI computer-use | ⬜ Planned, separate verification. Same tasks as CLI; measure fix accuracy, speed, misoperations, re-export diff. | Milestone "R&D — GUI" |
| E05 | MCP / FinaleMCP / macOS real-machine operation | ⬜ Planned, separate verification. Read/write separation; Windows results do not count as macOS results. | Milestone "R&D — MCP" |
| E09 | Review UI, approval & release, Finale batch | 🟡 Partial: the static Review UI demo (`docs/`) implements the two-axis display, three boxes, keyboard workflow, and decision recording (local only). Approval-apply (Stage 3), release (Stage 4), and Finale batch remain gated and unimplemented. | Milestone "Stage 2–4" — issues: `stage2-auto-per-patch-type`, `stage3-approval-apply`, `stage4-release-gate` |

## Stage gates (locked, §12 — not relaxed by this demo)

- **Stage 1** — QA only, raw unchanged, seeded fixtures detected 100%,
  deterministic output, every finding located or explained. ← *this demo*
- **Stage 2** — per patch type: fixture/gold accuracy 100%, zero non-target
  diff, atomic apply / rollback / idempotence, explicit whitelist entry.
- **Stage 3** — zero unapproved applies, 100% stale-approval rejection,
  no hand-edited JSON.
- **Stage 4** — full Release Gate, reproducible hashes, human sign-off;
  only a movement-level release may be called Canonical.
- **Stage 5** — optional plugins only, with no false-negative regression.

Percentages above are acceptance criteria on defined tests, not a promise
about unseen scores.
