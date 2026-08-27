"""
LangSmith Lab — Media Intelligence Editorial Scoring
=====================================================
Domain: Media outlet editorial quality assessment
Dataset: 19 real outlet analyses from the Media Intelligence Agent
         (Die Zeit, BBC News, Al Jazeera, Financial Times, Le Monde,
          Der Spiegel, Reuters + their auto-selected competitors)

Lab structure
─────────────
Part 1  Setup & environment check
Part 2  Dataset creation in LangSmith
Part 3  Target function (the thing we are evaluating)
Part 4  Evaluator (LLM-as-judge correctness)
Part 5  Run evaluation experiment
Part 6  A/B comparison — gpt-4o-mini vs gpt-4o

Usage
─────
1. Copy .env.example to .env and fill in your keys
2. pip install -r requirements.txt
3. python lab_langsmith.py

The script is idempotent: re-running it skips dataset creation
if the dataset already exists and picks a fresh experiment name
each time so results accumulate rather than overwrite.
"""

# ──────────────────────────────────────────────────────────────────────────────
# PART 1 — SETUP & ENVIRONMENT
# ──────────────────────────────────────────────────────────────────────────────

import os
import json
import datetime
from dotenv import load_dotenv

load_dotenv()  # reads .env from current directory

# ── LangSmith environment variables ──────────────────────────────────────────
# LangSmith reads these automatically when you import langsmith or langchain.
# LANGCHAIN_TRACING_V2=true   → enables tracing
# LANGCHAIN_ENDPOINT          → EU: https://eu.api.smith.langchain.com
#                               US: https://api.smith.langchain.com
# LANGCHAIN_API_KEY           → your LangSmith API key
# LANGCHAIN_PROJECT           → groups all traces under one project name

os.environ.setdefault("LANGCHAIN_TRACING_V2", "true")
os.environ.setdefault("LANGCHAIN_ENDPOINT", "https://api.smith.langchain.com")
os.environ.setdefault(
    "LANGCHAIN_PROJECT", "media-intelligence-editorial-scoring"
)

# Validate required keys are present
required_env = ["LANGCHAIN_API_KEY", "OPENAI_API_KEY"]
missing = [k for k in required_env if not os.getenv(k)]
if missing:
    raise EnvironmentError(
        f"Missing required environment variables: {missing}\n"
        "Copy .env.example to .env and fill in your keys."
    )

# ── Client initialisation ─────────────────────────────────────────────────────
from langsmith import Client
from langsmith.wrappers import wrap_openai
from langsmith import traceable
from openai import OpenAI

langsmith_client = Client()

# wrap_openai patches the OpenAI client so every call it makes is
# automatically traced and logged in LangSmith — no extra code needed.
openai_client = wrap_openai(OpenAI(api_key=os.getenv("OPENAI_API_KEY")))

print("✓ LangSmith client connected")
print(f"  Project: {os.environ['LANGCHAIN_PROJECT']}")
print(f"  Endpoint: {os.environ['LANGCHAIN_ENDPOINT']}")


# ──────────────────────────────────────────────────────────────────────────────
# PART 2 — DATASET CREATION
# ──────────────────────────────────────────────────────────────────────────────

from langsmith_dataset_examples import EXAMPLES

DATASET_NAME = "media-intelligence-editorial-scoring-v1"
DATASET_DESCRIPTION = (
    "19 real editorial quality assessments from the Media Intelligence Agent. "
    "Each example is one media outlet (target or competitor). "
    "Input: outlet name, type, competitors, context summary. "
    "Reference output: 6-dimension scores (1-5 scale) + rationales. "
    "Source reports: Die Zeit, BBC News, Al Jazeera, Financial Times, "
    "Le Monde, Der Spiegel, Reuters (generated 2026-08-22). "
    "Used to evaluate and compare LLM scoring behaviour on editorial analysis tasks."
)


