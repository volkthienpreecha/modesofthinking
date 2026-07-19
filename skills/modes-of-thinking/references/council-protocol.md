# Council Protocol

Use a council only when independent contexts can uncover meaningfully different evidence, assumptions, or failure paths. Do not use it for routine questions, simple lookups, or work that one agent can verify directly.

## 1. Confirm the council size

Recognize an inline count only in the form `agents=2`, `agents=3`, or `agents=4`.

Treat ordinary chat as interactive, including runtimes without a dedicated question tool. If the count is missing, ask:

> How many council agents should I spawn: 2, 3, or 4?

Wait for the answer. The chair is additional and does not count toward this number. Reject smaller, larger, malformed, or ambiguous counts and request a valid value. Use the non-interactive path only when the runtime explicitly identifies the run as batch, headless, or unable to accept another user response. Then stop with:

```text
Council requires an explicit size. Retry with agents=2, agents=3, or agents=4.
```

## 2. Decide whether real delegation is available

Inspect the runtime's actual tools and capacity. Never infer a spawn tool from the prompt alone.

- If enough concurrent slots exist, launch all requested members independently.
- If fewer slots exist, launch as many independent members as capacity allows, collect their reports, then launch the remaining members in a later wave.
- If no subagent tool exists, state that limitation and ask whether the user wants a single-agent simulation. Label any simulation prominently.
- Never reduce the requested count without permission.
- Never let a council member create more agents.

Read [runtime-adapters.md](runtime-adapters.md) when tool names or platform behavior are unclear.

## 3. Build a neutral council brief

Give every member the same factual packet:

- the exact question or decision
- desired outcome and time horizon
- supplied evidence and verified context
- constraints and non-goals
- actions the council is not authorized to take
- required response schema

Do not include the chair's preferred answer or another member's conclusions.

## 4. Assign dynamic perspectives

Choose perspectives after classifying the problem. Assign distinct lenses with low overlap. Preserve two coverage requirements across the whole council:

1. At least one member must challenge the dominant framing, evidence, or failure assumptions.
2. At least one member must connect analysis to a practical decision or test.

Examples of useful assignments include causal investigator, statistical forecaster, systems mapper, incentive analyst, adversarial reviewer, product observer, institutional analyst, ethicist, or execution designer. These are examples, not permanent seats.

For two members, combine primary-domain analysis with one opposition-and-action perspective. For three or four, separate the major lenses more cleanly.

## 5. Constrain member behavior

Make every council member advisory and read-only. Permit inspection and research that fit the original request, but prohibit edits, publication, purchases, messages, deployments, or other mutations. The chair owns any later execution.

Require each member to return:

```text
Perspective:
Core claim:
Evidence or mechanism:
Key assumptions:
Strongest objection:
Recommended action or test:
Confidence:
```

Keep members independent until every report is complete.

## 6. Synthesize without voting

The chair must compare the reports rather than concatenate them. Return:

1. **Decision frame** — the question the council actually answered.
2. **Council map** — one compact finding per perspective.
3. **Agreement** — conclusions supported through different routes.
4. **Disagreement** — conflicting assumptions, evidence, values, or time horizons.
5. **Chair's resolution** — which position currently has better support and why.
6. **Recommendation** — one decision or next experiment.
7. **Uncertainty** — the evidence most likely to change the result.

Do not use majority vote as the deciding rule. One well-supported minority finding can outweigh several repetitive opinions.
