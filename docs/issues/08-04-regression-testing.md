# [Notebook] 08-evaluation/04 — Regression Testing

<!-- issue-meta
title: "[Notebook] 08-evaluation/04 — Regression Testing"
labels:
  - "new notebook"
  - "module: evaluation"
  - "help wanted"
-->


---

## Notebook to build
`08-evaluation/04_regression_testing.ipynb`

## Summary
This notebook teaches **regression testing** for prompts: re-running a fixed test set after you change a prompt (or swap models) to catch quality that silently got *worse*. A change that fixes one case often breaks another; without a baseline to compare against, you can't tell. The reader will establish a baseline pass rate on a frozen test set, make a prompt change, re-run the same set, and produce a **regression report** that diffs the two runs and flags any case that went pass→fail. This turns "it seems better now" into evidence, and is how you ship prompt changes safely.

## Learning objectives
By the end of this notebook the reader can:
- Explain what a regression is and why a frozen test set is required to detect one.
- Capture a baseline run (per-case results + pass rate) before a change.
- Re-run the same set after a change and diff against the baseline.
- Produce a regression report that flags pass→fail cases (regressions) and fail→pass cases (fixes).

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Regression Testing` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the examples below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- Definition of a **regression**: a previously-passing case that fails after a change (prompt edit, model swap, parameter change).
- Why a **frozen test set** is essential: you can only measure change if the inputs/expectations stay identical between runs; never edit the set between baseline and re-run.
- **Baseline**: capture per-case pass/fail and an overall pass rate *before* the change, and store it (e.g. a dict/list in memory or a small JSON).
- **Re-run**: apply the change, run the identical set, capture the new per-case results.
- **Diffing runs**: join baseline and new results by case id; classify each as unchanged-pass, unchanged-fail, **regression (pass→fail)**, or **fix (fail→pass)**.
- **Regression report**: print the before/after pass rates and an explicit list of regressions (these block shipping) and fixes.
- Decision rule: a net pass-rate gain can still hide regressions — inspect the pass→fail list, not just the aggregate number.
- Controlling noise: use a low/fixed temperature so differences reflect the change, not sampling randomness; keep the set small but representative.
- Pitfall: changing the test set to make a failing case pass ("teaching to the test") defeats the purpose — fix the prompt, not the expectations.

## Worked examples to include
1. **Baseline run** — define a frozen test set (~5 cases) for a task (e.g. extracting a country's capital, or classifying short texts), run a first prompt (`PROMPT_V1`) with `chat`, grade each with `exact_match`/`contains_all`, store per-case results, and print the baseline score table + pass rate.
2. **Change the prompt and re-run** — define `PROMPT_V2` (a plausible "improvement", e.g. adding a format instruction) and run the *same* set, storing the new per-case results and printing the new pass rate.
3. **Regression report** — diff baseline vs new by case; print a report listing regressions (pass→fail) and fixes (fail→pass) plus the before→after pass rate (e.g. `4/5 → 4/5, 1 regression, 1 fix`), and conclude whether V2 is safe to ship.

## Architecture / workflow / diagram
Include an inline ASCII/Mermaid diagram in a Markdown cell for baseline vs new → regression report:

```
  frozen test set
        │
        ├── run PROMPT_V1 ──▶ baseline results {case: pass/fail}
        │                               │
        └── run PROMPT_V2 ──▶ new results {case: pass/fail}
                                        │
                                        ▼
                     diff by case id  (baseline vs new)
                                        │
        ┌───────────────┬──────────────┴───────────────┐
    pass→fail        fail→pass                    unchanged
   (REGRESSION!)      (fix)                       (ignore)
                                        │
                                        ▼
                       regression report + before→after rate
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
- [ ] Runs top-to-bottom via `pytest --nbmake 08-evaluation/04_regression_testing.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms (regression, baseline, frozen test set, regression report) linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the baseline-vs-new → regression-report diagram
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- OpenAI, "Evals" / regression evaluation (https://platform.openai.com/docs/guides/evals)
- Repo helper source: `utils/eval.py` (`exact_match`, `contains_all`)
- Course glossary: `../docs/glossary.md`