def create_or_get_dataset() -> str:
    """
    Creates the LangSmith dataset if it doesn't exist yet.
    Returns the dataset name (used to reference it in evaluate()).

    Why check first: LangSmith raises an error if you try to create
    a dataset with a name that already exists, so we guard against
    accidental re-runs creating duplicates.
    """
    existing = list(langsmith_client.list_datasets(dataset_name=DATASET_NAME))

    if existing:
        dataset = existing[0]
        print(f"✓ Dataset already exists: '{DATASET_NAME}' ({dataset.id})")
        example_count = langsmith_client.list_examples(dataset_id=dataset.id)
        count = sum(1 for _ in example_count)
        print(f"  Examples already uploaded: {count}")
        return DATASET_NAME

    # Create the dataset
    dataset = langsmith_client.create_dataset(
        dataset_name=DATASET_NAME,
        description=DATASET_DESCRIPTION,
    )
    print(f"✓ Created dataset: '{DATASET_NAME}' ({dataset.id})")

    # Upload examples one by one so we can track progress
    # LangSmith expects: inputs dict + outputs dict per example
    # We keep the full scores + rationales as the reference output
    # so the evaluator can compare against them later.
    uploaded = 0
    for ex in EXAMPLES:
        langsmith_client.create_example(
            dataset_id=dataset.id,
            inputs={
                "outlet_name":      ex["inputs"]["outlet_name"],
                "outlet_type":      ex["inputs"]["outlet_type"],
                "competitors":      ex["inputs"]["competitors"],
                "context_summary":  ex["inputs"]["context_summary"],
            },
            outputs={
                # Reference scores — what a correct model should produce
                "scores":           ex["outputs"]["scores"],
                # Reference rationales (None for Le Monde batch — parse failed)
                "rationales":       ex["outputs"]["rationales"],
                # Metadata useful for analysis
                "market_position":  ex["outputs"].get("market_position"),
                "trajectory":       ex["outputs"].get("trajectory"),
            },
        )
        uploaded += 1
        print(f"  Uploaded {uploaded}/{len(EXAMPLES)}: {ex['inputs']['outlet_name']}")

    print(f"✓ Dataset ready: {uploaded} examples uploaded")
    return DATASET_NAME


# ──────────────────────────────────────────────────────────────────────────────
# PART 3 — TARGET FUNCTIONS
# ──────────────────────────────────────────────────────────────────────────────
#
# A target function is what we are evaluating.
# It receives the dataset example's inputs dict and must return an outputs dict.
#
# We define TWO target functions — one per model — so we can run an A/B
# comparison in Part 6. Both use the same prompt; the only difference is
# the model string passed to the OpenAI API.
#
# The @traceable decorator is what connects this function to LangSmith.
# Every call is automatically logged as a trace in your project, including
# the inputs, outputs, latency, and token counts.

SYSTEM_PROMPT = """You are an expert media analyst specialising in editorial quality assessment.

You will be given a media outlet name, its type (TARGET = the outlet being benchmarked, 
COMPETITOR = a peer outlet), a list of competitors it is benchmarked against, and a 
context summary describing the outlet's background, ownership, and recent article output.

Your task: score this outlet across 6 editorial dimensions on a 1–5 scale and 
provide a one-sentence rationale for each score.

Scoring dimensions (score each 1.0–5.0 in 0.33 increments):
1. editorial_independence  — freedom from political/commercial ownership influence
2. coverage_breadth        — range and depth of topics covered
3. audience_trust          — reputation for accuracy, transparency, corrections
4. investigative_capacity  — dedicated investigative teams, awards, notable investigations
5. digital_positioning     — digital/podcast/social media presence and strategy
6. competitive_diff        — brand distinctiveness and editorial identity vs peers

Scoring guidance:
- 5.0: World-class, clearly best-in-class on this dimension
- 4.0: Strong, above average, few weaknesses
- 3.0: Average, meets expectations, some notable gaps
- 2.0: Below average, significant weaknesses
- 1.0: Poor, major deficiencies

Return ONLY valid JSON in exactly this structure — no markdown, no preamble:
{
  "scores": {
    "editorial_independence": <float>,
    "coverage_breadth": <float>,
    "audience_trust": <float>,
    "investigative_capacity": <float>,
    "digital_positioning": <float>,
    "competitive_diff": <float>,
    "overall": <float>
  },
  "rationales": {
    "editorial_independence": "<one sentence>",
    "coverage_breadth": "<one sentence>",
    "audience_trust": "<one sentence>",
    "investigative_capacity": "<one sentence>",
    "digital_positioning": "<one sentence>",
    "competitive_diff": "<one sentence>"
  }
}

The "overall" score is the arithmetic mean of the 6 dimension scores, rounded to 2 decimal places.
"""


