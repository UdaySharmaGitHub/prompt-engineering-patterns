# [Notebook] 01-single-turn/06 — Negative Prompting

<!-- issue-meta
title: "[Notebook] 01-single-turn/06 — Negative Prompting"
labels:
  - "new notebook"
  - "module: single-turn"
  - "good first issue"
-->


---

## Notebook to build
`01-single-turn/06_negative_prompting.ipynb`

## Summary
This notebook covers **negative prompting**: telling the model what *not* to do, say, or include. Readers learn that negative constraints are useful but fragile — models follow positive instructions more reliably than negative ones — and practice the key skill of reframing a "do not" as a "do". It sharpens the reader's instruction-writing from the earlier clear-instructions lesson.

## Learning objectives
By the end of this notebook the reader can:
- Define negative prompting and give common use cases
- Explain why models handle positive instructions more reliably than negatives
- Rephrase a negative constraint as an equivalent positive instruction
- Compare a "do not" prompt against its positive reframe

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Negative Prompting` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the specific examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- **Definition**: negative prompting = explicitly stating what the model must avoid. Link: [negative prompting](../docs/glossary.md#negative-prompting).
- **Common use cases**: excluding a topic/word, avoiding a format (e.g. "no markdown"), suppressing disclaimers or apologies, steering away from a style.
- **Why positives are more reliable**: naming a thing to avoid still puts it in context and can paradoxically make it more salient; positive instructions give the model a concrete target instead.
- **Reframing negatives as positives**: "do not be verbose" → "answer in one sentence"; "don't use jargon" → "use plain language a beginner understands"; "don't mention competitors" → "discuss only our product".
- **When negatives are unavoidable**: hard exclusions (a banned word, a forbidden claim) still need an explicit "do not", ideally paired with a positive alternative.
- **Combine with constraints**: pair the negative with an allowed-set or format constraint so the model has somewhere to go.
- Pitfall: long lists of "don'ts" are hard for the model to track; prefer a few positive rules over many prohibitions.

## Worked examples to include
1. **A "do not mention X" prompt** — `Describe the iPhone. Do not mention price, and do not mention Android.`; print the reply and check (by eye or with a substring test) whether the forbidden terms leaked.
2. **Positive reframe comparison** — take a negative prompt like `Write about remote work. Don't be negative and don't be long.` and its positive reframe `Write 2 upbeat sentences about remote work.`; run both, print both, and compare which followed the intent more reliably.
3. *(Optional)* **Hard exclusion paired with a positive** — `Explain a thunderstorm for kids. Never use the word "danger"; instead use "be careful".`; print the reply to show pairing a ban with an alternative.

## Architecture / workflow / diagram
Text workflow only. Steps to show in a Markdown cell:
1. Write the constraint as a negative ("do not ...").
2. Run it; inspect whether the forbidden content still appears.
3. Reframe the negative as a positive target.
4. Re-run and compare reliability.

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
- [ ] Runs top-to-bottom via `pytest --nbmake 01-single-turn/06_negative_prompting.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the diagram / workflow described above
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- OpenAI prompt engineering guide — *Say what to do instead of what not to do* — https://platform.openai.com/docs/guides/prompt-engineering
- Course glossary: [Negative prompting](../docs/glossary.md#negative-prompting)
