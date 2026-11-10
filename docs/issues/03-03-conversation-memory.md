# [Notebook] 03-multi-turn/03 — Conversation Memory

<!-- issue-meta
title: "[Notebook] 03-multi-turn/03 — Conversation Memory"
labels:
  - "new notebook"
  - "module: multi-turn"
  - "help wanted"
-->


---

## Notebook to build
`03-multi-turn/03_conversation_memory.ipynb`

## Summary
This notebook teaches how to give a stateless model the *feeling* of memory by managing the `messages` history yourself — and how to keep that history from overflowing the context window. Because every API call is independent, the conversation only persists if you re-send it; but an ever-growing history eventually exceeds the model's limit. The reader learns two core strategies — **windowing** (keep the last N turns) and **summarisation** (compress older turns) — and the trade-offs between remembering detail and fitting the budget.

## Learning objectives
By the end of this notebook the reader can:
- Maintain a conversation by passing an accumulating `messages` history on every call.
- Explain why the stateless API means memory is the caller's responsibility.
- Apply a sliding window that keeps only the last N turns.
- Summarise older turns into a compact note so a long conversation still fits the context window, and reason about the detail-vs-budget trade-off.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Conversation Memory` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the specific examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- The stateless API: each `chat` call is independent; the model only "remembers" what is in the `messages` you pass. Memory is an application concern, not a model feature.
- Building memory: keep a Python list of `user`/`assistant` dicts, append each turn, and re-send the whole list. Show the model recalling an earlier fact (e.g. the user's name) because it is still in history.
- The problem: history grows every turn and all of it counts against the [context window](../docs/glossary.md#context-window) (system prompt + history + reply). Eventually it no longer fits (and it costs more per call).
- **Windowing** — keep only the last N turns (e.g. last 6 messages). Simple and cheap; the trade-off is that facts from dropped early turns are forgotten. Implement a `window(messages, n)` helper.
- **Summarisation** — when history passes a threshold, make a separate `chat` call that condenses the older turns into a short summary, then replace those turns with a single `system`/`user` "conversation so far: …" note and keep recent turns verbatim. Implement `summarize_and_truncate(messages, keep_recent)`.
- Trade-offs table: windowing (fast, lossy on old facts) vs. summarisation (preserves gist, costs an extra call, may drop specifics) vs. full history (perfect recall, grows unbounded).
- A rough size signal for "when to compress": approximate token count by characters/4 or message count; note it is an estimate, not exact. (Link [token](../docs/glossary.md#token).)
- Pitfall: windowing out the turn that held a key fact → the model "forgets" it; demonstrate this failure, then show summarisation preserving it.
- Pitfall: summarising too aggressively loses specifics the user later needs — keep recent turns verbatim and summarise only the old tail.
- Pitfall: dropping the system prompt when trimming — always preserve it.

## Worked examples to include
1. **A chat that remembers.** Build a `messages` list over 3 turns where turn 1 states a fact ("I'm allergic to peanuts"), and a later turn asks a question that needs it ("suggest a snack"). Re-send full history each turn and print the final reply showing the fact was used — proving memory comes from re-sending history.
2. **Windowing drops an old fact.** Take a longer history, apply `window(messages, n=4)` so the peanut-allergy turn falls out, ask the snack question, and print a reply that no longer respects the allergy. Point out the loss in the following markdown cell.
3. **Summarise-and-truncate.** On the same long history, call the model to summarise the old turns into one line (preserving the allergy), rebuild `messages` as `[summary_note, *recent_turns]`, ask the snack question again, and print a reply that respects the allergy — showing summarisation keeps the gist within budget. Print the generated summary and the trimmed message count.

## Architecture / workflow / diagram
Include an inline ASCII/Mermaid diagram in a markdown cell showing growing history → window/summarise → fit context:

```
 full history (grows every turn)
        │
        ├── window:     drop oldest, keep last N turns ─┐
        │                                               ├─▶ messages that fit context window ─▶ chat()
        └── summarise:  old turns ─▶ 1-line summary ────┘
                         (keep recent turns verbatim)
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
- Course glossary: [context window](../docs/glossary.md#context-window), [token](../docs/glossary.md#token)
- `00-fundamentals/02_tokens_and_context_windows.ipynb` (concept re-introduced here, not a dependency)
