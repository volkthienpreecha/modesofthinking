# Context and Tool Efficiency Protocol

Use this protocol to leave more of the working context available for reasoning. It optimizes retrieval, tool traffic, and handoffs; it does not replace analysis with shorter prose.

## 1. Allocate the budget deliberately

Protect context for the work most likely to change the answer:

- defining the real question and success condition
- comparing credible explanations or options
- checking decisive evidence
- exposing assumptions and uncertainty
- resolving disagreements
- synthesizing a decision or experiment
- verifying the final result

Remove low-value consumption: repeated instructions, duplicated evidence, broad dumps, ornamental personas, verbose tool logs, and multiple agents performing the same search.

Match effort to stakes. A low-stakes reversible choice should not trigger a research campaign. A consequential or irreversible decision should not be compressed merely to minimize tokens.

## 2. Retrieve progressively

Use three stages whenever a source set is large:

1. **Locate:** Search indexes, filenames, symbols, headings, metadata, or summaries. Return identifiers and short descriptors.
2. **Narrow:** Inspect the most relevant snippets, ranges, records, or surrounding context.
3. **Open:** Fetch full detail only for the sources that survived filtering.

Start with the smallest range or result limit likely to answer the question, then widen when evidence is incomplete or contradictory. Prefer one batch fetch for several known items over repeated single-item calls.

Keep stable source handles such as URLs, record IDs, filenames, line numbers, commit IDs, or query parameters. A summary without provenance saves tokens now but forces retrieval again later.

## 3. Choose the right tool pattern

When the runtime supports these patterns:

- **Discover or defer tools:** Load only the relevant tool namespace or definition instead of placing the entire catalog in context.
- **Call directly:** Use for one lookup, adaptive search, semantic judgment between steps, approval-sensitive work, writes, and final evidence that must remain inspectable.
- **Batch or parallelize:** Use for independent read-only queries with known inputs. Do not parallelize steps that depend on earlier results or could create conflicting changes.
- **Orchestrate programmatically:** Use for predictable loops, joins, filtering, or aggregation across several tools when the runtime can return one small structured result. Keep high-stakes evidence, errors, and source references visible to the chair.

Ask tools for compact, schema-shaped output. Select needed fields and impose useful limits rather than retrieving everything and trimming it afterward. Never let token efficiency bypass authorization, safety checks, or a tool's required validation path.

## 4. Maintain a compact evidence ledger

For tool-heavy work, maintain a small internal ledger instead of repeatedly rereading raw output:

```text
ID | decision-relevant claim | status | source handle | confidence or caveat
```

Use the reasoning-hygiene statuses from the main skill: observed, inferred, assumed, valued, and unknown. Record only claims that affect the conclusion, confidence, risk, or next action.

Reuse a ledger entry when the source and underlying state have not changed. Recheck it when the fact is time-sensitive, the environment changed, another source contradicts it, or final verification requires fresh evidence.

## 5. Compress at phase boundaries

After discovery, research, delegation, or testing, carry forward a decision checkpoint containing:

- objective and success condition
- user constraints and authorization boundaries
- verified facts with source handles
- leading explanations or options
- material assumptions and unknowns
- strongest contrary evidence or disagreement
- current confidence
- next decision-changing query or action

Discard duplicated excerpts, discarded search results, tool boilerplate, and narration of already completed work. Preserve exact error text, edge cases, exceptions, and provenance when they may affect diagnosis or verification.

Where prompt caching exists, keep stable instructions and response schemas stable, and place task-specific evidence in the variable portion. Treat caching as an optional runtime optimization, never as a correctness requirement.

## 6. Make councils share evidence, not conclusions

Before spawning members, the chair creates one compact, neutral evidence packet containing the question, outcome, constraints, verified facts, source handles, unknowns, and authorization boundary. Send the same packet to every member. Add only the member's distinct lens assignment.

If more research is needed, assign non-overlapping research questions or source areas. Do not pay several agents to repeat the same broad search. Keep their interpretations independent: members must not see one another's conclusions before reporting.

Default member reports to:

```text
Perspective: one line
Core claim: up to 3 bullets
Evidence or mechanism: up to 3 items with source handles
Key assumptions: up to 3
Strongest objection: 1
Recommended action or test: 1
Confidence: calibrated label or range
```

Expand these bounds only when omitted evidence could change the decision. The chair synthesizes claims and disagreements instead of concatenating reports. Run a second research pass only for a disputed fact that could change the recommendation, confidence, or experiment.

For sequential waves, freeze the same evidence packet for all members unless a newly verified fact materially changes the question. If it does, disclose the update and give every affected member the same revision.

## 7. Use decision-based stopping rules

Stop retrieval or delegation when all of these are true:

- the main decision or question is answerable
- the strongest credible alternative has been considered
- material claims have adequate evidence or are labeled as assumptions
- another tool call is unlikely to change the decision, confidence band, or next test
- requested verification is complete

Continue when a required source is missing, a high-impact disagreement remains cheaply testable, fresh state could invalidate the evidence, or the result has not passed the relevant verification.

Judge the protocol by outcome quality as well as efficiency: fewer repeated reads, smaller irrelevant outputs, fewer duplicate searches, preserved provenance, and no decline in decision quality or validation coverage. Do not publish numerical token-savings claims without measurements from the actual runtime and task set.
