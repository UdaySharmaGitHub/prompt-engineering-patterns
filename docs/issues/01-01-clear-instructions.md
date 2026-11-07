# [Notebook] 01-single-turn/01 — Clear Instructions

<!-- issue-meta
title: "[Notebook] 01-single-turn/01 — Clear Instructions"
labels:
  - "new notebook"
  - "module: single-turn"
  - "good first issue"
-->


---

## Notebook to build
`01-single-turn/01_clear_instructions.ipynb`

## Summary
This notebook teaches the single highest-leverage prompting skill: writing clear, specific instructions. Readers see how vague prompts force the model to guess at format, length, and audience — and how adding those specifications produces output you can actually use. It is the foundation for every single-turn technique that follows.

## Learning objectives
By the end of this notebook the reader can:
- Explain why specificity improves LLM output
- Specify format, length, and audience explicitly in a prompt
- Rewrite a vague prompt into a precise one and compare the results
- Recognize the common ambiguities that cause unhelpful answers

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Clear Instructions` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the specific examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- **Specificity**: the model cannot read your mind; unstated requirements get filled with generic defaults.
- **Explicit format**: say whether you want a list, a table, JSON, a single sentence, Markdown, etc.
- **Explicit length**: give a word/sentence/bullet count or range instead of "short" or "detailed".
- **Explicit audience**: naming the reader (a 5-year-old, a CFO, a Python beginner) controls vocabulary and depth.
- **Task vs context vs constraints**: separate what to do, the input to work on, and the rules for the answer.
- **Vague-vs-clear comparison**: the same task yields very different quality depending on specificity.
- Pitfall: over-specifying trivial things wastes tokens; specify what actually matters for the use case.
- Pitfall: contradictory instructions ("one sentence, with full detail") confuse the model — keep constraints consistent.

## Worked examples to include
1. **Vague vs precise, same task** — run `user('Tell me about dogs.')`, then run a precise version: `user('Write exactly 3 bullet points about caring for a puppy, for a first-time owner, each under 15 words.')`. Print both and point out the difference in usability.
2. **Specifying format** — ask for a country's facts first as free text, then as `Return a Markdown table with columns Capital, Population, Currency for Japan.`; print both to show format control.
3. *(Optional)* **Specifying audience** — explain "how a transformer works" for a 10-year-old vs for an ML engineer; print both to show audience shaping depth and vocabulary.

## Architecture / workflow / diagram
Text workflow only. Numbered steps to depict in a Markdown cell:
1. Start with a vague prompt and observe the generic/guessed output.
2. Identify the missing specification(s): format, length, audience, constraints.
3. Rewrite the prompt adding those explicitly.
4. Re-run and compare — note the improvement.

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

Requires only `pip install openai python-dotenv` and a local `.env` with `API_KEY` and `API_BASE_URL`.

## Acceptance criteria
- [ ] Follows the 6-part cell structure
- [ ] Runs top-to-bottom via `pytest --nbmake 01-single-turn/01_clear_instructions.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the diagram / workflow described above
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- OpenAI prompt engineering guide — *Write clear instructions* — https://platform.openai.com/docs/guides/prompt-engineering
- Anthropic, *Be clear and direct* — https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/be-clear-and-direct
