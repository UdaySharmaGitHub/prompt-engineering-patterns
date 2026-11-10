# [Notebook] 02-output-control/01 — Output Formatting

<!-- issue-meta
title: "[Notebook] 02-output-control/01 — Output Formatting"
labels:
  - "new notebook"
  - "module: output-control"
  - "good first issue"
-->


---

## Notebook to build
`02-output-control/01_output_formatting.ipynb`

## Summary
This notebook teaches how to control the *shape* of a model's output using nothing but instructions in the prompt — asking for prose, bullet lists, tables, or headings, and getting the same shape every time. It is the first lesson in the output-control module and the foundation for everything that follows: before you can parse JSON or validate a schema, you need the model to reliably produce the format you ask for. The reader learns that format is a first-class instruction, not an afterthought.

## Learning objectives
By the end of this notebook the reader can:
- Instruct a model to return output in a specific shape (markdown prose, bullet list, table, or headed sections).
- Present the *same underlying content* in three different formats by changing only the instruction.
- Write format instructions precise enough that the output is consistent across repeated calls.
- Recognise when a loose format instruction produces drift and tighten it.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Output Formatting` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the specific examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- Output format is controlled purely by instruction — the model has no separate "format" parameter; you ask for it in natural language.
- Where to put the format instruction: in the `system` prompt (stable across turns) vs. inline in the user message (per-request). Show both.
- Common target shapes and how to request each precisely:
  - **Prose** — "Answer in two short paragraphs of plain prose."
  - **Bullet list** — "Return a markdown bullet list with exactly 5 items, one line each."
  - **Table** — "Return a markdown table with columns `Name | Role | Year`."
  - **Headings** — "Use `##` markdown headings for each section."
- Specificity beats vagueness: "make it a list" is weaker than "return a markdown bullet list of exactly 5 items." Name the delimiter, the count, and the columns.
- Consistency: the same precise instruction should yield the same shape on repeated calls; vague instructions drift (sometimes a table, sometimes a list). Demonstrate by calling twice.
- Format vs. content: the *information* stays the same; only presentation changes. This separation is what makes output machine-consumable later.
- Pitfall: asking for a format the content does not fit (e.g. a table for free-form advice) produces awkward or empty cells — match format to content.
- Pitfall: markdown rendering vs. raw text — printed output shows raw markdown (`- item`, `| a | b |`); note this is expected in a notebook `print()`.

## Worked examples to include
1. **Same content, three shapes.** Take one fixed topic (e.g. "three benefits of unit testing"). Call the model three times with the same content request but different format instructions: (a) prose, (b) markdown bullet list, (c) markdown table with columns `Benefit | Why it matters`. Print all three, clearly labelled, so the reader sees identical information in three presentations.
2. **System-prompt format lock.** Set a `system` prompt like "Always answer as a markdown bullet list of exactly 3 items, no preamble." Send two *different* questions in the same format. Print both replies to show the format holds regardless of the question.
3. **Vague vs. precise (consistency).** Call once with a vague instruction ("summarise this as a list") and once with a precise one ("return exactly 4 bullets, each ≤ 10 words, no intro sentence"). Print both and point out in the following markdown cell how the precise version removes drift (no stray intro line, fixed item count).

## Architecture / workflow / diagram
Include a small inline ASCII diagram in a markdown cell showing that one content payload fans out into multiple presentations driven only by the instruction:

```
                 ┌─ "as prose"   → paragraph text
 same content ──▶├─ "as bullets" → - a\n- b\n- c
                 └─ "as table"   → | col | col |
                                    |-----|-----|
```

Caption it: *format is an instruction, not a separate API feature.*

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
- [ ] Runs top-to-bottom via `pytest --nbmake <path>`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the diagram / workflow described above
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- Course glossary: [structured output](../docs/glossary.md#structured-output), [system prompt](../docs/glossary.md#system-prompt)
- [CommonMark spec](https://spec.commonmark.org/) — markdown list/table syntax the model emits
