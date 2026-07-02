# Development Harness Templates

Use these compact templates when writing artifacts. Store project artifacts in the workspace, never in the skill folder.

## Rigor Sizing

```markdown
# Rigor Sizing: {task-or-scope-slug}

## Context

- Macro plan:
- Current Wave / Scope / Task:
- Expected rigor from macro plan:
- Execution unit: Task / Scope / small Wave

## R1-R6 Checklist

| Axis | Checked | Reason |
|---|---|---|
| R1 Effort / Size | yes/no | ... |
| R2 Complexity | yes/no | ... |
| R3 Uncertainty | yes/no | ... |
| R4 Risk / Blast Radius | yes/no | ... |
| R5 Validation Need | yes/no | ... |
| R6 Handoff Need | yes/no | ... |

Measured score:

## Forced Upgrade Check

- Schema/model/API/contract change: yes/no
- Macro plan/rulebook change: yes/no
- User-facing behavior change: yes/no
- Whole Wave execution: yes/no
- Complex/Cynefin character: yes/no
- Failure may change upper plan: yes/no

Forced level:

## Selected Harness

- Selected level: Level 0 / Level 1 / Level 2 / Level 3
- Reason:
- Evidence required:
- If lower than macro expected rigor, alignment note/review target:
```

## Level 0 Final Summary

```markdown
## Level 0 Final Summary

- Intent:
- Changed target:
- Quick check:
- Evidence status: sufficient / weak evidence
- Residual risk:
```

## Level 1 Task Note

```markdown
# Level 1 Task Note: {task-slug}

## Intent

- Goal:
- Scope:
- Out of scope:

## Rigor Routing

- R1-R6 score:
- Selected harness: Level 1 Lightweight Plan Harness
- Forced upgrade applied: no

## Plan

- Step 1:
- Step 2:

## Verification Result

- Command/check:
- Result: pass/fail

## Changed Files

- [Path]

## Alignment / Handoff (only if relevant)

- Alignment outcome: no_change | update_next_task | update_task_scope | update_global_gate | update_handoff_only
- Handoff update needed: yes/no
- Residual risk:
```

## Level 2 Lightweight Artifact

This is ONE file (`.claude/plans/{task-slug}/lightweight.md` or a task doc section) containing the sections below — not separate files.

```markdown
# Level 2 Lightweight Artifact: {task-slug}

## Rigor Sizing

- Expected rigor from macro plan:
- R1-R6 measured score:
- Forced upgrade reason:
- Selected harness: Level 2 Verification/Validation Harness
- Downgrade from expected rigor: yes/no
- Downgrade alignment note/review target:

## Task Plan

- Intent:
- Scope:
- Out of scope:
- Expected verification:
- Expected validation:
- Source scenarios / requirements:

## Verification / Validation

### Verification

- V1:
- V2:

### Validation (must name a source: scenario / user goal / dogfood / benchmark / acceptance criterion / human review)

- VA1:
- VA2:

## Execution Summary

- Changed files:
- New files:
- Commands run:
- Verification result:
- Validation evidence:
- Skipped checks:
- Residual risks:
- Sizing accuracy: right / over-sized / under-sized — reason:
- Next recommendation:

## Alignment Note

- Alignment outcome: no_change | update_next_task | update_task_scope | update_global_gate | update_handoff_only
- Macro plan update needed: yes/no
- Handoff update needed: yes/no
- Reason:
```

## Level 3 validated-plan Handoff Reference

```markdown
# Level 3 validated-plan Handoff Reference: {task-or-scope-slug}

## Rigor Routing

- Expected rigor from macro plan:
- R1-R6 measured score:
- Forced upgrade reason:
- Selected harness: Level 3 validated-plan Harness

## Artifact Directory

- Path: .claude/plans/{task-or-scope-slug}/

## Required validated-plan Artifacts

- plan-v2.md:
- execution-manifest.md:
- execution-review.md:
- gap-plan.md if needed:
- alignment-review.md:

## Completion Linkage

- Verification evidence:
- Validation evidence:
- Gap closure:
- Alignment outcome:
- Handoff update:

## Resume Reference

- Artifact status:
- Resume action:
- Do next:
- Do not:
- Full handoff:
```

## Level 3 Alignment Review

`validated-plan` does not produce this file — the harness authors it after execution completes, as `.claude/plans/{task-or-scope-slug}/alignment-review.md`.

```markdown
# Alignment Review: {task-or-scope-slug}

- Alignment outcome: no_change | update_next_task | update_task_scope | update_global_gate | update_handoff_only
- Reason:
- Macro plan impact / required updates:
- Update targets:
- Gap closure status: closed / gap-plan created / none needed
- Residual risk:
- Handoff impact:
- Next recommendation:
- Update application status: applied / deferred
```

## Mini Handoff (Level 0-1)

```markdown
# Mini Handoff

- Current position:
- Last completed action:
- Do next:
- Do not:
```

## New Session Handoff (full contract, Level 2-3)

```markdown
# New Session Handoff

## Current Position

- Initiative / Macro plan:
- Current Wave:
- Current Scope:
- Current task:
- Current lifecycle status:
- Current rigor level:
- Artifact directory:
- Last completed action:
- Handoff freshness status: fresh/stale

## Artifact Status

- Status: not_started | planning | planning_incomplete | in_progress | verifying | validating | gap_closure_required | blocked_or_replanning | alignment_required | handoff_required | stale_handoff | resume_ready
- Basis:
- Note: Artifact Status (handoff readiness) and lifecycle status (execution phase) are two different axes — record both.

## Evidence

- Verification already run:
  - [Command] - pass/fail
- Validation evidence:
  - [Scenario or user goal] -> [Evidence link]
- Evidence links:
  - [Path]

## Gap / Risk / Alignment

- Open gaps:
  - [Gap or none]
- Accepted risks / deferred work:
  - [Risk, deferred target, or none]
- Alignment outcome: no_change | update_next_task | update_task_scope | update_global_gate | update_handoff_only
- Alignment evidence:
  - [alignment-note/review link]

## Handoff-ready Check

- [ ] Macro plan exists with wave goals and exit gates.
- [ ] Current wave/scope/task/status is clear.
- [ ] Required verification/evidence exists.
- [ ] Validation evidence links to a source scenario or user goal.
- [ ] Unresolved gaps, accepted risks, and deferred work are recorded.
- [ ] Alignment outcome and required updates are processed.
- [ ] Next task or next action is decided.
- [ ] Do Not boundary exists.
- [ ] New session read order is specified.

Decision: handoff-ready | handoff-incomplete

## Resume Action

- Action: continue_current_task | run_verification | run_validation | close_gap | write_alignment_review | update_handoff | start_next_task | replan_scope_or_wave | ask_user_for_decision
- Target command/doc/action:

## Do Next

- [Concrete next action]

## Do Not

- User or previous-session changes not to revert:
- Out-of-scope files/docs not to touch:
- Unresolved design decisions:
- Destructive actions not to run:
- Verification/validation gates not to skip:
```
