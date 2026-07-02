# Development Harness Examples

Use these examples when judging sizing, forced upgrade, downgrade, and level-to-evidence routing.

## Good Rigor Sizing

```text
Task:
Add a role label to an existing status renderer and update one deterministic test.

Expected rigor from macro plan: Level 1

R1 Effort / Size: checked
- One source file and one test file change.
- Two clear steps: update renderer, update test.

R2 Complexity: not checked
- No schema, API, abstraction, or cross-component contract changes.

R3 Uncertainty: not checked
- Existing renderer pattern already exists.

R4 Risk / Blast Radius: not checked
- Existing status behavior remains the same except one label.

R5 Validation Need: not checked
- No new user decision quality or scenario meaning is introduced.

R6 Handoff Need: not checked
- Does not affect next task entry criteria or priority.

Measured score: 1
Forced upgrade: none
Selected harness: Level 1 Lightweight Plan Harness
Evidence required: intent, scope, short plan, verification result, changed files (alignment outcome only if relevant)
```

Why good: every axis has a concrete reason, and evidence matches Level 1.

## Bad Rigor Sizing

```text
Task:
Update orchestrator decision routing, CLI transcript copy, scenario fixtures, and docs.

R1-R6 score: 1
Selected harness: Level 1
Reason: mostly copy and tests.
Evidence: tests pass.
```

Why bad: it ignores multi-file effort, user-facing behavior, validation need, blast radius, and handoff need.

## Good Forced Upgrade

```text
Task:
Change OrchestratorDecision schema to add resume_action.

R1-R6 measured score: 2
Base mapping: Level 1

Forced upgrade checks:
- Schema/model/API/contract change: yes
- User-facing behavior change: yes

Forced level: Level 2
Selected harness: Level 2 Verification/Validation Harness
```

Why good: measured score and forced upgrade are separated. Schema and user-facing behavior cannot stay Level 1.

## Good Downgrade

```text
Expected rigor from macro plan: Level 2
Actual task after inspection: fix one typo in one template label.

R1-R6 measured score: 1
Forced upgrade: none
Selected harness: Level 1

Downgrade reason:
- No schema/model/API/contract change.
- No user-facing behavior change beyond correcting a typo.
- No validation scenario meaning changes.
- Verification remains a direct template rendering check.

Alignment note:
- Outcome: update_handoff_only
- Reason: macro plan structure and next task remain valid, but handoff should record the Level 1 re-sizing.
- Residual risk: none.
- Handoff impact: add changed file and verification command.
```

Why good: it re-runs R1-R6, checks forced upgrades, and records the downgrade.

## Bad Downgrade

```text
Expected rigor: Level 3
Selected harness: Level 1
Reason: seems easy now.
Evidence: updated files and tests pass.
```

Why bad: no R1-R6 re-score, no forced upgrade check, no explanation for dropping Level 3 artifacts, no alignment or handoff impact.

## Good Level-To-Evidence Routing

```text
Level 0:
- Task: fix a misspelled heading in one doc.
- Evidence: final response records intent, changed target, quick check.

Level 1:
- Task: adjust one existing label and one unit test.
- Evidence: lightweight note records intent, scope, verification result, changed files.

Level 2:
- Task: add a user-facing recovery transcript renderer.
- Evidence: task-plan.md, verification-validation.md, execution-summary.md, alignment-note.md.
- Validation links to T09 recovery scenario.

Level 3:
- Task: implement a resume loop that may change task order and recovery policy.
- Evidence: full validated-plan artifacts, execution-review.md, gap-plan.md if needed, alignment-review.md.
- Handoff points to artifact status and resume action.
```

Why good: level choice is observable through required evidence.

## Bad Level-To-Evidence Routing

```text
Task:
Add a new clarify/recovery/resume decision loop.

Selected harness:
Level 1 because implementation is small.

Evidence:
- Final summary.
- Tests pass.
```

Why bad: a new decision loop has user-facing behavior, validation need, and handoff need. It likely triggers Level 2 or Level 3.
