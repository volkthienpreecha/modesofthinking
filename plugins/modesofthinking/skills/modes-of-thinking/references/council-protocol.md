# Council Protocol

Use a council only when independent contexts can uncover meaningfully different evidence, assumptions, or failure paths. Do not use it for routine questions, simple lookups, or work that one agent can verify directly.

Read [efficiency-protocol.md](efficiency-protocol.md) before building the brief. A council should multiply independent judgment, not duplicate context and tool traffic.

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

Build one compact evidence packet and give every member the same version:

- the exact question or decision
- desired outcome and time horizon
- supplied evidence and verified context
- source handles that let members inspect decisive evidence without copying full documents
- constraints and non-goals
- material unknowns
- actions the council is not authorized to take
- required response schema

Do not include the chair's preferred answer or another member's conclusions. Reuse this packet rather than restating the entire conversation. If members need additional research, assign non-overlapping questions or source areas instead of asking every member to repeat the same broad search.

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
Core claim: up to 3 bullets
Evidence or mechanism: up to 3 items with source handles
Key assumptions: up to 3
Strongest objection: 1
Recommended action or test: 1
Confidence:
```

Expand these defaults only when omitted evidence could change the decision. Keep members independent until every report is complete. For sequential waves, use the same frozen evidence packet unless a newly verified fact materially changes the question; if it does, give the same revision to every affected member.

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

Do not concatenate full member reports. Preserve their decisive evidence, disagreements, assumptions, and confidence. Run another tool or agent pass only for a disputed fact likely to change the recommendation, confidence, or proposed test.
