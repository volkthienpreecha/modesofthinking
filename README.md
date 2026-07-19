# Modes of Thinking

A portable Agent Skill for disciplined, multi-perspective reasoning.

Modes of Thinking helps an agent identify what kind of problem it is facing, select a small set of useful reasoning lenses, challenge its first frame, and finish with a decision or an informative experiment. It does not claim to make a model inherently more intelligent. It makes the reasoning process easier to inspect and harder to bluff.

## What it includes

- Ten focused modes: `think`, `deepthink`, `council`, `sweep`, `reframe`, `decide`, `forecast`, `redteam`, `experiment`, and `debrief`.
- A paraphrased atlas covering evidence, causality, systems, uncertainty, strategy, incentives, product, engineering, human behavior, ethics, operations, and learning.
- A bounded council that uses two to four independent subagents when the runtime supports them.
- Packages for Codex, Claude Code, and Gemini CLI.
- No MCP servers, network services, dependencies, telemetry, or hidden data collection.

## Install

### Codex

```powershell
codex plugin marketplace add volkthienpreecha/modesofthinking
codex plugin add modesofthinking@modesofthinking
```

Start a new task, then invoke:

```text
$modes-of-thinking think Should we launch this now?
$modes-of-thinking council agents=3 Should we launch this now?
```

### Claude Code

```powershell
claude plugin marketplace add volkthienpreecha/modesofthinking
claude plugin install modesofthinking@modesofthinking
```

Plugin commands are namespaced:

```text
/modesofthinking:think Should we launch this now?
/modesofthinking:council agents=3 Should we launch this now?
```

To expose plain personal aliases such as `/council`, copy the desired Markdown adapters from `commands/` into `~/.claude/commands/`.

### Gemini CLI

```powershell
gemini extensions install https://github.com/volkthienpreecha/modesofthinking
```

The extension exposes `/think`, `/council`, and the other modes. If a local command has the same name, Gemini uses an extension-prefixed form.

## Council behavior

If no count is supplied, council mode asks how many agents to spawn and waits. Valid counts are two, three, or four. The primary agent acts as chair and is not included in that number.

Council members receive the same neutral brief and different dynamically selected perspectives. They work independently and remain read-only. The chair compares evidence and assumptions, resolves disagreements, and owns any later execution.

If the runtime lacks subagents, the skill says so. It may offer a clearly labeled single-agent simulation, but it must never describe simulated perspectives as spawned agents.

## Choosing a mode

| Need | Mode |
| --- | --- |
| Fast, structured analysis | `think` |
| Consequential cross-domain analysis | `deepthink` |
| Independent agent perspectives | `council` |
| Fast multidisciplinary scan without agents | `sweep` |
| Escape a bad problem representation | `reframe` |
| Choose among options | `decide` |
| Estimate an uncertain future | `forecast` |
| Find failure and abuse paths | `redteam` |
| Design a decision-changing test | `experiment` |
| Learn from prediction versus outcome | `debrief` |

## Development

Generate platform adapters and the Codex marketplace package:

```powershell
python scripts/generate_adapters.py
```

Run repository checks:

```powershell
python scripts/validate.py
```

The hand-edited source of truth is `skills/modes-of-thinking/`. Files under `plugins/modesofthinking/` are generated for Codex marketplace packaging.

## License

MIT
