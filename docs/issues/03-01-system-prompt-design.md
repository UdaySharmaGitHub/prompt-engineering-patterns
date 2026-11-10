# [Notebook] 03-multi-turn/01 — System Prompt Design

<!-- issue-meta
title: "[Notebook] 03-multi-turn/01 — System Prompt Design"
labels:
  - "new notebook"
  - "module: multi-turn"
  - "good first issue"
-->


---

## Notebook to build
`03-multi-turn/01_system_prompt_design.ipynb`

## Summary
This notebook teaches the anatomy of a strong **system prompt** and why its design matters across a multi-turn conversation. A system prompt is the instruction prepended to the whole conversation; a well-structured one (clear role, explicit rules, required output format, and constraints) keeps the model on-task turn after turn, while a vague one drifts. The reader learns to build a system prompt from named parts, order those parts for clarity, and see the difference a strong prompt makes on the same task.

## Learning objectives
By the end of this notebook the reader can:
- Name the four parts of a strong system prompt: role, rules, output format, and constraints.
- Order and phrase those parts so the most important instructions come first and are specific.
- Keep a single system prompt stable across multiple turns of a conversation.
- Compare a weak vs. strong system prompt on the same multi-turn task and explain the difference in behaviour.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# System Prompt Design` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the specific examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- What a [system prompt](../docs/glossary.md#system-prompt) is and where it goes: the `system=` argument of `chat`, prepended ahead of the `messages`; it takes precedence over user turns.
- The four-part anatomy of a strong system prompt:
  1. **Role** — who the model is ("You are a concise travel-booking assistant.").
  2. **Rules** — what it should always/never do ("Always confirm dates before suggesting flights.").
  3. **Output format** — the shape of replies ("Reply in ≤ 3 sentences, no markdown.").
  4. **Constraints** — scope and refusals ("Only discuss travel; politely decline other topics.").
- **Ordering** — put the role first, then the most load-bearing rules; models weight earlier instructions and clear structure (short labelled lines or bullets) helps adherence.
- **Specificity** — "be helpful" is weak; "ask one clarifying question if the destination is missing" is strong and checkable.
- **Stability across turns** — the *same* system prompt is passed on every turn; it does not change as the conversation grows. Contrast with per-turn user messages. Show that behaviour (tone, format, constraints) persists over 2–3 turns.
- Pitfall: contradictory rules ("be brief" + "explain in detail") confuse the model — keep rules consistent.
- Pitfall: cramming everything into the first user message instead of the system prompt — it then competes with the task and is easier to override.
- Pitfall: an over-long system prompt wastes context-window budget and buries the key rules; keep it tight.
- Note the instruction precedence idea in one line: system > user > assistant when they conflict.

## Worked examples to include
1. **Weak vs. strong, same task.** Define `WEAK_SYSTEM = "You are a helpful assistant."` and a `STRONG_SYSTEM` with explicit role + rules + format + constraints for, say, a "SQL tutor." Send the *same* user question under each (two `chat` calls differing only in `system=`). Print both replies side by side and, in the following markdown cell, point out the concrete differences (format adherence, scope, tone).
2. **Stability across turns.** Using the strong system prompt, run a short 3-turn conversation by appending `assistant`/`user` messages to a growing `messages` list and re-sending with the same `system=` each time. Print each turn's reply to show the role, format, and constraints hold throughout.
3. **Constraint / refusal in action.** Keep the strong (on-topic) system prompt and send an off-topic user message. Print the reply to show the constraint working (a polite in-scope decline) — demonstrating that constraints shape behaviour, not just tone.

## Architecture / workflow / diagram
Include an inline ASCII/Mermaid diagram in a markdown cell showing the system prompt as a stable prefix across turns:

```
 SYSTEM (role · rules · format · constraints)  ── stable, sent every call
        │
        ├── turn 1:  user → assistant
        ├── turn 2:  user → assistant
        └── turn 3:  user → assistant
             (history grows; SYSTEM unchanged)
```

Also include a labelled breakdown of the four parts of the strong system prompt.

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
- Course glossary: [system prompt](../docs/glossary.md#system-prompt), [instruction hierarchy](../docs/glossary.md#instruction-hierarchy)
- `00-fundamentals/04_instruction_hierarchy.ipynb` (concept re-introduced here, not a dependency)
