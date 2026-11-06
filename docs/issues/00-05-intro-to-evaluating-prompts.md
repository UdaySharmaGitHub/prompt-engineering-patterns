# [Notebook] 00-fundamentals/05 — Intro to Evaluating Prompts

<!-- issue-meta
title: "[Notebook] 00-fundamentals/05 — Intro to Evaluating Prompts"
labels:
  - "new notebook"
  - "module: fundamentals"
  - "good first issue"
-->


---

## Notebook to build
`00-fundamentals/05_intro_to_evaluating_prompts.ipynb`

## Summary
This notebook introduces the habit that separates reliable prompting from guesswork: **evaluating** outputs instead of eyeballing them. Readers learn why evaluation matters, the difference between manual and automated checks, and write their first automated checks using the shared `utils/eval` helpers `exact_match` and `contains_all`. It establishes the pass/fail workflow that the whole evaluation module (08) later builds on.

## Learning objectives
By the end of this notebook the reader can:
- Explain why prompt changes should be judged against checks, not vibes
- Distinguish manual review from automated evaluation and know when each fits
- Use `exact_match` and `contains_all` to turn an output into a pass/fail result
- Structure a tiny prompt → output → check → pass/fail loop they can reuse

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Intro to Evaluating Prompts` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the specific examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- **Why evaluate**: LLMs are non-deterministic and prompts are easy to break; without checks you cannot tell whether a change helped or hurt.
- **Manual evaluation**: a human reads outputs — flexible and good for open-ended quality, but slow, subjective, and not repeatable.
- **Automated evaluation**: code checks each output against a rule — fast, repeatable, and CI-friendly, but only as good as the rule.
- **Exact match**: output must equal the reference string (case/whitespace-normalized). Best for tasks with one correct short answer (labels, yes/no, a number).
- **Contains-all checks**: output must include every required keyword/substring. Best when the answer must mention certain facts but wording is free.
- **Pass/fail**: each check returns a boolean; a suite is the fraction that pass.
- **First use of `utils/eval` helpers**: `exact_match(prediction, reference)` and `contains_all(prediction, keywords)` — explain their exact signatures and that they normalize case and surrounding whitespace.
- Pitfall: exact match is brittle for free-form text (a correct answer phrased differently fails); contains-all can pass on an answer that also says something wrong — choose the check that matches the task.

## Worked examples to include
1. **Exact match on a constrained task** — prompt the model to classify sentiment and return only one word: `Classify the sentiment as exactly one word, "positive" or "negative": "I love this!"`. Call `chat()`, then `exact_match(reply, "positive")`; print the reply and the boolean.
2. **Contains-all on a factual answer** — ask `Name the three primary colors.`; check `contains_all(reply, ["red", "blue", "yellow"])`; print the reply and the boolean, showing wording can vary while the check still passes.
3. *(Optional)* **A failing check** — deliberately run exact_match against a wrong reference (or contains_all with a keyword the model omits) and print `False`, to show what a failure looks like and why the check caught it.

## Architecture / workflow / diagram
Include a Markdown cell with the evaluation loop:

```text
   prompt ──▶ chat() ──▶ output ──▶ check ──▶ pass / fail
                                    │             │
                     exact_match()──┘             └─▶ aggregate (e.g. 2/3 passed)
                     contains_all()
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
- [ ] Runs top-to-bottom via `pytest --nbmake 00-fundamentals/05_intro_to_evaluating_prompts.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the diagram / workflow described above
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- Course helper source: `utils/eval.py` (`exact_match`, `contains_all`, `score_rubric`)
- Forward reference: `08-evaluation/` module for deeper evaluation patterns
- Course glossary: [LLM-as-judge](../docs/glossary.md#llm-as-judge) (a later, more advanced evaluation method)
