# Development Harness Rulebook v2 Reference

Use this reference when the skill needs full operating rules.

## Object Model

```text
Initiative -> Wave -> optional Scope -> Task -> Evidence
```

- Initiative: long-running goal containing multiple Waves.
- Wave: always present; a capability milestone with a wave goal and exit gate.
- Scope: optional; use only when a Wave has multiple independently validatable vertical slices.
- Task: executable vertical slice that can be routed to a Level 0-3 harness.
- Evidence: artifacts and command results proving Task, Scope, or Wave completion.

Lifecycle:

```text
candidate
ready
in_progress
verifying
validating
blocked
cancelled
complete
```

Transitions: enter `blocked` from any active state when an external blocker or an unresolved decision stops work; on unblock, return to the state you left. `cancelled` is terminal for abandoned or superseded tasks — record the reason in an alignment note. Lifecycle (execution phase) and the handoff template's Artifact Status (handoff readiness) are two different axes; a task carries one value on each.

## Completion

This is the canonical definition of complete; SKILL.md and templates reference it.

Complete means verification passed, validation passed, required evidence exists, required alignment exists, and handoff is updated. Weak evidence never satisfies "verification passed" — a task with only weak evidence stays `in_progress`.

## R1-R6 Sizing

Each axis has three checks. If any check applies, score that axis as 1. Total score is 0-6.

R1 Effort / Size:

```text
[ ] Multiple files, docs, or modules change.
[ ] Explaining the work needs 3+ concrete steps.
[ ] Implementation and tests/docs both change.
```

R2 Complexity:

```text
[ ] Existing abstraction, schema, API, or contract changes.
[ ] Multiple existing components are connected or composed.
[ ] Wrong implementation order creates rollback or rework cost.
```

R3 Uncertainty:

```text
[ ] Multiple viable approaches exist and the right one is unclear.
[ ] Requirement, success criteria, or user expectation is open.
[ ] Spike, exploration, or dogfood is needed before the plan stabilizes.
```

R4 Risk / Blast Radius:

```text
[ ] Existing user-facing behavior may change.
[ ] Existing tests, fixtures, docs, or downstream tasks may break.
[ ] Failure may change macro task order or scope.
```

R5 Validation Need:

```text
[ ] User-facing meaning, UX, or decision quality must be judged.
[ ] Scenario, dogfood, benchmark, or acceptance criterion is needed.
[ ] False-pass risk exists: tests can pass while the goal is wrong.
```

R6 Handoff Need:

```text
[ ] Context is long enough that the next session must restore decisions.
[ ] The result affects next task entry criteria or priority.
[ ] Missing evidence/risk records would cause rework.
```

## Level Mapping

```text
0 = Level 0 Direct Harness
1-2 = Level 1 Lightweight Plan Harness
3-4 = Level 2 Verification/Validation Harness
5-6 = Level 3 validated-plan Harness
```

Forced upgrades:

```text
any R4 or R5 check = minimum Level 2
schema/model/API/contract change = minimum Level 2
macro plan/rulebook change = minimum Level 2
user-facing behavior change = minimum Level 2
whole Wave execution = Level 3
Complex/Cynefin character = Level 3
failure may change upper plan = Level 3
```

Forced upgrades are evaluated after score mapping and override it: final level = max(score-mapped level, highest forced level). Duplicated facts (an R-axis check that is also a forced condition) are by design — the axis contributes to the score, the forced rule sets the level floor.

Operational tests for fuzzy triggers:

- Complex/Cynefin character: you cannot predict whether an approach will work without trying it — cause and effect become clear only in hindsight. If so, Level 3 and expect spikes.
- Whole Wave execution: executing all remaining tasks of a Wave in one continuous run.
- Quick check (Level 0): any command or direct observation that would surface an obvious break (build, run, render, re-read the changed output).

Boundary rule: at a boundary score (exactly 3 or exactly 5) with no R4 or R5 check set, you may select one level lower — record it as a downgrade under the rules below.

Downgrade rules:

```text
1. R1-R6 re-score supports the lower level.
2. No forced upgrade condition applies.
3. Verification, validation, and evidence gates are not weakened.
4. Downgrade reason is recorded in alignment note/review.
5. Residual risk and handoff impact are recorded.
```

Do not downgrade directly from Level 2 or Level 3 to Level 0, and downgrade at most one level per re-score. A downgrade that carries residual risk or handoff impact may not land at Level 0. "Uncertain" means any axis reason is speculative rather than evidenced — when uncertain, keep the higher level.