def build_user_message(inputs: dict) -> str:
    """
    Formats the dataset inputs into the user message for the LLM.
    Keeping this as a standalone function makes it easy to inspect
    what the model actually receives.
    """
    competitors_str = ", ".join(inputs["competitors"]) if inputs["competitors"] else "none specified"
    return (
        f"Outlet name: {inputs['outlet_name']}\n"
        f"Outlet type: {inputs['outlet_type']}\n"
        f"Benchmarked against: {competitors_str}\n\n"
        f"Context:\n{inputs['context_summary']}"
    )


def call_model(inputs: dict, model: str, temperature: float = 0) -> dict:
    """
    Core LLM call shared by both target functions.
    Returns the parsed JSON output or an error dict if parsing fails.

    temperature=0 gives deterministic scoring (baseline).
    temperature=0.7 introduces variability — used in the A/B run to test
    whether higher randomness degrades score consistency and rationale quality,
    which is a meaningful question because the original agent scored at
    mixed temperatures (0.1 / 0.5 / 0.9).
    """
    response = openai_client.chat.completions.create(
        model=model,
        temperature=temperature,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user",   "content": build_user_message(inputs)},
        ],
    )

    raw = response.choices[0].message.content.strip()

    try:
        parsed = json.loads(raw)
        return parsed
    except json.JSONDecodeError:
        # If the model returns markdown fences, strip them and retry
        cleaned = raw.replace("```json", "").replace("```", "").strip()
        try:
            return json.loads(cleaned)
        except json.JSONDecodeError:
            # Return a structured error so the evaluator can handle it
            return {
                "error": "JSON parse failed",
                "raw_output": raw,
                "scores": None,
                "rationales": None,
            }


@traceable(name="score-outlet-gpt4o-mini")
def target_gpt4o_mini(inputs: dict) -> dict:
    """
    Target function A: gpt-4o-mini
    Fast, cheap, good baseline. This is what the original
    Media Intelligence Agent used for scoring.
    """
    return call_model(inputs, model="gpt-4o-mini")


@traceable(name="score-outlet-gpt4o-mini-temp07")
def target_gpt4o_mini_temp07(inputs: dict) -> dict:
    """
    Target function B: gpt-4o-mini at temperature 0.7
    Same model as the baseline, but with higher randomness.
    Tests whether temperature affects scoring consistency and rationale quality.
    This mirrors how the original Media Intelligence Agent worked — it ran
    three evaluations at temperatures 0.1, 0.5, and 0.9 and averaged them.
    """
    return call_model(inputs, model="gpt-4o-mini", temperature=0.7)


