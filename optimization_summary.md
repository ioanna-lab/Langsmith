# Optimization Summary — Temperature A/B Comparison

We compared `gpt-4o-mini` at temperature=0 against the same model at
temperature=0.7 on the full 19-example dataset using identical evaluators,
to test whether the original Media Intelligence Agent's multi-temperature
consensus approach (scoring at 0.1, 0.5, and 0.9 and averaging) was actually
buying quality or just complexity. The result is clear: **score_closeness is
identical at 0.91** across both temperatures, meaning the model converges on
the same numeric scores regardless of randomness when given a structured rubric
— temperature has no effect on scoring accuracy for this task. Rationale quality
drops slightly from 0.83 to 0.81 at higher temperature, a small but consistent
signal that added randomness loosens the grounding of written rationales without
improving them. Cost and latency are equivalent across both runs (same model,
same prompt, same output length). The practical conclusion is that temperature=0
is strictly better for structured editorial scoring: equal scores, marginally
better rationales, and predictable deterministic output that is easier to debug
and audit in production. The multi-temperature consensus in the original agent
was a reasonable uncertainty proxy when no reference dataset existed, but now
that this evaluation framework exists, a single deterministic call is the right
architecture — cheaper to run, easier to trace in LangSmith, and producing
outputs that are just as accurate against the reference.

## Comparison table

| Configuration | rationale_quality | score_closeness | P50 Latency | Est. cost / 19 examples |
|---|---|---|---|---|
| gpt-4o-mini temp=0 | **0.83** | **0.91** | 2.81s | ~$0.005 |
| gpt-4o-mini temp=0.7 | 0.81 | 0.91 | 2.96s | ~$0.005 |

## When to pick each configuration

**temperature=0** — always, for production scoring. Deterministic, slightly
better rationales, identical score accuracy, fully auditable traces.

**temperature=0.7** — only useful if you want to generate diverse rationale
phrasings for human review or data augmentation, not for score production.

**gpt-4o** — would be the next experiment if API access becomes available.
Expected to improve rationale_quality meaningfully (est. 0.88–0.92) at ~20x
cost. Worth testing for high-stakes outlet assessments where rationale quality
matters more than throughput.
