# Delegate skills for Codex

This snapshot includes Delegate **0.1.7** and the optional Delegate Improve **0.1.2**.

**`$delegate`** chooses the fastest credible path to a checked result. It works directly or assigns independent parts to available subagents. The coordinator chooses each worker’s model and reasoning effort, integrates their work, and decides what to accept or repair. [Skill instructions](skills/delegate/SKILL.md) · [Model and reasoning guide](skills/delegate/references/model-routing.md)

**`$delegate-improve`** investigates a recurring flaw in Delegate’s instructions. It prepares a narrow patch in a scratch copy, checks the original failure and one neighboring case, then presents the exact patch for approval before it can be applied. [Companion instructions](skills/delegate-improve/SKILL.md)

## Install or update

Download or clone this repository. Copy the entire `skills/delegate` folder into `.agents/skills/` in one project or `~/.agents/skills/` for use across projects. Choose one scope. Copy `skills/delegate-improve` alongside it if you want the maintenance workflow. To update, preserve any local edits and replace the complete package in the same location. Open a fresh session and select the skill by name.

```text
.agents/skills/
├── delegate/
│   ├── SKILL.md
│   ├── LICENSE
│   ├── agents/
│   ├── references/
│   └── scripts/
│       └── record_usage.py
└── delegate-improve/
    ├── SKILL.md
    ├── LICENSE
    └── agents/
```

## What changed since 0.1.5

The shorter entry point loads detailed routing guidance on demand. Delegate can start independent work early and handles short tasks directly. When Luna checks sources, the coordinator asks for precise locations up front and keeps verified citations alongside the findings.

The [optional usage journal](skills/delegate/references/usage-journal.md) records structured metadata only. It requires explicit opt-in and a private local directory outside the package. Only the journal requires Python 3 and a local POSIX filesystem with hard links. When the journal does not recognize a model, use the documented unknown value.

## Use

```text
$delegate Fix the validator error and verify the change with a focused test.
$delegate Continue the current task and prioritize time to a verified result.
$delegate-improve Reproduce the recurring routing problem in this example and prepare a checked patch for my review.
```

The skill instructions and examples use English. Give tasks in your preferred language, and specify an output language when the deliverable calls for one.

For automatic proposal preparation, put an explicit instruction in your project’s `AGENTS.md`.

> After a completed and verified Delegate task, if the same failure in its instructions occurred more than once, start one prepare-only $delegate-improve run using a sanitized example from that task. Use a fresh chat in this project when supported. Check the original failure and one neighboring case. Wait for my approval of the exact patch before applying it.

Separate chats and per-agent model choices depend on client capabilities and available permissions. The maintenance workflow uses supplied evidence from the current task. Benchmarks and speed claims require measurement on your own workload.

## License

Both skills are distributed under the [MIT License](LICENSE). Each skill folder includes the same notice for standalone use.
