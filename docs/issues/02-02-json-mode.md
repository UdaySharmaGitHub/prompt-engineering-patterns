# [Notebook] 02-output-control/02 — JSON Mode

<!-- issue-meta
title: "[Notebook] 02-output-control/02 — JSON Mode"
labels:
  - "new notebook"
  - "module: output-control"
  - "good first issue"
-->


---

## Notebook to build
`02-output-control/02_json_mode.ipynb`

## Summary
This notebook teaches how to get a model to return **valid JSON** that your program can parse with `json.loads`, and how to recover when it does not. JSON is the bridge between free-text generation and real software: once a reply is a parsed `dict`, you can store it, branch on it, or feed it to another system. The reader learns to instruct for JSON, strip the stray prose and markdown fences models love to add, and build a simple retry-on-parse-fail loop.

## Learning objectives
By the end of this notebook the reader can:
- Instruct a model to return a single JSON object and nothing else.
- Parse the reply into a Python `dict` with `json.loads` and read its fields.
- Detect and strip common contaminants: leading prose, trailing commentary, and ```` ```json ```` fences.
- Implement a retry-on-parse-fail loop that re-prompts the model when the output is not valid JSON.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# JSON Mode` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the specific examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- What [JSON mode](../docs/glossary.md#json-mode) means here: instructing the model (in plain language) to emit valid JSON so the reply can be parsed, as opposed to a provider-enforced constrained-decoding feature. Note the distinction in one sentence.
- How to phrase the instruction: "Return only a single valid JSON object. Do not include markdown fences, comments, or any text before or after the JSON."
- Parsing with `json.loads(text)` → a Python `dict`; reading fields with `data["key"]`.
- Why parsing fails in practice:
  - The model wraps the JSON in a ```` ```json … ``` ```` fence.
  - It prepends prose ("Sure! Here is the JSON:") or appends a note.
  - Trailing commas or single quotes (invalid JSON).
- A small cleaning step: strip surrounding whitespace and a leading/trailing code fence before calling `json.loads`. Show a short helper that removes a ```` ``` ```` fence if present.
- `json.JSONDecodeError` — catch it; do not let the notebook crash. Print a readable message.
- **Retry-on-parse-fail**: wrap the call+parse in a loop (e.g. up to 2 attempts); on failure, re-send with a sharper instruction such as "Your previous reply was not valid JSON. Return ONLY the JSON object." Show the retry succeeding.
- Pitfall: asking for JSON but also asking for an explanation in the same message — the explanation becomes prose outside the JSON and breaks parsing. Keep the ask single-purpose.
- Pitfall: lower `max_tokens` can truncate JSON mid-object, producing invalid output — give the response enough room.

## Worked examples to include
1. **Extract fields to JSON, then parse.** Give the model a sentence of unstructured text (e.g. "Ada Lovelace, born 1815, was a mathematician.") and ask for a JSON object with keys `name`, `born`, `occupation`. Call `chat`, `json.loads` the reply, and print the resulting `dict` plus one field (`data["name"]`) to prove it parsed.
2. **A failure and a fix.** Deliberately prompt in a way that tends to produce a fenced / chatty reply (e.g. "Give me the JSON for a book titled Dune"). Show `json.loads` raising `JSONDecodeError`, then apply the fence-stripping helper and parse successfully. Print both the raw reply and the cleaned, parsed `dict`.
3. **Retry loop.** Implement `get_json(messages, retries=2)` that calls the model, tries to parse, and on failure re-prompts with a corrective instruction. Print which attempt succeeded and the final `dict`.

## Architecture / workflow / diagram
Include an inline ASCII (or Mermaid) diagram in a markdown cell showing the prompt → JSON text → parse → dict workflow with the retry branch:

```
 prompt ──▶ model ──▶ JSON-ish text ──▶ clean (strip fence/prose) ──▶ json.loads
                                                                          │
                                                        ok ──▶ dict ◀─────┤
                                                                          │
                                              JSONDecodeError ──▶ re-prompt (retry)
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
- Course glossary: [JSON mode](../docs/glossary.md#json-mode)
- Python docs: [`json` module](https://docs.python.org/3/library/json.html)
- [JSON specification](https://www.json.org/)
