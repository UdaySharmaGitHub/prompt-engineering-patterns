# [Notebook] 02-output-control/04 — Prompt Templates

<!-- issue-meta
title: "[Notebook] 02-output-control/04 — Prompt Templates"
labels:
  - "new notebook"
  - "module: output-control"
  - "good first issue"
-->


---

## Notebook to build
`02-output-control/04_prompt_templates.ipynb`

## Summary
This notebook teaches how to turn an ad-hoc prompt into a reusable **prompt template** — a string with named placeholders that you fill in at runtime. Templates keep prompts DRY, consistent, and testable: you write the wording once and vary only the inputs. The reader learns to parameterise a prompt with Python string formatting, wrap it in a small reusable function, and reason about the trade-offs of templating (consistency and reuse vs. rigidity).

## Learning objectives
By the end of this notebook the reader can:
- Write a prompt template with named placeholders and render it with `str.format`.
- Fill the same template with different variables to produce different prompts.
- Package a template as a small reusable function with clear parameters.
- Keep templates DRY and testable, and spot the pitfalls (missing keys, accidental brace collisions).

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Prompt Templates` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the specific examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- What a [prompt template](../docs/glossary.md#prompt-template) is: a fixed prompt string with `{placeholder}` slots filled at runtime; separates the *wording* (written once) from the *data* (varies per call).
- Rendering with Python: `"Summarise {text} in {n} bullets.".format(text=..., n=...)`. Mention f-strings as an alternative but prefer `.format` / named placeholders for templates stored as variables or loaded from files.
- Named vs. positional placeholders — prefer named (`{topic}`) for readability and safety.
- Wrapping a template in a function: `def summary_prompt(text, n=3) -> str` that returns the rendered string; the caller then passes it to `chat(user(...))`. This is the reusable, testable unit.
- DRY: define the template once and reuse it for many inputs instead of copy-pasting prompt strings; fixing the wording in one place updates every call site.
- Testability: because a template function returns a plain string, you can assert on its output *without calling the LLM* (fast, deterministic, CI-friendly). Show a tiny `assert "3 bullets" in summary_prompt("x", 3)`-style check.
- Combining a stable `system` template with a per-request `user` template.
- Pitfalls:
  - **Missing key** → `KeyError` from `.format`; mention `str.format_map` with a default-dict as a guard, or validating inputs.
  - **Brace collision** — literal `{` or `}` in the template (e.g. JSON examples) must be escaped as `{{`/`}}` or `.format` will misinterpret them.
  - **Injection of unintended content** — interpolating large/untrusted text can change the prompt's meaning; keep placeholders for data, not instructions.
- Good practice: keep one template = one task; give placeholders descriptive names.

## Worked examples to include
1. **One template, different variables.** Define `REVIEW_TEMPLATE = "Write a {tone} product review of the {product} in {n} sentences."` Render it twice with different values (e.g. tone=`enthusiastic`/`skeptical`, product and n varying), print each rendered prompt, send both to `chat`, and print both replies — showing the same template drives different outputs.
2. **A reusable template function.** Implement `def translate_prompt(text, target_lang) -> str` returning a rendered instruction. Call it for two language pairs, print the rendered prompts and the model replies. Include a non-LLM `assert` that the rendered string contains the target language, demonstrating testability.
3. **Escaping braces (pitfall fix).** Show a template that must include a literal JSON example `{"name": "..."}`; first show the `KeyError`/`IndexError` from unescaped braces, then fix it with `{{ }}` escaping and render successfully. Print the corrected prompt.

## Architecture / workflow / diagram
Include an inline ASCII/Mermaid diagram in a markdown cell showing template + variables → rendered prompt → model:

```
  template string            variables
  "...{topic}...{n}..."   +  {topic: "...", n: 3}
            │                        │
            └──────── .format ───────┘
                       ▼
                rendered prompt ──▶ chat() ──▶ reply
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
- Course glossary: [prompt template](../docs/glossary.md#prompt-template)
- Python docs: [Format String Syntax](https://docs.python.org/3/library/string.html#format-string-syntax)
