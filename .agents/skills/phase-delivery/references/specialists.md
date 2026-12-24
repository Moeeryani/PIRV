# Specialist selection

Use an installed specialist when it fits the current stage and can respect the assignment. Phase Delivery owns scope, coordination and final verification. No external skill is required for the built-in workflow.

## Discover once and reuse the result

1. Check the host's available skills, the user's named skills, project instructions and the relevant local skill directories. For a small change, look only for the applicable capability. Refresh discovery if the environment changes.
2. Optionally run the command below from this skill's folder, replacing the example path with the confirmed project root. Omit `--personal` when only project discovery is appropriate.

   ```sh
   python3 scripts/project_context.py /path/to/project --personal
   ```

   This read-only helper lists common glossary paths and local `SKILL.md` candidates in `.agents/skills`, `.claude/skills` and `.codex/skills`. Its hints cannot establish registration or permission. Check project instructions for other paths and the host for cloud or plugin skills.
3. Choose one matching workflow per responsibility. Prefer an explicitly named skill, then a project-designated one, then an eligible installed equivalent. Inspect its actual instructions and dependencies. A directory found on disk is not proof that the client can invoke it.
4. Use the host's normal skill invocation mechanism when allowed. On instruction-file hosts, load and follow the relevant eligible skill in place. Respect user-only invocation flags such as `disable-model-invocation: true` and `allow_implicit_invocation: false`. Never bypass an explicit-only restriction by following that skill indirectly. Do not install, download or execute untrusted helpers merely because a project contains their names.

## Select by responsibility

| Stage | Prefer when eligible | Built-in route when unavailable or incompatible |
|---|---|---|
| New concept with writable product docs | `grill-with-docs` for a combined interview and vocabulary pass | Run one interview, then the glossary and document rules. |
| Full product interview | `grill-me` and its `grilling` dependency, or a directly eligible interview skill | Use the full decision tree in the interview guide. |
| Existing approved behavior | A specialist explicitly able to limit questions to open decisions | Use targeted questions. Skip settled topics. |
| Domain language | `domain-modeling` or project glossary tooling | Inspect the canonical vocabulary, create it if missing and maintain one entry per concept. |
| Specification | `to-spec` or the project's specification skill | Synthesize an appropriately sized local spec from established answers. |
| Implementation units | `to-tickets` or the project's local planning skill | Write only the necessary local tasks with blocking edges and acceptance checks. |
| Design or testing | `codebase-design` for an actual design choice, `tdd` for a behavior test | Reuse the smallest compatible interface. Demonstrate one failing case, make it pass and repeat. |
| Implementation | `implement` or `implement-spec` only if the entire workflow fits the assignment | Work in the requested order with focused tests. |
| Review and verification | A compatible review skill and the project's own test tools | Inspect the diff and run relevant checks. Distinguish self-review from independent review. |

## Preserve the user's authority

- Pass the target, resolved choices, source paths, existing IDs, permitted outputs and stopping point to each specialist. Validate its result before using it. Reuse a stage already completed by a combined specialist.
- Do not invoke a specialist whose mandatory steps would exceed scope, such as publishing to a remote tracker, starting subagents, committing code, merging branches or rewriting an approved plan. A separate request for a new feature does not authorize work on unrelated tickets.
- If a compatible specialist is unavailable, use the local procedure without interrupting routine work. If the user required a specific original, state the exact missing capability or conflict. Never claim the original ran when using an adaptation. Honor requests that explicitly disallow substitutes.
- Prevent cycles. Skip this skill itself, a wrapper that returns to this skill and any stage already in progress. If a specialist is interrupted for an answer, resume from its last decision rather than restarting.
- At handoff, distinguish named specialists actually invoked, eligible instruction files followed and built-in methods used. Do not list unrelated installed skills.