# ──────────────────────────────────────────────────────────────────────────────
# PART 4 — EVALUATOR
# ──────────────────────────────────────────────────────────────────────────────
#
# LangSmith evaluators are functions with this signature:
#   evaluator(inputs, outputs, reference_outputs) -> dict
#
# - inputs:            the dataset example's inputs (outlet context)
# - outputs:           what the target function returned
# - reference_outputs: the expected answer from the dataset
#
# We implement TWO evaluators:
#
# 1. score_closeness  — numerical: how close are the model's scores to
#                       the reference scores? Returns a 0–1 metric.
#                       This works even when rationales are missing.
#
# 2. rationale_quality — LLM-as-judge: asks gpt-4o-mini to rate whether
#                        the model's rationales are appropriate given the
#                        context. Returns a 0–1 score + reasoning.
#                        Only runs when reference rationales exist.


def score_closeness(inputs: dict, outputs: dict, reference_outputs: dict) -> dict:
    """
    Evaluator 1: Numerical score closeness.

    Computes the mean absolute error between the model's 6 dimension scores
    and the reference scores, then converts to a 0–1 closeness metric.

    Why MAE on a 1–5 scale: an error of 0.33 (one scoring step) is
    acceptable; an error of 2.0 (four steps) is a significant miss.
    We normalise by the max possible error (4.0) so the metric reads
    as a proportion of quality.

    Returns:
        key:   "score_closeness"
        score: float 0–1 (1.0 = perfect match)
        comment: breakdown of per-dimension errors
    """
    DIMENSIONS = [
        "editorial_independence",
        "coverage_breadth",
        "audience_trust",
        "investigative_capacity",
        "digital_positioning",
        "competitive_diff",
    ]

    ref_scores = reference_outputs.get("scores", {})
    pred_scores = (outputs or {}).get("scores", {})

    if not pred_scores or not ref_scores:
        return {
            "key": "score_closeness",
            "score": 0.0,
            "comment": "Could not compute: missing scores in output or reference.",
        }

    errors = []
    breakdown = []
    for dim in DIMENSIONS:
        ref_val  = ref_scores.get(dim, {})
        pred_val = pred_scores.get(dim)

        # Reference stores {"score": 4.0, "alpha": ..., "agreement": ...}
        ref_score = ref_val.get("score") if isinstance(ref_val, dict) else ref_val

        if ref_score is None or pred_val is None:
            continue

        abs_error = abs(float(ref_score) - float(pred_val))
        errors.append(abs_error)
        breakdown.append(f"{dim}: ref={ref_score} pred={pred_val} err={abs_error:.2f}")

    if not errors:
        return {
            "key": "score_closeness",
            "score": 0.0,
            "comment": "No valid dimension pairs found to compare.",
        }

    mae = sum(errors) / len(errors)
    # Max possible error on a 1–5 scale is 4.0
    closeness = max(0.0, 1.0 - (mae / 4.0))

    return {
        "key":     "score_closeness",
        "score":   round(closeness, 4),
        "comment": f"MAE={mae:.3f} | " + " | ".join(breakdown),
    }


