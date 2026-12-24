# Discovery, grilling and definition

Use this built-in method when no suitable interview specialist can run. It follows the decision-tree and round structure of Matt Pocock's grill-me and grilling skills. Prefer an explicitly requested original when available and permitted. If a specialist already conducted the interview, carry its results forward. Do not repeat it.

## First, identify what is unknown

Look at the product, existing decisions, actual callers, prior attempts and available evidence. If there is no repository yet, use the brief and user constraints. Do not invent existing capabilities. Track dependencies while working. A small internal list is enough.

| Type | Treatment |
|---|---|
| Discoverable fact | Inspect or test it. State the limitation if reliable evidence is unavailable. |
| Approved outcome | Preserve it. Explain any concrete contradiction that still needs resolution. |
| Engineering choice | Decide using project conventions and the smallest compatible option. Explain significant consequences. |
| Owner choice | Identify alternatives with different material outcomes, the prerequisite decisions and the first dependent change. |
| Possible future idea | Leave it outside the current outcome unless the user brings it into scope. |

## Choose interview depth

**Full** applies when the product outcome is open. Map all material decisions within the requested idea and which answers depend on others. Explore relevant branches including the user, problem, intended result, smallest useful journey, boundaries, data ownership, corrections, failure and recovery, costs, accessibility, operational constraints and observable success. Include a branch only when it could affect this outcome. Test whether an existing flow already solves the problem. For a new service, ask what may be excluded from its first release. Avoid speculative questions about future scale.

**Targeted** applies to a change with approved requirements. Identify the precise gap against a decision, acceptance criterion or explicit user instruction. A difference between implementation and an unambiguous requirement normally calls for a fix. Ask only when the intended outcome remains open or two applicable approvals conflict. Preserve the parts of the original decision that remain valid.

If a project contains a new feature inside an approved phase, use full discovery only for the new boundary. Do not reopen the whole phase.

## Run the rounds

1. Identify all unanswered owner choices whose prerequisites and relevant facts are settled. When permitted, a separate investigator may look up facts. Otherwise inspect them directly. A pending fact delays only dependent questions.
2. Ask the whole currently answerable set together. Merge duplicates. Keep each choice independently answerable. Number questions continuously, including across rounds. Phrase each so **yes** accepts the stated recommendation. Give the strongest alternative and the practical cost of the recommendation. Cite the existing ID and batch when one exists.
3. Wait for the answers before asking dependent questions. Apply an answer only to the question it resolves. A partial reply leaves other choices open. Do not turn silence, praise or a general instruction to continue into approval of a material trade-off.
4. Recompute dependencies after each answer. Drop branches made irrelevant. Resolve newly available facts and ask only newly ready questions. If nothing material is unresolved, end the interview. Do not manufacture a question for the sake of a round.
5. For full discovery, summarize the agreed outcome, exclusions and acceptance. Confirm shared understanding before committing an unresolved product direction to implementation. When the user already confirmed the scope and authorized implementation, proceed within that authority. Targeted work needs no additional approval ceremony.

## Example of dependent questions

An owner proposes appointment booking. Existing customers have accounts.

> **Q1 · Starting requirement**
>
> Should first-time customers be able to reserve a slot before creating an account?
>
> **I recommend yes.** A guest can reserve sooner. This requires a way to confirm and cancel the reservation without signing in.

If the owner requires an account, drop questions about guest cancellation. If guests are allowed, inspect the existing confirmation mechanism before asking about a new one. A separate decision about cancellation deadlines belongs in the first round if it applies to both routes.

## Define only what is needed

For small features, provide a short paragraph plus observable acceptance examples. For a larger service, include the intended user and outcome, first supported journey, approved boundaries, critical failure and recovery behavior, acceptance examples and material dependencies. Label unresolved points and distinguish proposed scope from approvals.

Use the project's existing format. For an interview or advice only, keep the definition in the reply. For a feature planning assignment, carry the confirmed result into the local glossary, appropriate specification and work breakdown in the same run. Preserve unanswered questions as unresolved. A definition is separate from permission to implement or release.
