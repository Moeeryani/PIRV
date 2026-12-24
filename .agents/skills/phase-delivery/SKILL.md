---
name: phase-delivery
description: "Coordinate software delivery from a new idea or an approved package through verification. Use for product interviews, glossary creation, feature specifications, dependency-ordered tasks, scoped implementation, review, verification or resuming work. Discover compatible specialists, reuse the project's records, ask only material questions and recommend the next action. Accept plain language."
metadata:
  version: "3.1.2"
---

# Phase Delivery

Choose the first useful action for the user. Complete all authorized work up to the requested stopping point. Give the next person enough information to continue without repeating discovery.

## Start automatically

`auto` is the default after invocation. An explicit mode, scope or stop instruction wins. Understand natural language in the user's language. Do not ask the user to choose a mode. For substantial work, briefly say where you are starting and why, then work.

1. Find the target and constraints in the conversation, assignment, project instructions, relevant files and current worktree. Pin the code, docs and comparison revisions when available. Preserve local work. Follow the project's own delivery guide when identified by the assignment or repository instructions. Also check for `docs/agents/phase-delivery.md` in the target project. When approved documentation lives on another branch, read it separately. Preserve the implementation branch's evidence.
2. Distinguish approved behavior, actual implementation and evidence. A suggestion, historical report or example prompt alone proves none of them. Check newer explicit decisions and applicable overrides. If the target remains ambiguous, ask only for the missing distinction.
3. Look for existing vocabulary, architecture decisions, specifications and open work before creating anything. A request for advice, a review or an interview alone is read-only. Respect narrower restrictions such as "only these two files". Use the table for the first action. A complete small change can start without a planning meeting.

| Request or evidence | Start | Expected result |
|---|---|---|
| Unplanned product idea, outcome or boundaries uncertain | `discover` | Ground a full interview in the existing product. |
| Interview or challenge my thinking | `grill` | Choose full or targeted questioning below. |
| Create or maintain shared terminology | `glossary` | Find or create the canonical glossary. Add only established terms. |
| Turn agreed outcomes into a specification | `define` | Write the smallest testable definition in the requested format. |
| Prepare a new feature for implementation or break a spec into tasks | `plan` | Reuse what exists. Produce appropriate local artifacts and verify their dependencies. |
| Approved package, readiness check or technical assessment | `validate` | Explain gaps and identify the first independently ready change. |
| Incorporate decisions into existing documents | `refine` | Update authorized documentation only. |
| Clear request to build a bounded feature or batch | `implement` | Check prerequisites, deliver and test the assigned scope. |
| Investigate or correct a defect | `fix` | Reproduce, then patch and retest only if fixes are requested. |
| Assess a diff or another agent's implementation | `review` | Challenge important claims read-only. |
| Check acceptance, integration or release readiness | `verify` | Report what the exact candidate proves. |
| Continue, resume or recover context | `resume` | Reconcile progress and re-enter the earliest necessary mode. |
| Status, transfer or what comes next | `handoff` | Report the current state and a concrete next action without editing. |

**Apply the right scope.** For a new feature planning request, carry discovery through agreed requirements, local documentation, feasible work units and readiness checks. For approved work, keep the existing package. For a small fix, reproduce, patch and verify within scope. Use only the stages the assignment needs. No mode grants permission to publish externally, push, deploy, spend money, transmit private data, modify production or delegate.

## Choose reviews automatically

For any project, follow [review selection and execution](references/review.md) when reviewing a change, implementing, fixing, verifying, resuming or handing off work. A short request like “review the current work” is sufficient when the project identifies the target. Infer the change, comparison base, expected outcome, risk and checks from the assignment, repository and actual diff. A review request starts the review now. Keep it read-only.

After implementing or fixing, examine the resulting diff and run focused checks. Decide whether a fresh review is due **before** recommending more implementation. Follow explicit project rules. Otherwise use the consequence of a mistake to choose between a self-check, a separate reviewer and a final integration check. Reassess when the diff changes. Give a specific next action without asking the user to design a review process. Never claim independent review of your own work.

## Coordinate specialists and project records

At the start of each distinct stage, follow [specialist selection](references/specialists.md). Check the host catalog and project skills. Use an eligible installed specialist for that stage where compatible. Inspect its scope and potential side effects before calling. Use the built-in procedure if unavailable or incompatible and disclose material substitutions. Skip repeat interviews, duplicate output and recursive calls. Use [the local project helper](scripts/project_context.py) when useful. No helper is required to proceed.

