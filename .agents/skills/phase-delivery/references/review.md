# Review selection and execution

Apply this to a small change, a pull request, a batch or a phase. A project does not need a ledger or numbered plan. Use its existing records. Do not create a review tracker.

## Find what to review

1. Honor the user's target, permissions and stopping point. Check applicable project instructions and review requirements. Find any approved overrides, release criteria and the latest evidence for this change. An explicit request to review still applies when a routine review would be optional.
2. Resolve the actual candidate. Prefer a named diff or PR, then the current task's changes, then an unambiguous active implementation branch or handoff. Inspect Git status, staged and unstaged edits, relevant new files and branch history. A checkout containing this skill or a planning document can be separate from the implementation. If the task is to review code, never mistake a skill installation or a blank planning ledger for the implementation.
3. Pin the base and head. Use an explicitly assigned range, the PR base and head, or the last reviewed boundary for the same scope. Otherwise find the merge base with the project's true target branch. Check ancestry and relevant target drift. For an uncommitted change include the actual worktree. For a single file or non-Git project use the available prior version or explicit contract and state any comparison limit. Never switch a dirty checkout or run checks against another version.
4. Cross-check the evidence log against changed files, tests and commit history. Identify the current unit, completed work and any earlier unresolved dependency. A stale handoff, a previous pass or a missing check in an unrelated batch does not establish current scope. If multiple credible candidates remain, ask only which target. If sources are unavailable, name the missing evidence. Never invent a clean result.

## Choose the amount of review

Honor the project's explicit schedule and required checks. Otherwise use these defaults. Base the decision on actual effects, even if the change was described as cosmetic.

| Situation | Action |
|---|---|
| Any implementation or fix | The implementer checks the diff, exercises the changed behavior and runs relevant tests. Repeat when the diff changes. |
| Local, reversible change with a small impact | A focused self-check is normally enough. Include the affected caller or rendered state. |
| A mistake could lose or corrupt work, expose private information, change access, cause a charge, repeat an irreversible action, or break a shared contract across callers | Recommend a fresh, read-only review of the completed unit before dependent work relies on it. Include recovery and an affected neighboring caller. Group closely related commits once. |
| A review found a defect | Verify the fix against the original failing case and nearby consumers. Broaden only when the fix changes the risk or the project requires it. |
| Several changes now form a usable journey, or a release candidate is due | Verify the combined journey against the exact candidate and its acceptance criteria. Reuse valid evidence for unchanged behavior. Run all mandated final checks. |

A fresh reviewer is a different reviewer with access to the actual candidate and requirements. Do not start another agent or publish a review without authorization. If an independent review is due and you are the implementer, do your self-check, then give a prompt for a fresh session. If you are already the assigned fresh reviewer, perform the review. Never send the same work to another reviewer just because the cycle ended.

## Determine how to review

1. Derive expected outcomes from approved decisions, user intent, public contracts, relevant tests and user-facing behavior. Then compare the implementer's claims. Check the complete assigned scope even when a summary lists fewer items.
2. Read the diff, the affected entry points, the shared owner and the final result. Inspect changed tests for weakened assertions or new skips. Select checks from the project's own commands. Use [verification patterns](verification.md) to challenge the most consequential plausible failure. Prefer a small counterexample over a second broad audit.
3. Check the result users rely on. For a delayed save, change the value again **before** the old reply arrives. Compare the indicator, current value, stored value and reload. For a retry, count durable effects. For a UI change, check real destinations, error states and relevant layouts. Use disposable fixtures and respect permissions.
4. If a check fails, compare with the same check on the base when feasible. Separate regressions, pre-existing failures, missing evidence and untested risks. Do not waive a required check because a different test passed. An isolated probe establishes only the layer it exercised.
5. Report material findings first with scope or existing ID, source, steps, expected outcome, actual result and impact. Distinguish reproduced outcomes, source observations and inferences. Give the exact revision, what ran and gaps. If no material defects surfaced, say so and include remaining limits.

## Decide what follows

State briefly which review is due and why. Identify which work a finding actually blocks. Keep required evidence outstanding until supplied, while allowing independent work where the project permits. Use [the handoff guide](handoff.md) to recommend one next action with a short prompt. Include necessary refs or evidence in that prompt if another session cannot discover them. A review alone never authorizes edits, a merge or a deployment.
