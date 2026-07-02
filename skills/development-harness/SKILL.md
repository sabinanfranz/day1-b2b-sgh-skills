---
name: development-harness
description: Route long-running software development work through a macro orchestration harness. Use when Claude needs to plan, size, execute, or resume work with R1-R6 rigor sizing, Level 0-3 harness selection, verification/validation separation, evidence requirements, alignment outcomes, handoff-ready checks, resume contracts, or when deciding whether to use the validated-plan skill for Level 3 work. Trigger on requests such as "development harness", "R1-R6", "R1~R6", "Level 2 harness", "handoff-ready", "resume contract", "상위 하네스", "작업 하네스", "난이도 sizing", "검증/검수/evidence/alignment/handoff 기준으로 진행". Do not use for one-off small edits, single-file fixes, quick questions, or any work that does not need rigor sizing, evidence, or a handoff/resume contract.
---

# Development Harness

Use this skill as the upper orchestration harness for long-running development work. It decides the work unit, sizes the work, routes it to the right execution level, and preserves evidence, alignment, and handoff.

Do not replace the `validated-plan` skill. Use `validated-plan` (`/validated-plan`) as the Level 3 execution kernel when the selected harness is Level 3.

## Quick Workflow

1. Identify the current work unit: Initiative, Wave, Scope, or Task.
2. Read any project macro plan, current task doc, artifact directory, execution review, alignment note/review, and handoff if they exist.
3. Run R1-R6 sizing before execution.
4. Apply forced upgrade rules.
5. Select Level 0, 1, 2, or 3.
6. Execute using the selected level's required evidence.
7. Keep verification and validation separate.
8. Record alignment outcome.
9. Update handoff with artifact status, resume action, Do Next, and Do Not.

If the user asks only for planning, stop with a decision-complete plan. If the user asks for execution, continue through the selected level unless blocked.

## Routing

Use `references/rulebook-v2.md` for the full R1-R6 checklist and forced upgrade rules.

Level mapping:

```text
0 checked axes = Level 0 Direct Harness
1-2 checked axes = Level 1 Lightweight Plan Harness
3-4 checked axes = Level 2 Verification/Validation Harness
5-6 checked axes = Level 3 validated-plan Harness
```

Forced upgrade:

```text
any R4 or R5 check = minimum Level 2
schema/model/API/contract change = minimum Level 2
macro plan/rulebook change = minimum Level 2
user-facing behavior change = minimum Level 2
whole Wave execution = Level 3
Complex/Cynefin character = Level 3
failure may change upper plan = Level 3
```

Forced upgrades are evaluated after score mapping and override it: final level = max(score-mapped level, highest forced level). Some facts appear both as R-axis checks and as forced conditions by design — the axis still contributes to the score; the forced rule sets the level floor. Operational tests for the fuzzy triggers (Complex/Cynefin, whole Wave, quick check) live in `references/rulebook-v2.md`.

Downgrade from expected rigor only when R1-R6 supports it, no forced upgrade applies, evidence gates stay intact, and the reason is recorded in alignment. Downgrade at most one level per re-score, and never into Level 0 from Level 2-3. If execution reveals an unchecked R2/R4/R5 axis, re-size upward immediately and adopt the higher level's evidence before continuing.

## Level Behavior

### Level 0

Use for tiny direct work with score 0.

Do:

- Make the change directly.
- Run a quick check if possible.
- In the final response, record intent, changed target, quick check, and residual risk.

No separate artifact is required. A quick check is any command or direct observation that would surface an obvious break (build, run, render, re-read the changed output). If quick check is missing, record weak evidence rather than complete evidence — weak evidence never satisfies verification, so the task stays `in_progress`, not complete.

### Level 1

Use for score 1-2 when the work is small but deserves a lightweight plan.

Record:

- Intent
- Scope / out of scope
- Short plan
- Verification result
- Changed files
- Alignment outcome or handoff impact if relevant

Use `references/templates.md` for the Level 1 task note.

### Level 2

Use for score 3-4 or minimum Level 2 forced upgrades.

Create or update ONE lightweight artifact in the workspace, not in the skill folder: either a task doc section or `.claude/plans/{task-slug}/lightweight.md`. Level 2 evidence is one file with four required sections, not four separate files:

- Task Plan
- Verification / Validation
- Execution Summary
- Alignment Note

The execution summary must include changed files, commands, verification result, validation evidence, skipped checks, residual risks, sizing accuracy (right / over-sized / under-sized, one-line reason), and next recommendation. A missing Alignment Note section means incomplete.

### Level 3

Use for score 5-6, whole Wave execution, Complex/Cynefin work, or work whose failure may change the upper plan.

Invoke the `validated-plan` skill (`/validated-plan`) as the execution kernel. Keep artifacts under `.claude/plans/{task-or-scope-slug}/` — this is where `validated-plan` already writes its outputs (`plan-v2.md`, `execution-manifest.md`, `execution-review.md`, `gap-plan.md`, etc.), so the harness reuses them directly. Use `validated-plan-only` if you need the plan + validation artifacts without running execution. Note: `validated-plan` does not produce `alignment-review.md` — the harness authors it after execution completes, using the Alignment Review template in `references/templates.md`.

Required evidence:

- full validated-plan artifact set
- `execution-manifest.md`
- `execution-review.md`
- `gap-plan.md` if needed
- `alignment-review.md`

After Level 3, update handoff with artifact status, resume action, evidence links, residual risks, Do Next, and Do Not.

## Verification, Validation, Evidence

Verification asks: did we build the planned thing correctly?

Validation asks: did we build the right thing for the user goal or source scenario?

Do not treat tests passing as validation unless the test directly proves user-facing meaning. Validation is unsatisfied unless it names one source: scenario, user goal, dogfood gap, benchmark, acceptance criterion, or human review target — "tests pass" is never a validation source.

Complete means (canonical definition: `references/rulebook-v2.md`, Completion):

```text
verification passed
+ validation passed
+ required evidence exists
+ required alignment exists
+ handoff updated
```

## Alignment And Handoff

Use one alignment outcome:

```text
no_change
update_next_task
update_task_scope
update_global_gate
update_handoff_only
```

Use `update_handoff_only` when the macro plan structure stays the same but handoff needs new evidence links, residual risks, changed assumptions, skipped checks, or next command. When multiple outcomes apply, pick the highest in this order: `update_global_gate` > `update_task_scope` > `update_next_task` > `update_handoff_only` > `no_change`. If any handoff field changes, the minimum outcome is `update_handoff_only`; `no_change` requires a fresh, unchanged handoff.

Handoff must be a resume contract, not a summary, and it scales with rigor. Level 0-1: a four-field mini handoff (current position, last completed action, Do Next, Do Not). Level 2-3: the full contract — current position, lifecycle status, rigor level, artifact status, verification already run, validation evidence, open gaps, accepted risks/deferred work, alignment outcome, Do Next, Do Not, and one resume action.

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

## References

- Read `references/rulebook-v2.md` for full rules, lifecycle, R1-R6, Level 0-3, evidence, alignment, and handoff criteria.
- Read `references/templates.md` when writing Rigor Sizing, Level 1, Level 2, Level 3, or New Session Handoff artifacts.
- Read `references/examples.md` when judging good/bad sizing, forced upgrade, downgrade, or level-to-evidence routing.

Do not write project artifacts into this skill folder.
