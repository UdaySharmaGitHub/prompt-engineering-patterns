# [Notebook] 01-single-turn/02 — Zero-Shot Prompting

<!-- issue-meta
title: "[Notebook] 01-single-turn/02 — Zero-Shot Prompting"
labels:
  - "new notebook"
  - "module: single-turn"
  - "good first issue"
-->


---

## Notebook to build
`01-single-turn/02_zero_shot.ipynb`

## Summary
This notebook covers **zero-shot prompting**: asking the model to do a task with no examples, relying entirely on its instructions and pre-trained knowledge. Readers learn when zero-shot is enough (common, well-understood tasks) and when it breaks down (unusual formats, domain jargon, ambiguous labels) — which motivates the one-shot and few-shot notebooks that follow.

## Learning objectives
By the end of this notebook the reader can:
- Define zero-shot prompting and explain what the model relies on
- Write effective zero-shot prompts for classification and summarization
- Recognize the failure modes where zero-shot is unreliable
- Decide when to reach for examples instead

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Zero-Shot Prompting` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the specific examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- **Definition**: zero-shot = no examples in the prompt, just instructions. Link: [zero-shot prompting](../docs/glossary.md#zero-shot-prompting).
- **Why it works**: large pretraining means the model has already seen countless instances of common tasks (sentiment, summarization, translation).
- **In-context learning**: even without examples, the instruction itself adapts behaviour at inference time. Link: [in-context learning](../docs/glossary.md#in-context-learning).
- **When it works well**: common tasks, widely-used output formats, clear and unambiguous instructions.
- **When it fails**: niche or custom label sets, unusual output formats, domain-specific jargon, or tasks where "correct" is defined by example rather than description.
- **Tightening a zero-shot prompt**: constrain the allowed outputs (e.g. "answer with exactly one of: positive / negative / neutral") to reduce drift.
- Pitfall: zero-shot output format can wander; if you need a strict format, examples (next notebooks) usually help more than more words.

## Worked examples to include
1. **Zero-shot classification** — `Classify this review as positive, negative, or neutral. Reply with only the label.\n\nReview: "The screen is gorgeous but the battery dies in two hours."`; call `chat()` and print the label.
2. **Zero-shot summarization** — give a short paragraph and prompt `Summarize the following text in one sentence:` then the text; print the summary.
3. *(Optional)* **A zero-shot failure** — ask for an unusual/custom format (e.g. a specific CSV layout the model hasn't been shown) and print the output to reveal format drift, motivating one-shot/few-shot.

## Architecture / workflow / diagram
Text workflow only. Steps to show in a Markdown cell:
1. Instruction only (no examples) + input → `chat()` → output.
2. Compare output against the intended format/label set.
3. If it drifts, note that adding examples (one-shot / few-shot) is the next lever.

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
- [ ] Runs top-to-bottom via `pytest --nbmake 01-single-turn/02_zero_shot.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the diagram / workflow described above
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- Brown et al., *Language Models are Few-Shot Learners* (GPT-3) — https://arxiv.org/abs/2005.14165
- Course glossary: [Zero-shot prompting](../docs/glossary.md#zero-shot-prompting), [In-context learning](../docs/glossary.md#in-context-learning)