def rationale_quality(inputs: dict, outputs: dict, reference_outputs: dict) -> dict:
    """
    Evaluator 2: LLM-as-judge for rationale quality.

    Uses gpt-4o-mini to assess whether the model's rationale for each
    dimension score is:
      - Factually grounded in the outlet context provided
      - Appropriately matched to the score given
      - Concise and professional

    Returns:
        key:   "rationale_quality"
        score: float 0–1
        comment: the judge's reasoning
    """
    ref_rationales = reference_outputs.get("rationales")
    pred_rationales = (outputs or {}).get("rationales")
    pred_scores     = (outputs or {}).get("scores")

    # Skip if model failed to produce output
    if not pred_rationales or not pred_scores:
        return {
            "key":     "rationale_quality",
            "score":   0.0,
            "comment": "Skipped: model output missing rationales or scores.",
        }

    judge_prompt = f"""You are evaluating the quality of rationales produced by an AI media analyst.

OUTLET CONTEXT (what the AI was given):
{inputs.get('context_summary', 'No context provided.')}
Outlet: {inputs.get('outlet_name')}

AI-GENERATED SCORES AND RATIONALES:
{json.dumps(pred_rationales, indent=2)}

SCORES:
{json.dumps(pred_scores, indent=2)}

Evaluate the rationales on these three criteria:
1. Grounded: Does each rationale reference specific facts from the context?
2. Score-matched: Does the rationale appropriately justify the numeric score?
3. Professional: Is it concise, clear, and appropriate for a media intelligence brief?

Return ONLY valid JSON:
{{
  "score": <float 0.0–1.0>,
  "reasoning": "<2–3 sentences explaining your rating>"
}}

Scoring guide:
  0.9–1.0: All rationales are grounded, well-matched to scores, and professional
  0.7–0.9: Most rationales are good; minor issues in 1–2 dimensions
  0.5–0.7: Several rationales are generic or weakly matched to context
  0.0–0.5: Rationales are mostly ungrounded, hallucinated, or inappropriate
"""

    response = openai_client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0,
        messages=[{"role": "user", "content": judge_prompt}],
    )

    raw = response.choices[0].message.content.strip()
    try:
        result = json.loads(raw.replace("```json", "").replace("```", "").strip())
        return {
            "key":     "rationale_quality",
            "score":   float(result.get("score", 0.0)),
            "comment": result.get("reasoning", ""),
        }
    except (json.JSONDecodeError, ValueError):
        return {
            "key":     "rationale_quality",
            "score":   0.0,
            "comment": f"Judge parse failed. Raw output: {raw[:300]}",
        }


# ──────────────────────────────────────────────────────────────────────────────
# PART 5 — RUN EVALUATION (gpt-4o-mini baseline)
# ──────────────────────────────────────────────────────────────────────────────

def run_baseline_evaluation(dataset_name: str) -> dict:
    """
    Runs the baseline evaluation using gpt-4o-mini as the target model.

    experiment_prefix: appears in LangSmith UI as the experiment name.
    max_concurrency: how many examples to process in parallel.
                     Keep low (2–3) to avoid OpenAI rate limit errors.

    Returns the results object from LangSmith.
    """
    timestamp = datetime.datetime.now().strftime("%Y%m%d-%H%M")
    experiment_prefix = f"gpt4o-mini-baseline-{timestamp}"

    print(f"\n── Running baseline evaluation: {experiment_prefix}")
    print(f"   Dataset:  {dataset_name}")
    print(f"   Model:    gpt-4o-mini")
    print(f"   Examples: 19")

    results = langsmith_client.evaluate(
        target_gpt4o_mini,
        data=dataset_name,
        evaluators=[score_closeness, rationale_quality],
        experiment_prefix=experiment_prefix,
        max_concurrency=2,
        metadata={
            "model":      "gpt-4o-mini",
            "temperature": 0,
            "lab":        "langsmith-media-intelligence",
        },
    )

    print(f"✓ Baseline evaluation complete: {experiment_prefix}")
    return results


# ──────────────────────────────────────────────────────────────────────────────
# PART 6 — A/B COMPARISON: gpt-4o-mini temp=0 vs gpt-4o-mini temp=0.7
# ──────────────────────────────────────────────────────────────────────────────
#
# Same model, different temperature. LangSmith groups both experiments
# side-by-side in the UI automatically.
#
# What we are measuring:
#   - score_closeness: does higher temperature drift scores away from reference?
#   - rationale_quality: does higher temperature produce better or worse rationales?
#   - cost & latency: should be identical (same model, same prompt length)
#
# Why this matters for this domain: the original Media Intelligence Agent
# ran scoring at temperatures 0.1, 0.5, and 0.9 deliberately, treating
# the spread as a proxy for inter-rater disagreement. This experiment
# tests whether a single high-temperature call degrades quality vs a
# deterministic one.

