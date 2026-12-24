# Project glossary and delivery documents

## 1. Find the project's records first

Identify the project root and the active domain. Read its documentation instructions, existing vocabulary, feature folders, decisions, tracker configuration and relevant source. Search by the user's words and established synonyms, including finished and open tasks. Reuse an existing effort even if its name, date or directory differs. Do not assume a new session means a new project.

Respect the assignment. Read-only assessment, interview-only work and explicit file restrictions permit no additional writes. In those cases, show the missing artifact and the first appropriate writable step. For a normal writable project assignment, creating the missing project glossary is part of the work. Local feature planning includes proportionate local documentation. Publishing externally and implementing a plan are separate actions.

## 2. Maintain the canonical glossary

1. Look for the configured glossary, a domain-specific vocabulary or an equivalent document such as an embedded terminology section. Read the relevant text. Respect existing language, naming, formatting and context boundaries. A translation dictionary, dependency's glossary or copied example does not establish project vocabulary.
2. If the relevant context already has a glossary, use it. Do not create another. Update it only for newly established terms or corrections. Preserve definitions, aliases, examples, history and unrelated edits. Where several glossaries exist, use the project's domain map to select the right one. Identify a real conflict rather than guessing.
3. **If missing, create the glossary during the first permitted project write.** Use the configured location or `GLOSSARY.md` in the project root. Include confirmed definitions available from owner answers, current code or approved specifications. If the project has no settled terms yet, initialize a heading and a short scope statement, then fill it as language is resolved. No invented terms or fake examples.
4. Prefer a short canonical name, plain definition, a distinction from a commonly confused concept when useful, and a source reference where available. Keep proposed terminology out of settled definitions. Do not silently change the meaning of an existing term.
5. Read the result back. Check for duplicates and inconsistent terms in the affected specification, tests and task names. Do not perform a repository-wide rename.

**Optional Python helper.** From the skill folder, use this only for the default root location after checking project conventions. The values below are examples for a booking project. Supply real, established project terms.

```sh
python3 scripts/project_context.py /path/to/project --init-glossary \
  --term "Reservation" "A confirmed allocation of a time slot to a customer."
```

The helper uses exclusive file creation, leaves existing candidates untouched and reports the result as JSON. An existing file needs an ordinary reviewed edit to add a confirmed term. It cannot identify a terminology section embedded in a handbook. If the helper cannot be used or the project requires a custom path or language, apply these rules directly with the host editor. Never ignore an access failure and create a second file elsewhere.

## 3. Select the smallest useful documentation set

Use existing project formats. The defaults below apply when the user requests planning a new feature and no convention exists.

| Scope | Artifacts |
|---|---|
| Existing approved package | Reuse its specification, IDs, order and evidence. Refine affected entries only when authorized. Do not generate a parallel plan. |
| One clear change | Maintain the glossary. Keep acceptance examples in the existing issue, test or response. Write a separate spec when requested or required. |
| Multiple independently testable outcomes | Write `docs/features/<slug>/spec.md` and local tasks. Reuse the same folder on subsequent runs. |
| Larger service or staged rollout | Add prerequisite order, rollout boundaries, risk-focused integration checks and evidence tracking to the existing structure. Add a ledger only if it improves traceability and no equivalent exists. |
| Significant durable engineering trade-off | Create or update an ADR in the project's decision directory. If none is defined, use `docs/decisions/<slug>.md`. |

**Specification.** Record the problem, intended user, first useful outcome, supported journeys, exclusions, critical recovery behavior, data and access constraints, dependencies and testable acceptance. Give each independent requirement a stable reference where needed. Link to existing facts and decisions. Keep unknowns explicit. A PRD and a spec should not duplicate each other. Use a separate PRD only when requested or required.

**Architecture decision.** Record the context, alternatives, chosen approach, reasoning, consequences and compatibility or rollback implications. Distinguish proposed from accepted. Use the existing record to handle supersession. Skip routine implementation choices and avoid turning product preferences into engineering rulings.

**Tasks.** Use the existing tracker. When none exists, use one local `tasks.md` alongside the spec. Split by independently verifiable user outcomes spanning only the layers each needs. For each task, record its stable ID, result, linked requirements, blockers, acceptance check and applicable status. A technical prerequisite is justified when downstream work genuinely cannot proceed without it.

**Execution order.** Derive order from dependencies. Check every blocker exists, nobody blocks itself and there is no cycle. Start with an unblocked, useful outcome. Group by batch only where sequencing, shared contracts or rollout risk warrants it. Preserve an existing package's batch order. Identify which checks need a real device, provider or database.

## 4. Verify before handing off

- Map each requirement to a task or existing implementation and an observable acceptance check. Every task must serve a requirement or a named dependency.
- Check links, duplicate IDs, contradictory decisions and unresolved prerequisites. Compare the final diff against allowed files and prior approvals. Surface any missing evidence honestly.
- On rerun, amend changed records in place. Preserve ticket IDs, status, historical comments and evidence. If the same inputs are already represented, leave the files unchanged.
- Report the created, updated and reused paths, pending decisions, and first ready task. Stop at the user's boundary. Planning alone never authorizes code changes.
