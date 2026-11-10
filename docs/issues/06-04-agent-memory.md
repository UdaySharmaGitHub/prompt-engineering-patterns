# [Notebook] 06-agentic-patterns/04 — Agent Memory

<!-- issue-meta
title: "[Notebook] 06-agentic-patterns/04 — Agent Memory"
labels:
  - "new notebook"
  - "module: agentic"
  - "help wanted"
-->


---

## Notebook to build
`06-agentic-patterns/04_agent_memory.ipynb`

## Summary
This notebook teaches **agent memory**: because LLM calls are stateless, an agent must explicitly store facts and recall them later. The reader distinguishes **short-term** memory (a scratchpad for the current task) from **long-term** memory (facts persisted across steps/sessions), builds a simple key-value / list memory store, and injects recalled memory back into the prompt so the agent "remembers" earlier information within a session.

## Learning objectives
By the end of this notebook the reader can:
- Explain why stateless LLMs need an external memory and the difference between short-term and long-term memory.
- Implement a minimal memory store (dict or list) with save and recall operations.
- Inject recalled memory into a prompt so the agent uses it.
- Build an agent turn that reads memory, acts, and writes new facts back.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Agent Memory` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- **Restate statelessness** (1–2 sentences) to motivate the whole notebook.
- **Short-term vs long-term memory**: short-term = a scratchpad / working notes for the current task (often just the running message list); long-term = durable facts you store and retrieve selectively across many steps or sessions.
- **A simple store**: implement memory as a Python `dict` (key → fact) or a `list` of remembered strings, with `remember(key, value)` / `recall(key)` (or append/search) operations.
- **Writing to memory**: after a step, extract the fact worth keeping (explicitly in code, or have the model emit it) and save it.
- **Reading from memory / injection**: before a step, pull relevant facts and format them into the prompt (e.g. a "Known facts:" block) so the model can use them.
- **Selective recall**: note that you usually inject only *relevant* memory, not everything, to save context window (tie back to retrieval if desired, in one sentence).
- **Pitfalls**: memory can grow unbounded (context limits); stale or wrong facts persist and mislead; key collisions overwrite facts; distinguish "store raw transcript" from "store distilled facts."

## Worked examples to include
1. **Build the memory store** — Define a small class or dict-based store with `remember`/`recall`. `print` the store after saving a couple of facts.
2. **Save then recall across steps** — Step 1: the agent is told a fact (e.g. "My project deadline is March 3") and the code saves it to memory. Step 2 (a *separate* `chat` call, so nothing carries over implicitly): ask "When is my deadline?", inject the recalled fact into the prompt, and `print` the correct answer. Also `print` the result *without* injecting memory to show the agent fails without it.
3. *(Optional)* **Multiple facts** — Save several facts over a few turns and answer a question that requires recalling the right one, printing which memory was injected.

## Architecture / workflow / diagram
Include a Markdown cell with an ASCII (or Mermaid) diagram of the memory loop:

```
            ┌──────────── memory store (dict / list) ────────────┐
            │                                                     │
   recall ──┘                                                     └── write
            ▼                                                     ▲
step ──> [ read memory → inject into prompt → LLM act ] ──> extract new fact ──┘  (next step)
```

Depict: each step reading relevant memory into the prompt, acting, and writing new facts back to the store for later steps.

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
- [ ] Runs top-to-bottom via `pytest --nbmake 06-agentic-patterns/04_agent_memory.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms (agent memory, short-term/scratchpad, long-term memory, recall) linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the read-memory→act→write-memory loop diagram described above
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- Anthropic — Building effective agents (memory & context): https://www.anthropic.com/research/building-effective-agents
- Course glossary: `../docs/glossary.md`
