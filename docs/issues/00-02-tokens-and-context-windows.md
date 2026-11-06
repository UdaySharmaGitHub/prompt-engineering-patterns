# [Notebook] 00-fundamentals/02 — Tokens and Context Windows

<!-- issue-meta
title: "[Notebook] 00-fundamentals/02 — Tokens and Context Windows"
labels:
  - "new notebook"
  - "module: fundamentals"
  - "good first issue"
-->


---

## Notebook to build
`00-fundamentals/02_tokens_and_context_windows.ipynb`

## Summary
This notebook demystifies the two units that govern every LLM interaction: the **token** (what the model actually reads and writes) and the **context window** (how much it can hold at once). Readers learn to count tokens, see how the system prompt, conversation history, and reply all compete for the same budget, and understand why long conversations get truncated and why longer prompts cost more and run slower. It gives contributors the mental model they need before tuning any prompt.

## Learning objectives
By the end of this notebook the reader can:
- Explain what a token is (~¾ of a word in English) and why models count tokens, not characters or words
- Estimate and count the token length of a piece of text
- Describe how system prompt + history + reply all count toward the context-window limit
- Reason about truncation, cost, and latency when a conversation grows

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Tokens and Context Windows` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the specific examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- **What a token is**: a subword unit, roughly ¾ of a word in English; common words are one token, rare/long words split into several, and whitespace/punctuation count too.
- **Tokenization**: text is broken into tokens before the model sees it; the same string can tokenize differently across languages and models.
- **Counting tokens**: how to estimate (≈ `len(text)/4` characters, or `words × 1.33`) and how to count exactly with a tokenizer library (e.g. `tiktoken`); show the gap between a naive word count and the real token count.
- **Context window**: the maximum tokens a model can process in one call. Link: [context window](../docs/glossary.md#context-window).
- **Budget sharing**: system prompt + full conversation history + the new reply all draw from the same window; `input tokens + output tokens ≤ window`.
- **Truncation**: when history exceeds the window you must drop or summarize old turns; naive truncation loses information, so order and strategy matter.
- **Cost implications**: providers bill per input and output token, so longer prompts and histories cost more on every call.
- **Latency implications**: more tokens means more compute, so bigger contexts respond more slowly.
- Pitfall: re-sending full history every turn (because the API is stateless) makes token usage grow with conversation length.

## Worked examples to include
1. **Tokenize sample text and show counts** — take a few strings (a short common phrase, a long technical/rare word, an emoji or non-English word) and print token counts next to word counts to show tokens ≠ words. Prefer `tiktoken` if available; otherwise use the `len(text)//4` estimate and say so explicitly.
2. **A long history approaching the window** — build a multi-turn `messages` list, print its running token total, and show it climbing toward a (small, illustrative) window limit.
3. **Demonstrate truncation** — given a history that exceeds a chosen limit, drop the oldest turns to fit, print what was kept vs dropped, then call `chat()` on the trimmed history and print the reply.

## Architecture / workflow / diagram
Include a Markdown cell with an inline bar showing how one context window is divided:

```text
|<------------------- context window (e.g. 8192 tokens) ------------------->|
| system (120) | history: turn1..turnN (5400) |   new reply (max_tokens=512) |
 \___________________________ input tokens ___________________________/\__ output __/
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
- [ ] Runs top-to-bottom via `pytest --nbmake 00-fundamentals/02_tokens_and_context_windows.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the diagram / workflow described above
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- OpenAI, *What are tokens and how to count them* — https://help.openai.com/en/articles/4936856
- `tiktoken` tokenizer — https://github.com/openai/tiktoken
- Course glossary: [Token](../docs/glossary.md#token), [Context window](../docs/glossary.md#context-window)
