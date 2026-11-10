# [Notebook] 08-evaluation/01 — Test Cases and Golden Sets

<!-- issue-meta
title: "[Notebook] 08-evaluation/01 — Test Cases and Golden Sets"
labels:
  - "new notebook"
  - "module: evaluation"
  - "help wanted"
-->


---

## Notebook to build
`08-evaluation/01_test_cases_and_golden_sets.ipynb`

## Summary
This notebook teaches how to evaluate a prompt systematically instead of eyeballing one answer. A **golden set** is a fixed collection of input→expected-output pairs you treat as ground truth; you run a prompt over the whole set, compare each output to its expectation, and report a **pass rate**. The reader will build a small golden set (including edge cases), run a prompt across it, and tally results using the inline eval helpers (`exact_match`, `contains_all`). This is the foundation of every later evaluation lesson: once you can measure quality as a number, you can improve it on purpose.

## Learning objectives
By the end of this notebook the reader can:
- Explain what a golden set is and why fixed input→expected pairs make evaluation repeatable.
- Build a golden set that covers typical cases and deliberate edge cases.
- Run a prompt over the set and grade each output with `exact_match` and `contains_all`.
- Compute and present a pass rate and a per-case score table.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Test Cases and Golden Sets` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the examples below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- Definition of a **golden set** (a.k.a. eval set / ground-truth set): a curated list of `{input, expected}` records held fixed so results are comparable across runs.
- Why evaluate on a set, not a single example: one good answer doesn't prove the prompt is reliable; a set surfaces variance and failure modes.
- **Coverage**: include typical cases *and* edge cases — empty/odd inputs, ambiguous phrasing, inputs that should produce a specific refusal or "unknown".
- Choosing a grader: `exact_match` for tight, canonical answers (e.g. a classification label); `contains_all` for answers that must mention certain key facts but can vary in wording.
- The exact helper semantics: `exact_match` compares after `.strip().lower()` (so case/whitespace don't matter); `contains_all` requires every keyword substring to be present (case-insensitive).
- **Pass rate**: `passes / total`, reported as a fraction or percentage.
- A per-case **score table**: input (truncated), expected, prediction (truncated), grader used, pass/fail.
- Pitfall: a flaky grader gives misleading numbers — pick the grader that matches how strict the task truly is (don't use `exact_match` on free-form text).
- Pitfall: LLM nondeterminism — mention using a low temperature for reproducible eval runs if the helper allows it; keep the golden set itself frozen.

## Worked examples to include
1. **Define a golden set** — a list of ~5–6 dicts for a concrete task (e.g. "classify the sentiment of a sentence as positive/negative/neutral"), each with `input`, `expected`, and which grader to use. Include at least one edge case (e.g. a neutral/ambiguous sentence). Print the set as a table.
2. **Run the prompt over the set** — loop over the records, call `chat` with a fixed classification prompt, grade each with `exact_match` (for the label) or `contains_all` (for a keyword-style case), collect per-case results, and print the score table (input / expected / prediction / pass?).
3. **Report the pass rate** — compute `sum(passes)/len(set)` and print e.g. `Pass rate: 5/6 (83%)`, then print the failing case(s) so the reader can see what to fix.

## Architecture / workflow / diagram
Include an inline ASCII/Mermaid diagram in a Markdown cell for golden set → run prompt → compare → score table:

```
  ┌────────────── golden set ──────────────┐
  │ {input, expected, grader} × N           │
  └───────────────────┬─────────────────────┘
                      │  for each case
                      ▼
               run prompt via chat()  ──▶ prediction
                      │
                      ▼
        compare( prediction, expected )  via exact_match / contains_all
                      │  pass / fail
                      ▼
            score table + pass rate = passes / total
```

## Setup cell — define everything inline (no `utils/` import)
This notebook is **self-contained**: do **not** import from `utils/`. Paste the block(s) below into the setup cell so the whole lesson reads and runs on its own.

```python
import os
from openai import OpenAI
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())  # reads API_KEY and API_BASE_URL from your local .env

MODEL = "claude-haiku-5-5"
client = OpenAI(api_key=os.environ["API_KEY"], base_url=os.environ["API_BASE_URL"])


def user(content):
    return {"role": "user", "content": content}


def assistant(content):
    return {"role": "assistant", "content": content}


def chat(messages, system="", max_tokens=1024, **kwargs):
    """Send messages to the model and return the reply text."""
    if system:
        messages = [{"role": "system", "content": system}, *messages]
    response = client.chat.completions.create(
        model=MODEL, max_tokens=max_tokens, messages=messages, **kwargs
    )
    return response.choices[0].message.content
```

```python
def exact_match(prediction, reference):
    return prediction.strip().lower() == reference.strip().lower()


def contains_all(prediction, keywords):
    pred = prediction.lower()
    return all(kw.lower() in pred for kw in keywords)


def score_rubric(rubric):
    """Fraction of rubric criteria that are True (0.0 for an empty rubric)."""
    return sum(rubric.values()) / len(rubric) if rubric else 0.0
```

Requires only `pip install openai python-dotenv` and a local `.env` with `API_KEY` and `API_BASE_URL`.

## Acceptance criteria
- [ ] Follows the 6-part cell structure
- [ ] Runs top-to-bottom via `pytest --nbmake 08-evaluation/01_test_cases_and_golden_sets.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms (golden set, pass rate, exact_match, contains_all) linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the golden-set → compare → score-table diagram
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- OpenAI, "Evals" / evaluation guide (https://platform.openai.com/docs/guides/evals)
- Repo helper source: `utils/eval.py` (`exact_match`, `contains_all`)
- Course glossary: `../docs/glossary.md`
