# Phase Delivery

An [Agent Skill](https://agentskills.io/) for taking software work from a rough idea or an approved plan through implementation, review and verification.

Start with a goal. The agent inspects the project, checks what is already decided, asks about choices that materially change the outcome, and identifies the next useful step. It can maintain a glossary, write a local specification, carry an existing plan forward, or review a change without editing it.

## Install

Choose one installation per project or computer. If you already have a customized copy, back it up first. The command name is `phase-delivery` in every project.

### Codex Cloud

**For recurring tasks on one repository**, open that project in Codex and send this setup request.

> Add the phase-delivery skill from https://github.com/Moeeryani/PIRV/tree/main/.agents/skills/phase-delivery to this project's .agents/skills/phase-delivery/ directory. Copy the entire skill directory, including references, agents and scripts. Preserve any existing customizations. Show me the diff and stop before committing.

Review the diff and commit the directory on the branch your Cloud tasks use. Start a new task there. This works even if the new machine has no personal installation.

**For multiple repositories**, run the global Codex install below in the Cloud environment's setup, then save that setup for future tasks. A global installation in an ordinary task may be local to that machine. If the environment has restricted GitHub access, use the project option from a computer that can read PIRV.

**For a one-off review**, open a new task on the implementation branch and ask the agent to read the skill and its linked references from the GitHub URL above. Name the work to review. This requires read access to both repositories and leaves your project untouched.

### Codex CLI and Claude Code

With Git, npm and Node.js 22.20+ available, choose a command. These use the [skills CLI](https://github.com/vercel-labs/skills). They install for your user on the current computer. Review the installer's summary before accepting.

**Codex**

```sh
npx skills@1.12.2 add Moeeryani/PIRV --skill phase-delivery -a codex -g --copy
```

**Claude Code**

```sh
npx skills@1.12.2 add Moeeryani/PIRV --skill phase-delivery -a claude-code -g --copy
```

**Both**

```sh
npx skills@1.12.2 add Moeeryani/PIRV --skill phase-delivery -a codex claude-code -g --copy
```

For one project, run the command at its root and omit `-g`. Other supported agents can use their [CLI identifier](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) after `-a`. For unattended setup on a fresh Codex machine, use the following command. It skips confirmations and may replace an existing copy.

```sh
npx --yes skills@1.12.2 add Moeeryani/PIRV --skill phase-delivery -a codex -g --copy -y
```

### Without Node.js

In Codex with the built-in installer, send this message.

```text
$skill-installer Install https://github.com/Moeeryani/PIRV/tree/main/.agents/skills/phase-delivery
```

For manual installation, download the [repository ZIP](https://github.com/Moeeryani/PIRV/archive/refs/heads/main.zip). Extract it and copy the whole [phase-delivery folder](.agents/skills/phase-delivery) from the hidden `.agents/skills/` directory to **one** location for each client.

| Client | Personal | Project |
|---|---|---|
| Codex | `~/.agents/skills/phase-delivery/` | `.agents/skills/phase-delivery/` |
| Claude Code | `~/.claude/skills/phase-delivery/` | `.claude/skills/phase-delivery/` |

The Codex built-in installer manages its own destination under `$CODEX_HOME/skills`. Avoid adding a second copy with another installer. For updates, use the same install method and review local changes first.

## First run

Start a fresh session in the project you want to work on. In Codex type `$phase-delivery`. In Claude Code type `/phase-delivery`.

```text
$phase-delivery Review the current changes and tell me what should happen next. Read only.
```

```text
/phase-delivery Plan appointment reminders. Ask me about the open product decisions, prepare the local documents, and stop before coding.
```

If the shortcut is missing, check that the selected project or home directory contains `phase-delivery/SKILL.md` directly under the client's skills directory. For an existing project setup, verify that the current branch includes it.

## How it works

| Goal | Optional modes | What happens |
|---|---|---|
| Find the starting point | `auto`, `resume` | Reconcile the assignment, code, handoff and evidence. |
| Explore a new feature | `discover`, `grill` | Investigate first, then ask about material choices in dependent rounds. |
| Prepare local documents | `glossary`, `define`, `plan` | Reuse existing terms, define the outcome and order necessary tasks by dependency. |
| Check approved work | `validate`, `refine` | Preserve IDs and scope. Record approved changes when authorized. |
| Deliver a change | `implement`, `fix` | Work within the assigned boundary and run focused checks. |
| Assess the result | `review`, `verify`, `handoff` | Report findings, evidence, limits and the next action. |

**Project rules** belong in the target repository. Use its existing instructions or an optional `docs/agents/phase-delivery.md` for the approved documentation source, test commands, review rules and evidence location. Keep private project details in that repository.

**Glossary creation** happens on the first task that permits project documentation writes when no glossary exists. Read-only reviews and interviews leave files untouched.

**Review depth** follows the project's own requirements. The default is a focused self-check for each change, a fresh reviewer for high-consequence work, and an integration check when the journey is complete. The skill can recommend a fresh session and supply the handoff prompt. It does not run a background service, publish work, or launch other agents on its own.

**Specialist skills** are optional. The built-in interview draws on [Matt Pocock's grilling approach](https://github.com/mattpocock/skills). The agent can use compatible installed specialists when permitted and should say which method it used.

## Inspect and test

Read the [skill instructions](.agents/skills/phase-delivery/SKILL.md), [review rules](.agents/skills/phase-delivery/references/review.md) and [CSV checks](.agents/skills/phase-delivery/references/coverage.md). The optional local helpers and tests use Python 3.9+ with the standard library.

```sh
python3 -m unittest discover -s tests
```