def run_ab_evaluation(dataset_name: str) -> dict:
    """
    Runs the temperature=0.7 comparison experiment.
    Same model, dataset, and evaluators as baseline — only temperature differs.
    """
    timestamp = datetime.datetime.now().strftime("%Y%m%d-%H%M")
    experiment_prefix = f"gpt4o-mini-temp07-comparison-{timestamp}"

    print(f"\n── Running A/B evaluation: {experiment_prefix}")
    print(f"   Dataset:     {dataset_name}")
    print(f"   Model:       gpt-4o-mini")
    print(f"   Temperature: 0.7")
    print(f"   Examples:    19")

    results = langsmith_client.evaluate(
        target_gpt4o_mini_temp07,
        data=dataset_name,
        evaluators=[score_closeness, rationale_quality],
        experiment_prefix=experiment_prefix,
        max_concurrency=2,
        metadata={
            "model":       "gpt-4o-mini",
            "temperature": 0.7,
            "lab":         "langsmith-media-intelligence",
        },
    )

    print(f"✓ A/B evaluation complete: {experiment_prefix}")
    return results


# ──────────────────────────────────────────────────────────────────────────────
# PART 7 — RESULTS ANALYSIS
# ──────────────────────────────────────────────────────────────────────────────

def print_results_summary(results, model_label: str):
    """
    Prints a quick summary of evaluation results to the console.
    The full results are in LangSmith UI — this is just a sanity check.
    """
    print(f"\n── Results: {model_label} ──────────────────────────────────────")

    try:
        # results is iterable; each item is one example's result
        rows = list(results)
        if not rows:
            print("  No results returned.")
            return

        score_closeness_vals = []
        rationale_quality_vals = []

        for row in rows:
            # Each row has evaluation_results keyed by evaluator name
            evals = row.get("evaluation_results", {}).get("results", [])
            for ev in evals:
                if ev.get("key") == "score_closeness" and ev.get("score") is not None:
                    score_closeness_vals.append(ev["score"])
                if ev.get("key") == "rationale_quality" and ev.get("score") is not None:
                    rationale_quality_vals.append(ev["score"])

        if score_closeness_vals:
            avg_sc = sum(score_closeness_vals) / len(score_closeness_vals)
            print(f"  score_closeness   avg={avg_sc:.3f}  "
                  f"min={min(score_closeness_vals):.3f}  "
                  f"max={max(score_closeness_vals):.3f}  "
                  f"n={len(score_closeness_vals)}")

        if rationale_quality_vals:
            avg_rq = sum(rationale_quality_vals) / len(rationale_quality_vals)
            print(f"  rationale_quality avg={avg_rq:.3f}  "
                  f"min={min(rationale_quality_vals):.3f}  "
                  f"max={max(rationale_quality_vals):.3f}  "
                  f"n={len(rationale_quality_vals)}")

        print(f"  Total examples processed: {len(rows)}")

    except Exception as e:
        print(f"  Could not parse results for summary: {e}")
        print("  (Full results are visible in the LangSmith UI)")


# ──────────────────────────────────────────────────────────────────────────────
# MAIN — run everything in sequence
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("\n" + "=" * 65)
    print("  LangSmith Lab — Media Intelligence Editorial Scoring")
    print("=" * 65 + "\n")

    # Step 1: Create or verify dataset
    dataset_name = create_or_get_dataset()

    # Step 2: Run baseline evaluation (gpt-4o-mini)
    baseline_results = run_baseline_evaluation(dataset_name)
    print_results_summary(baseline_results, "gpt-4o-mini (baseline)")

    # Step 3: Run A/B comparison (gpt-4o-mini temp=0.7)
    ab_results = run_ab_evaluation(dataset_name)
    print_results_summary(ab_results, "gpt-4o-mini temp=0.7 (comparison)")

    print("\n" + "=" * 65)
    print("  All runs complete.")
    print(f"  View results in LangSmith:")
    print(f"  https://smith.langchain.com/projects/{os.environ['LANGCHAIN_PROJECT']}")
    print("=" * 65 + "\n")
