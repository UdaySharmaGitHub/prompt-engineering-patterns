# [Notebook] 08-evaluation/02 — Rubrics and Scoring

<!-- issue-meta
title: "[Notebook] 08-evaluation/02 — Rubrics and Scoring"
labels:
  - "new notebook"
  - "module: evaluation"
  - "help wanted"
-->


---

## Notebook to build
`08-evaluation/02_rubrics_and_scoring.ipynb`

## Summary
This notebook teaches how to grade **open-ended** answers, where exact-string matching is too strict because many different wordings are correct. Instead you define a **rubric** — a set of named criteria the answer should satisfy — evaluate each criterion as pass/fail, and aggregate into a score with the inline `score_rubric` helper, which returns the fraction of criteria met. The reader will score an essay-style answer against a 3-criterion rubric and learn to turn fuzzy "is this a good answer?" judgments into a reproducible number. This bridges strict golden-set grading and the LLM-as-judge approach in the next notebook.

## Learning objectives
By the end of this notebook the reader can:
- Explain when exact match fails and a rubric is the right tool.
- Write a rubric as a set of concrete, independently checkable criteria.
- Evaluate each criterion to a boolean and aggregate with `score_rubric`.
- Interpret the resulting fraction and use it to compare answers.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Rubrics and Scoring` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the examples below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- Why **exact match is too strict** for open-ended output: paraphrases, ordering, and extra detail are all valid, so string equality under-counts correct answers.
- Definition of a **rubric**: a named list of criteria, each a concrete yes/no question about the answer ("Does it state the capital city?", "Is it under 100 words?", "Does it avoid making up a source?").
- Making criteria **independently checkable** — each should be gradeable on its own without overlapping with the others.
- **Weighting** (conceptual): `score_rubric` treats all criteria equally (simple fraction); to weight, duplicate a criterion or post-process the dict. State the helper's equal-weight behavior explicitly.
- How to produce each boolean: by rule (length check, keyword presence) or by a focused `chat` call that answers one criterion with YES/NO — parse defensively.
- **Aggregation**: `score_rubric` returns `sum(values)/len(values)`; interpret 0.0–1.0 as "fraction of criteria met".
- Using rubric scores to **compare candidate answers** (higher fraction = better) and to track quality over prompt changes.
- Pitfall: vague criteria produce inconsistent grades — phrase each as a sharp yes/no; avoid "is it good?" criteria.
- Pitfall: an empty rubric scores 0.0 (helper behavior) — always include at least one criterion.

## Worked examples to include
1. **Define a 3-criterion rubric** — for an open-ended answer task (e.g. "Explain why the sky is blue in 2–3 sentences for a 10-year-old"). Criteria example: `"mentions scattering of light"`, `"avoids heavy jargon"`, `"is 2–3 sentences"`. Print the rubric.
2. **Generate an answer and score it** — call `chat` to produce the answer, evaluate each criterion (mix a rule-based check for sentence count with a focused YES/NO `chat` call for the content criteria), assemble the `dict[str,bool]`, call `score_rubric`, and print the per-criterion results plus the final fraction (e.g. `Score: 0.67`).
3. **(Optional) compare two answers** — score a strong answer and a weak answer with the same rubric and print both fractions, showing the rubric ranks them correctly.

## Architecture / workflow / diagram
Include an inline ASCII/Mermaid diagram in a Markdown cell for the rubric scoring flow:

```
  answer ─┐
          ├─▶ criterion 1? ─▶ True
  rubric ─┤   criterion 2? ─▶ False
          └─▶ criterion 3? ─▶ True
                    │
                    ▼
        score_rubric({c1:T, c2:F, c3:T}) = 2/3 = 0.67
```
(A diagram is optional for this topic; if omitted, give the numbered steps instead — but the flow above is preferred.)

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
- [ ] Runs top-to-bottom via `pytest --nbmake 08-evaluation/02_rubrics_and_scoring.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms (rubric, criterion, score_rubric, weighting) linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the rubric → per-criterion booleans → aggregated score flow
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- OpenAI, "Evals" / graders and criteria (https://platform.openai.com/docs/guides/evals)
- Repo helper source: `utils/eval.py` (`score_rubric`)
- Course glossary: `../docs/glossary.md`
