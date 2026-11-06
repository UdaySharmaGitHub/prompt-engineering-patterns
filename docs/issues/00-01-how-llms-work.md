# [Notebook] 00-fundamentals/01 — How LLMs Work

<!-- issue-meta
title: "[Notebook] 00-fundamentals/01 — How LLMs Work"
labels:
  - "new notebook"
  - "module: fundamentals"
  - "good first issue"
-->


---

## Notebook to build
`00-fundamentals/01_how_llms_work.ipynb`

## Summary
This notebook is the entry point to the whole course: it explains what a large language model is and how it turns a prompt into text, one token at a time. A **complete reference implementation already exists** at this path — this issue documents it as the canonical template that every other notebook in the course should follow for tone, cell order, and use of the `utils/` helpers. Contributors building new notebooks should read this one first and mirror its structure.

## Learning objectives
By the end of this notebook the reader can:
- Explain next-token prediction and why generation is an autoregressive loop
- Distinguish training from inference, and understand that each API call is stateless
- Build a `messages` list with `user`/`assistant` roles and add a system prompt
- Control response length with `max_tokens` and send a first prompt through `chat()`

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# How LLMs Work` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the specific examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- **Large language model**: a neural network (typically a transformer) trained to predict the next [token](../docs/glossary.md#token) in a sequence.
- **Next-token prediction**: at each step the model outputs a probability distribution over possible next tokens and emits one; this is the core mechanism behind all behaviour.
- **Autoregressive loop**: each generated token is fed back as input for the next prediction until a stop condition is reached.
- **Training vs inference**: training updates weights on huge corpora (done once, by the provider); inference runs the frozen model to generate text (what the API does on every call).
- **Stateless API**: each call is independent — the model remembers nothing between calls unless prior turns are resent in `messages`.
- **Messages and roles**: the API takes a list of `{role, content}` dicts; `user` is what you send, `assistant` is the model's reply, `system` sets up behaviour.
- **System prompt**: an instruction prepended to the conversation that shapes persona, tone, and constraints without being a user turn. Link: [system prompt](../docs/glossary.md#system-prompt).
- **max_tokens**: upper bound on tokens generated in the reply; smaller is faster and cheaper, and can truncate mid-sentence.
- Brief forward-pointer that the **context window** (system + history + reply) is covered in notebook 02.

## Worked examples to include
1. **Your first prompt** — build `[user('What is a large language model? Answer in two sentences.')]`, call `chat()`, print the reply. Demonstrates the minimal round-trip.
2. **Shaping behaviour with a system prompt** — ask `What is 2 + 2?` once with no system prompt and once with `system='You are a pirate. Answer only in pirate speak.'`; print both to show the system prompt changing tone while the answer stays correct.
3. **Controlling length with `max_tokens`** — same prompt (`Explain what a transformer neural network is.`) at `max_tokens=30` vs `max_tokens=150`; print both to show the limit truncating output.
4. **The model is stateless** — pass a three-message history (`user` name → `assistant` ack → `user` "What is my name?") and show the model recalls the name only because the history was resent.

## Architecture / workflow / diagram
Include a Markdown cell with an inline diagram of the generation loop:

```text
prompt ─▶ tokenize ─▶ [ model ] ─▶ next-token ─┐
                         ▲                      │
                         └──── append token ◀───┘
                              (repeat until stop)
                                     │
                                     ▼
                                 response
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
- [x] Follows the 6-part cell structure
- [x] Runs top-to-bottom via `pytest --nbmake 00-fundamentals/01_how_llms_work.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [x] Every LLM code cell prints its output
- [x] New terms linked to `docs/glossary.md`
- [x] Includes the diagram / workflow described above
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

> A committed reference implementation already exists at this path, but it currently imports from `utils/`. To match the course's standalone convention, it should be refactored to define its helpers inline (as shown in the **Setup cell** section above).

## References
- Alammar, *The Illustrated Transformer* — https://jalammar.github.io/illustrated-transformer/
- Anthropic Messages API docs — https://docs.anthropic.com/en/api/messages
- Course glossary: [Large Language Model](../docs/glossary.md#large-language-model-llm)
