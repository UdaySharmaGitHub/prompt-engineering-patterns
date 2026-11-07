# [Notebook] 01-single-turn/03 — One-Shot Prompting

<!-- issue-meta
title: "[Notebook] 01-single-turn/03 — One-Shot Prompting"
labels:
  - "new notebook"
  - "module: single-turn"
  - "good first issue"
-->


---

## Notebook to build
`01-single-turn/03_one_shot.ipynb`

## Summary
This notebook covers **one-shot prompting**: including exactly one input–output example to show the model the format and behaviour you want. Readers see how a single well-chosen demonstration locks in an output format that a plain instruction (zero-shot) often fails to produce, and learn the trade-off against few-shot. It bridges zero-shot and few-shot prompting.

## Learning objectives
By the end of this notebook the reader can:
- Define one-shot prompting and explain what a single example communicates
- Build a prompt with one demonstration pair that sets the output format
- Compare one-shot against a zero-shot version of the same task
- Choose a representative example and avoid misleading the model with a bad one

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# One-Shot Prompting` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the specific examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- **Definition**: one-shot = exactly one input→output example in the prompt. Link: [one-shot prompting](../docs/glossary.md#one-shot-prompting).
- **What one example communicates**: the output *format*, *style*, and *level of detail* far more precisely than a description.
- **Contrast with zero-shot**: zero-shot describes the task; one-shot demonstrates it — demonstrations are often more reliable for formatting.
- **Where to put the example**: show it as a completed pair before the real input (either inline in the user message or as a `user`→`assistant` pair).
- **Choosing a representative example**: the demonstration should match the real task's difficulty and format; a toy or atypical example can mislead.
- **When one is enough vs when you need more**: one shot fixes format; patterns with several categories or edge cases usually need few-shot (next notebook).
- Pitfall: the model may over-copy incidental details of the single example (e.g. its exact topic) — keep the example's content generic and the structure salient.

## Worked examples to include
1. **Format-matching with one demonstration** — task: turn a product name into a tagline in a fixed shape. Show one pair, e.g. `Product: SolarMug → Tagline: "SolarMug — your coffee, charged by the sun."` then ask for `Product: QuietFan`. Print the model's tagline and note it matched the shape.
2. **One-shot vs zero-shot, same task** — run the QuietFan task first with no example (zero-shot) and then with the one example; print both outputs to show the example tightening the format.
3. *(Optional)* **Structured extraction** — one example mapping a sentence to `{"name": ..., "role": ...}`, then a new sentence; print the model's JSON-shaped output to show format transfer.

## Architecture / workflow / diagram
Text workflow only. Steps to show in a Markdown cell:
1. Provide one input→output example (the demonstration).
2. Append the real input in the same shape.
3. `chat()` → output that mirrors the demonstration's format.
4. Compare to the zero-shot attempt to see the gain.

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
- [ ] Runs top-to-bottom via `pytest --nbmake 01-single-turn/03_one_shot.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the diagram / workflow described above
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- Brown et al., *Language Models are Few-Shot Learners* — https://arxiv.org/abs/2005.14165
- Course glossary: [One-shot prompting](../docs/glossary.md#one-shot-prompting), [Zero-shot prompting](../docs/glossary.md#zero-shot-prompting)
