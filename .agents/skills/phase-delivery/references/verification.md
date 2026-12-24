# Verification patterns

Choose tests from the actual failure paths. Start with the smallest experiment that could show the assumption is wrong. Add stronger evidence when the consequence or acceptance criterion requires it. These examples are prompts for judgment, not a mandatory test matrix.

## Pick the strongest observation

| Change | Failure worth trying | What to observe |
|---|---|---|
| Text, layout or navigation | Long text, narrow screen, keyboard use, Back or direct entry | The user can complete the intended action and return. The label describes the actual destination. |
| Library, CLI or API | Existing caller with an old valid input, boundary input, malformed input | Value, type, exit status or error contract. Check downstream compatibility. |
| Drafts or shared records | Edit, reorder, rename an identity field and reopen through a different entry point | The intended record retains the edit. Unrelated records and confirmations remain intact. |
| Concurrent saves | Select A, then B while A is pending. Delay the earlier write. Try to leave or export. | Compare the visible selection, server readback and downstream result. A success notification alone proves little. |
| Retry after interruption | Process the action, drop the response, retry, then reload | Check the resulting records and side-effect count. Distinguish deliberate new actions from retries of the same operation. |
| Access and transfer | Switch account, expire a session or retry an interrupted transfer with synthetic owners | Confirm the intended owner, resource and revision at every boundary. Inspect permitted UI, returned data and persisted state separately. |
| Money or deletion | Simulate cancellation, delayed success, duplicate submit and recovery on disposable fixtures | Check actual ledger entries or remaining objects, including effects on related records. Keep real transactions and destructive operations out of probes. |
| Workers, events or migrations | Repeat a job after partial completion. Load old records after a schema change. | Checkpoint, compatibility, deduplication and safe restart or rollback. |
| Generated content | Apply a user correction, regenerate, then change an unrelated field | Confirm accepted facts and rejections survive. Check the source evidence, generated value and rendered output. Distinguish deterministic fixtures from live model quality. |
| Files and exports | Switch format or revision, interrupt generation, then retry from a cached result | Inspect the actual file where available. Compare identity, format, content, final page and download count. |

## Decide when enough is enough

- **Small local change.** For a CLI typo, check the help text and the affected command. A new test framework or end-to-end environment usually adds little.
- **Shared change.** Exercise the changed entry and other affected consumers. If many callers share one implementation, use common contract tests plus representative caller checks. Honor explicit requirements to test each path.
- **High consequence.** Use an authoritative observation. A mock can demonstrate that an application issued two writes. Confirming database behavior requires the relevant database-backed test. State the gap if it cannot run.

When the most consequential outcome fails, narrow it to a repeatable case and preserve that case as a regression test during authorized implementation. Do not let unrelated pre-existing failures turn the assignment into a cleanup project.

## Example owner question

> **Draft recovery · before changing the save contract**
>
> The published version updates only after Save. The spec says unfinished drafts survive closing the app but says nothing about edits to published records. Should those edits survive reopening? I recommend storing them separately until Save. This protects unfinished work and adds a conflict case if another tab saves first.

If durable staging is already approved, skip the interview. Check that closing and reopening preserves the staged change while a normal export still uses the published version.
