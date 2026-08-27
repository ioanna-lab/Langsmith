# Evaluation Summary — Media Intelligence Editorial Scoring

We evaluated a custom LLM scoring pipeline against 19 real editorial quality
assessments produced by the Media Intelligence Agent — a capstone system that
benchmarks news outlets across 6 dimensions (Editorial Independence, Coverage
Breadth, Audience Trust, Investigative Capacity, Digital Positioning,
Competitive Differentiation) on a 1–5 scale. The dataset was extracted from 7
real report runs covering outlets including BBC News, Al Jazeera, Financial
Times, Reuters, and their auto-selected competitors, giving a score range of
2.17 (France 24 Arabic) to 4.28 (Associated Press) and meaningful variety in
difficulty. The target function prompted `gpt-4o-mini` at temperature=0 to
reproduce the same structured scoring given only the outlet name and a context
summary, evaluated by two LangSmith evaluators: `score_closeness` (mean
absolute error between predicted and reference scores, converted to 0–1) and
`rationale_quality` (LLM-as-judge rating whether rationales are grounded,
score-matched, and professional). The baseline run achieved **score_closeness
0.91** and **rationale_quality 0.83** across all 19 examples, with total cost
of $0.0048 and median latency of 3.09s per example. The primary failure pattern
was on Al Jazeera (rationale_quality 0.70), the most structurally complex case
in the dataset — a state-owned outlet with a split profile (editorial
independence score 2.33 vs coverage and investigative scores of 4.0), where the
model defaulted to generic rationales rather than engaging with the tension
between ownership and editorial output. The main limitation is that reference
scores were themselves produced by an LLM consensus system, not human experts,
so `score_closeness` measures consistency with a prior model rather than ground
truth. The key recommendation is to use temperature=0 for production scoring
(see optimization summary) and to add harder edge cases — more state-owned or
ideologically complex outlets — to stress-test rationale grounding.

## Key metrics

| Evaluator | Avg | Min | Max |
|---|---|---|---|
| score_closeness | 0.91 | 0.80 | 0.98 |
| rationale_quality | 0.83 | 0.70 | 0.90 |

| Run | Examples | Total cost | P50 latency | Error rate |
|---|---|---|---|---|
| gpt-4o-mini temp=0 | 19/19 | $0.0048 | 3.09s | 0% |
