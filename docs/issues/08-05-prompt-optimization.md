# [Notebook] 08-evaluation/05 — Prompt Optimization

<!-- issue-meta
title: "[Notebook] 08-evaluation/05 — Prompt Optimization"
labels:
  - "new notebook"
  - "module: evaluation"
  - "help wanted"
-->


---

## Notebook to build
`08-evaluation/05_prompt_optimization.ipynb`

## Summary
This notebook teaches how to **improve a prompt on purpose** using evaluation feedback instead of guesswork. You hold a golden set fixed, write several prompt **variants**, measure each one's pass rate on the set, and keep the best — an iterative loop driven by numbers, not vibes. The reader will measure 2–3 prompt variants against a golden set, rank them, and pick the winner, then read a short note on automated approaches (few-shot search, meta-prompting, tools like DSPy/OPRO). This is the payoff of the evaluation module: once quality is measurable, optimization becomes a search you can run.

## Learning objectives
By the end of this notebook the reader can:
- Frame prompt improvement as a measurable search over variants against a fixed golden set.
- Write meaningfully different prompt variants for the same task.
- Score each variant with `exact_match`/`contains_all` and rank them by pass rate.
- Select the best variant and explain why eval-driven iteration beats eyeballing; describe automated optimization at a high level.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Prompt Optimization` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the examples below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- The **optimization loop**: write variant → evaluate on golden set → record score → keep the best → repeat; stop when gains plateau.
- What makes a good **variant**: change one lever at a time where possible — instruction clarity, adding constraints/format, adding few-shot examples, reordering, specifying persona — so you can attribute score changes.
- **Measuring each variant**: run it over the identical golden set and compute a pass rate with `exact_match`/`contains_all`; compare on the *same* data.
- **Ranking and selection**: sort variants by pass rate; pick the top; note ties and inspect which cases each variant gets right (a variant can win overall but lose a case you care about).
- **Overfitting to the set**: with a tiny golden set you can "win" by luck — mention holding out a few cases or enlarging the set; don't tune the set to the prompt.
- Reproducibility: keep temperature low/fixed so score differences come from the prompt, not sampling noise.
- **Automated approaches** (brief, conceptual): few-shot example selection/search, meta-prompting (ask an LLM to propose improved prompts), and frameworks like DSPy / APE / OPRO that search prompt space against a metric — same loop, automated.
- Pitfall: chasing the aggregate number can degrade a critical case — always look at the per-case diff between the best variants.

## Worked examples to include
1. **Define the task + golden set + baseline variant** — pick a task (e.g. "extract the order ID from a support message and output just the ID"), define a ~5-case golden set, and write `PROMPT_A` (a plain instruction). Score it and print `A: pass rate X/5`.
2. **Measure 2–3 variants** — write `PROMPT_B` (adds an explicit output-format rule) and `PROMPT_C` (adds a one-shot example). Run each over the same set, collect pass rates, and print a comparison table (variant → pass rate → which cases failed).
3. **Pick the best in a loop** — a small `optimize(variants, golden_set)` that evaluates each, prints the ranking, and returns the highest-scoring prompt; print the chosen variant and its score. End with a short markdown note on automated optimization tools.

## Architecture / workflow / diagram
Include an inline ASCII/Mermaid diagram in a Markdown cell for the variant → eval → scores → pick-best loop:

```
        ┌───────────────── variants ─────────────────┐
        │  PROMPT_A      PROMPT_B      PROMPT_C        │
        └──────┬────────────┬────────────┬────────────┘
               ▼            ▼            ▼
          eval on the SAME golden set (exact_match / contains_all)
               │            │            │
             score_A      score_B      score_C
               └────────────┴────────────┘
                            ▼
                   rank & pick best ──▶ keep winner
                            │
                 (write a new variant, loop again)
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
- [ ] Runs top-to-bottom via `pytest --nbmake 08-evaluation/05_prompt_optimization.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms (prompt optimization, variant, overfitting to eval set, meta-prompting) linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the variants → eval → pick-best loop diagram
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- Yang et al., "Large Language Models as Optimizers" (OPRO) (https://arxiv.org/abs/2309.03409)
- DSPy documentation — programmatic prompt optimization (https://dspy.ai/)
- Repo helper source: `utils/eval.py` (`exact_match`, `contains_all`)
- Course glossary: `../docs/glossary.md`
