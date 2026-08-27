# LangSmith Lab — Media Intelligence Editorial Scoring

## Domain

Media outlet editorial quality assessment. The dataset comes from the
**Media Intelligence Agent** (Ironhack AI Engineering Module 3 capstone)
— a real system that benchmarks news outlets across 6 editorial dimensions
using a multi-model consensus scoring framework.

## Dataset

19 real outlet analyses extracted from 7 report runs (2026-08-22):

| Report anchor | Competitors | Outlets with rationales |
|---|---|---|
| Die Zeit | Der Spiegel, Süddeutsche Zeitung | ✓ all 3 |
| BBC News | ITV News, Sky News | ✓ all 3 |
| Al Jazeera | BBC Arabic, France 24 Arabic | ✓ all 3 |
| Financial Times | The Economist, Wall Street Journal | ✓ all 3 |
| Le Monde | Libération, Le Figaro | ✗ parse failed (scores valid) |
| Der Spiegel | Die Zeit, Süddeutsche Zeitung | ✓ all 3 |
| Reuters | Associated Press, Bloomberg | ✓ all 3 |

**Score range:** 2.17 (France 24 Arabic) to 4.28 (Associated Press)
**6 scoring dimensions:** Editorial Independence · Coverage Breadth · Audience Trust · Investigative Capacity · Digital Positioning · Competitive Differentiation

## File map

```
lab_langsmith/
├── lab_langsmith.py              # Main script — run this
├── langsmith_dataset_examples.py # 19 structured examples (the raw data)
├── requirements.txt
├── .env.example                  # Copy to .env and fill in keys
├── README.md
├── evaluation_summary.md         # Lab Part 5 deliverable
└── optimization_summary.md       # Lab Optional Part 2 deliverable
```

## How to run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set up environment
cp .env.example .env
# Edit .env with your LangSmith API key and OpenAI API key

# 3. Run everything
python lab_langsmith.py
```

The script runs in sequence:
1. Creates the LangSmith dataset (skips if it already exists)
2. Runs baseline evaluation with `gpt-4o-mini` at temperature=0
3. Runs A/B comparison with `gpt-4o-mini` at temperature=0.7
4. Prints a results summary to the console

Full results and traces are in the LangSmith UI under the project
`media-intelligence-editorial-scoring`.

## What each part evaluates

**Target function:** Given outlet name + context summary, produce 6 dimension
scores (1–5) and a one-sentence rationale per dimension.

**Evaluator 1 — `score_closeness`:** Computes mean absolute error between
the model's scores and the reference scores from the real reports, converted
to a 0–1 closeness metric. Works on all 19 examples.

**Evaluator 2 — `rationale_quality`:** LLM-as-judge (gpt-4o-mini) rates
whether the model's rationales are grounded in the context, matched to the
scores, and professionally written. Returns 0–1 + reasoning. Runs on the
16 examples that have reference rationales.

## A/B comparison

`gpt-4o-mini temperature=0` vs `gpt-4o-mini temperature=0.7` on the same
dataset and evaluators. The question: does higher temperature degrade scoring
consistency or rationale quality on a structured editorial analysis task?

**Results:**

| Experiment | rationale_quality | score_closeness | P50 Latency |
|---|---|---|---|
| gpt-4o-mini temp=0 (baseline) | 0.83 | 0.91 | 2.81s |
| gpt-4o-mini temp=0.7 (A/B) | 0.81 | 0.91 | 2.96s |

Score closeness is identical at both temperatures. Rationale quality drops
slightly (0.83 → 0.81) at higher temperature. Cost and latency are equivalent.
Temperature=0 is the right choice for production scoring tasks with a clear rubric.

## LangSmith links

- Dataset: `media-intelligence-editorial-scoring-v1`
- Project: `media-intelligence-editorial-scoring`
- URL: https://smith.langchain.com (log in and navigate to the project)
