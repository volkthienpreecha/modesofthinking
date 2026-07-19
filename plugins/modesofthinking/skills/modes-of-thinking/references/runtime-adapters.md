# Runtime Adapters

Use capability detection rather than assuming a particular vendor or tool name.

## Codex

- Invoke the canonical skill with `$modes-of-thinking <mode> ...`.
- Use the available collaboration or subagent spawning tool for real councils.
- The primary agent remains chair. Pass each member a bounded task and prevent nested delegation.
- Respect the runtime's concurrency limit; use sequential waves when the requested council is larger than the remaining slots.

## Claude Code

- Invoke the skill directly or use the plugin's namespaced commands such as `/modesofthinking:council`.
- Use Claude Code's subagent or task delegation capability only when it is actually available in the session.
- Plugin commands remain namespaced. A user may copy a command adapter into their personal commands directory to expose a plain alias such as `/council`.

## Gemini CLI

- Use the extension commands such as `/council` and `/think`. If a command conflicts, Gemini may expose it with the extension prefix.
- Use Gemini's subagent capability when enabled. Keep members independent and prevent them from delegating again.
- If Agent Skills or subagents are disabled, report the limitation rather than implying that the council ran.

## Other Agent Skills runtimes

- Invoke `modes-of-thinking` using the runtime's normal Agent Skills mechanism.
- Treat command names as modes if native aliases are unavailable.
- Detect an actual delegation primitive before promising a real council.
- Offer a labeled single-context simulation only after explaining the limitation.