Upward re-sizing is not gated: if execution reveals an unchecked R2/R4/R5 axis, re-size upward immediately and adopt the higher level's evidence before continuing.

## Evidence By Level

Level 0:

```text
final response: intent, changed target, quick check
no separate artifact
missing quick check = weak evidence, not complete evidence
```

Level 1 (canonical evidence set — SKILL.md, templates, and examples conform to this):

```text
conversation summary or task note
required: intent, scope, short plan, verification result, changed files
only if relevant: alignment outcome / handoff impact
missing verification result = incomplete
```

Level 2 (ONE file with four required sections, not four separate files):

```text
one artifact: .claude/plans/{task-slug}/lightweight.md or a task doc section
required sections: Task Plan / Verification-Validation / Execution Summary / Alignment Note
```

The Execution Summary section must include changed files, commands, verification result, validation evidence, skipped checks, residual risks, sizing accuracy (right / over-sized / under-sized, one-line reason), and next recommendation. A missing Alignment Note section means incomplete.

Level 3:

```text
full validated-plan artifact set
execution-manifest.md
execution-review.md
gap-plan.md if needed
alignment-review.md
```

Missing `execution-review.md` or `alignment-review.md` means incomplete. `validated-plan` produces the plan and execution artifacts; it does not produce `alignment-review.md` — the harness authors that file after execution completes, using the Alignment Review template in `templates.md`.

## Verification And Validation

Verification asks whether the planned thing was built correctly. Good verification is automated when possible, pass/fail clear, and directly imports or calls the changed behavior.

Validation asks whether the right thing was built for the user goal. Good validation links to a source scenario, user goal, dogfood gap, benchmark, acceptance criterion, or human review target.

Do not use test pass as validation unless the test proves user-facing meaning. Validation is unsatisfied unless it names one source: scenario, user goal, dogfood gap, benchmark, acceptance criterion, or human review target — "tests pass" is never a validation source.

## Failure And Gap

Failure is a pass/fail issue discovered inside the current loop. Gap is a remaining difference that must move to plan, backlog, or handoff.

Gap taxonomy:

```text
implementation_gap
verification_gap
validation_gap
evidence_gap
alignment_gap
external_blocker
```

Stop and re-plan when a fix requires out-of-scope work, validation requires a task boundary change, the same failure occurs twice (two failed fix attempts on the same error signature — do not attempt a third variation), success criteria are proven wrong, or downstream task order changes.

`external_blocker` maps to lifecycle `blocked`: record the blocker in handoff (`update_handoff_only`) and resume with `ask_user_for_decision`, or move to another task with `start_next_task`.

## Alignment

Use exactly one outcome:

```text
no_change
update_next_task
update_task_scope
update_global_gate
update_handoff_only
```

`no_change` still requires checking handoff freshness. Use `update_handoff_only` when macro plan structure, next task, and gates stay unchanged but handoff needs evidence links, residual risks, changed assumptions, skipped checks, or next command.

When multiple outcomes apply, pick the highest in this precedence order: `update_global_gate` > `update_task_scope` > `update_next_task` > `update_handoff_only` > `no_change`. The deciding test between the bottom two: if any handoff field changes, use `update_handoff_only`; `no_change` requires a fresh, unchanged handoff.

Alignment is complete only when outcome, reason, required updates, update targets, next recommendation, handoff impact, residual risk, and update application/defer status are recorded.

## Handoff / Resume

Handoff is a resume contract, and it scales with rigor level.

Level 0-1 mini handoff (four fields):

```text
Current position
Last completed action
Do next
Do not
```

Level 2-3 full contract:

```text
Initiative / Macro plan link
Current Wave / Scope / Task
Current lifecycle status
Current rigor level
Artifact directory
Last completed action
Verification already run
Validation evidence
Evidence links
Open gaps
Accepted risks / deferred work
Alignment outcome
Handoff freshness status
Do next
Do not
Resume command or next concrete action
```

Handoff-ready (full contract, Level 2-3) requires:

```text
macro plan exists with wave goals and exit gates
current task/scope/wave status clear
required verification/evidence exists
validation evidence links to scenario/user goal
unresolved gap/accepted risk/deferred work recorded
alignment outcome and required updates processed
next task/action decided
Do Not boundary exists
new session read order specified
```

If any item is missing, mark handoff-incomplete. A Level 0-1 mini handoff is ready when its four fields are present.

Resume actions:

```text
continue_current_task
run_verification
run_validation
close_gap
write_alignment_review
update_handoff
start_next_task
replan_scope_or_wave
ask_user_for_decision
```