**Glossary rule.** In every project, read the existing glossary first. On the first pass that permits project documentation writes, **create the glossary if missing**, even for a small feature, without requiring a separate prompt. Use the project's canonical location or root `GLOSSARY.md`. Update established terms in place. Never overwrite a glossary, invent definitions or create a second one for the same context. In a strictly read-only run, report a missing glossary for the next writable pass.

For glossary work, feature planning, specifications and changes to existing records, follow [document and task rules](references/documents.md). A new feature with multiple independent outcomes gets a specification and dependency-ordered local tasks once its scope is agreed. Existing plans keep their own identifiers, records and structure. Keep proposals distinct from approval.

## Resolve decisions

Read [interview and definition rules](references/discovery.md) when discovering, grilling, defining or asking a material question.

- **Full interview** for an unplanned feature. Explore the decision tree through dependent rounds. Settle the smallest coherent outcome before expanding it.
- **Targeted interview** for existing work. Keep approved choices fixed. Only escalate unresolved alternatives that materially change behavior, rights, money, information preservation, promises or scope.
- **No interview** when the needed decisions are settled. Look up facts and choose compatible engineering details independently. Ask zero questions when appropriate.

Never treat a question count as proof of coverage. If an owner choice blocks one item, continue independent authorized work. A new requirement or weakened acceptance needs explicit approval.

## Execute proportionately

**Resume.** Verify the last handoff against live files, the diff, existing evidence and the user's current direction. Find the last confirmed result, in-progress edits and first unmet prerequisite. Check only changes that could invalidate prior work. If a question is pending, bind the reply to that question before continuing. Respect an earlier stop boundary unless the user extends it. Resume from actual state, even if a checklist is stale.

**Validate.** Account for every active requirement in the requested scope. Group related checks by operation. Trace the entry point, alternate callers, checks, storage, recovery and actual result. Probe the highest-consequence assumption safely. Keep inferred risks separate from observed defects. Explain what is ready now and which later steps depend on outstanding evidence. End discovery for a change once its outcome, scope, failure behavior and verification are clear and no unresolved dependency affects it.

**Refine.** Edit only authorized documents. Preserve approved wording, IDs, batch structure, scope and history. Link explicit overrides to their source. Check the resulting diff for unintended changes. Do not impose a new tracking format on an existing package.

**Implement or fix.** Establish observable success first. For defects, show the failure on the base or state why reproduction is unavailable. Verify existing behavior before editing. Make the smallest compatible change where the behavior is controlled. Turn confirmed defects into focused regression tests where feasible. Test the intended case and affected callers. Preserve old data. Justify new services, abstractions and migrations through an unmet requirement. Keep unrelated cleanup separate.

**Sweep for the same cause.** After reproducing a defect, state its cause in one sentence. Search every other path that reads, writes, approves or deletes the same data for that cause. Reproduce each match before fixing it. Fix matches within the assigned scope and report the rest. Confirm that each new regression test fails on the unfixed code.

**Review.** Derive expectations from primary sources before reading author conclusions. Inspect the actual diff and reachable callers. Challenge the highest-impact success claim. Report significant findings first, with source, reproduction, expected and observed outcomes and impact. Distinguish regressions from pre-existing issues. Say when no defects were found and what remains untested. Label a self-check accurately. A fresh independent review requires a different reviewer.

**Verify.** Reconcile the exact candidate with the required journeys and acceptance checks. Inspect final persisted state, side effects or delivered artifacts where applicable. Record evidence in the existing log if authorized. Treat missing required evidence as a gap. Do not certify a release with unresolved critical failures.

## Choose the next action and stop

Use [the transition and handoff guide](references/handoff.md) for the next action. Continue within the same turn if that step is already authorized and feasible. Stop at the user's boundary, a real dependency or a completed outcome. After fixes, recheck affected cases. Reopen decisions only for new evidence, changed dependencies or explicit direction.

At every work handoff, report the result, evidence, unresolved limits and **one next action with its responsible role and a copyable prompt**. For planning work identify what was created, updated, reused or deliberately skipped. State which specialists actually ran and where the built-in procedure was used. When waiting for an answer, the actual question is the next action. When complete with nothing else required, say so and stop. Keep small tasks brief.

Use [verification patterns](references/verification.md) for high-consequence or shared operations. Honor required repository checks. For an existing CSV ledger only, [check_coverage.py](scripts/check_coverage.py) can check structure as described in [usage notes](references/coverage.md). It cannot establish functional correctness.
