# [Notebook] 02-output-control/03 — Structured Output Schemas

<!-- issue-meta
title: "[Notebook] 02-output-control/03 — Structured Output Schemas"
labels:
  - "new notebook"
  - "module: output-control"
  - "help wanted"
-->


---

## Notebook to build
`02-output-control/03_structured_output_schemas.ipynb`

## Summary
This notebook teaches how to define a **target schema** for a model's output and then **validate** that a parsed reply actually conforms to it — the right field names, required fields present, and values of the right type. Getting valid JSON (previous lesson) is not enough; a program needs the JSON to have the *shape it expects*. The reader learns to write a schema, check a response against it, and handle missing or extra fields gracefully instead of crashing.

## Learning objectives
By the end of this notebook the reader can:
- Define a target schema for a response: required fields, their types, and which are optional.
- Communicate that schema to the model clearly inside the prompt.
- Validate a parsed `dict` against the schema in Python (presence + type checks).
- Handle non-conforming responses gracefully — report missing required fields, ignore or flag extra fields, and coerce or reject wrong types.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Structured Output Schemas` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the specific examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- What a schema is: a contract describing the keys an object must have, the type of each value, and which keys are required vs. optional. Link to [structured output](../docs/glossary.md#structured-output).
- Representing the schema in Python without heavy dependencies — e.g. a dict literal `{"name": str, "age": int, "email": (str, type(None))}` plus a set of `REQUIRED` keys. (Keep it dependency-light; `pydantic`/`jsonschema` may be *mentioned* as production options but the lesson should work with the standard library so it stays standalone.)
- Communicating the schema to the model: spell out each field, its type, and whether it is required, inside the prompt. Provide an example of the exact JSON shape you want.
- Validation checks, in order:
  1. Reply parses as JSON (reuse the parse step; briefly).
  2. All **required** fields are present → otherwise report which are missing.
  3. Each present field has the **expected type** → otherwise report the mismatch.
  4. **Extra** fields not in the schema → decide policy: ignore, drop, or flag.
- Graceful handling: a `validate(data, schema, required)` function that returns a list of human-readable errors rather than raising, so the notebook prints a clear report for both the valid and invalid cases.
- Type nuances: JSON numbers parse to `int`/`float`; JSON `null` → Python `None`; distinguishing "field present but null" from "field missing".
- Pitfall: the model renames a field (`full_name` vs `name`) or nests it unexpectedly — validation must catch key mismatches, not just missing-value.
- Pitfall: over-strict typing (e.g. rejecting `int` where `float` is fine) — decide acceptable type sets per field.
- When validation fails, options: re-prompt with the specific error ("field `age` must be an integer"), coerce, or reject. Show at least the "report the error" path.

## Worked examples to include
1. **Define and validate a conforming response.** Define a contact-record schema: `name: str` (required), `email: str` (required), `age: int` (optional), `tags: list` (optional). Prompt the model to extract a contact from a sentence into that exact shape. Parse, run `validate`, and print "valid" plus the clean `dict`.
2. **Catch a missing required field.** Prompt in a way that omits `email` (or hand-construct a parsed dict missing it), run `validate`, and print the error list showing `email` is missing — without the notebook crashing.
3. **Catch a wrong type / extra field.** Validate a response where `age` came back as the string `"forty"` and an unexpected `nickname` field appeared. Print the report: type error on `age`, extra field `nickname` flagged per the chosen policy.

## Architecture / workflow / diagram
Include an inline ASCII/Mermaid diagram in a markdown cell depicting the validate pipeline:

```
 model reply ─▶ json.loads ─▶ dict ─▶ ┌ required fields present? ─┐
                                      │ types correct?           │─▶ errors[]  ─▶ report / re-prompt
                                      └ extra fields?            ─┘
                                                 │ all pass
                                                 ▼
                                           valid record ✅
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
- Course glossary: [structured output](../docs/glossary.md#structured-output), [JSON mode](../docs/glossary.md#json-mode)
- [JSON Schema](https://json-schema.org/) — the standard this lesson simplifies
- Python docs: [`json` module](https://docs.python.org/3/library/json.html)
