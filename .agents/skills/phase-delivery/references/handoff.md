# Choosing the next action

Use the current user request, applicable package order, dependency state and evidence. Apply [review selection](review.md) to the actual change before recommending further implementation. Resolve required checks and review before dependent work. Keep independent work moving when the project allows it. The first applicable condition below determines the recommendation for that scope.

| Current condition | Next action | Owner |
|---|---|---|
| An essential source, environment or permission is missing | Retrieve it if available. Otherwise name exactly what is needed and how it affects the work. | Person or system that can provide it |
| An unresolved product choice controls the next change | Ask the concrete question now. Avoid a generic invitation to continue. | Product owner |
| A new idea has no agreed outcome | Continue full discovery. Once the decisions are settled, define the minimum useful feature. | Product owner and lead |
| A feature is agreed but planning records are incomplete | Locate or create the glossary, complete the existing specification and any necessary tasks, then check coverage and dependency order. | Lead |
| The plan is ready but coding has not been requested | Identify the first unblocked change and give a scoped implementation prompt. | Product owner |
| An approved answer changes the written contract | Refine the affected entry if authorized. Preserve the approval and its scope. | Lead |
| A defect is reported but the cause or impact is uncertain | Reproduce it or narrow the unverified claim. | Investigator |
| A scoped defect is confirmed | Fix it if authorized, then rerun its regression and affected checks. | Implementer |
| Code exists but required checks have not run on this version | Run available missing checks. Record unavailable evidence and its effect on the next change. | Implementer or verifier |
| A review fix is ready for recheck | Recheck the changed cases and affected consumers. Honor any wider required checks. | Reviewer |
| The completed change needs independent review | Review now if assigned as fresh reviewer. Otherwise give a fresh reviewer the base, candidate, relevant IDs, primary requirements and accessible diff. | Independent reviewer |
| A scoped change is ready and incomplete | Implement the first ready change in the approved order. | Implementer |
| The batch passed and more assigned work remains | Continue with the next ready batch or stop at the specified boundary. | Lead |
| All component work is complete but integration is unverified | Verify required journeys on the exact candidate. | Verifier |
| All applicable requirements and checks are satisfied | Finish. No automatic deployment, follow-on project or extra review. | No further action required |

Do not let a later blocker prevent an independent earlier change. Report a specific open dependency instead of scheduling a new full audit. When only a status report or review was requested, recommend the next change without executing it. Do not stop early merely to propose an action the user already asked you to complete.

## Handoff contract

For substantial work include the following in the user's language. Reuse the existing log where applicable. No separate handoff file is required.

- **Current position** — project, target, stage, exact revision or dirty worktree, and completed outcome.
- **Evidence** — checks and results, relevant paths and limitations. Distinguish fresh observations from reports, simulations and inferences.
- **Outstanding** — unresolved criteria or blockers and the first item affected. Note the user's stop boundary.
- **Next** — one action, responsible role and why it comes first.
- **Ready-to-send prompt** — when a follow-up is useful, include one concrete invocation with actual context and a stopping point. Mark it as a proposed instruction. Do not insert unapproved answers or invent commit IDs.

When waiting for a decision, give the numbered question instead of a redundant prompt. For a small completed change, one sentence with the outcome, check and completion is enough. If there is no necessary next action, say so.

## Example handoff

Illustrative case only. The user authorized a read-only readiness assessment of an order export and asked to stop before coding.

> **Status** — The CSV format is specified. The download endpoint still omits the active filter.
>
> **Evidence** — A local fixture with two orders exported both when only one was selected. Production and other formats were not exercised.
>
> **Next** — The implementer can fix the filter before any UI work.
>
> **Suggested prompt**
>
> `$phase-delivery implement the approved order CSV filter fix. Start with a two-order regression. Verify the downloaded rows and stop before changing the UI.`

When resuming, reconcile this summary with the actual code. If the change has already landed, move to the missing verification or review instead of implementing it twice.
