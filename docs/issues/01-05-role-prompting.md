# [Notebook] 01-single-turn/05 — Role Prompting

<!-- issue-meta
title: "[Notebook] 01-single-turn/05 — Role Prompting"
labels:
  - "new notebook"
  - "module: single-turn"
  - "good first issue"
-->


---

## Notebook to build
`01-single-turn/05_role_prompting.ipynb`

## Summary
This notebook covers **role prompting**: assigning the model a persona or role (usually in the system prompt) to shape its tone, vocabulary, and apparent expertise. Readers see the same question answered as different personas and learn when a role genuinely improves answers versus when it is just cosmetic. It connects the single-turn techniques to the system-prompt mechanics introduced in module 00.

## Learning objectives
By the end of this notebook the reader can:
- Define role prompting and explain where the persona belongs (the system prompt)
- Use a role to control tone, depth, and vocabulary of an answer
- Compare one question answered under several personas
- Judge when a role helps (expertise/tone) versus when it adds nothing

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Role Prompting` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the specific examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- **Definition**: role prompting assigns a persona/role (e.g. "You are a senior pediatric nurse"). Link: [role prompting](../docs/glossary.md#role-prompting).
- **Where the role goes**: typically the system prompt, so it holds across the whole conversation and takes precedence over the user message.
- **What a role controls**: tone (formal/casual), vocabulary (jargon vs plain), depth, and the perspective/priorities the answer emphasizes.
- **Expertise framing**: a role like "experienced tax accountant" nudges the model to surface domain-relevant considerations it might otherwise omit.
- **Audience vs role**: role is who the model *is*; audience is who it's *writing for* — the two combine (e.g. a doctor explaining to a child).
- **Limits**: a role changes style and emphasis but does **not** grant real knowledge or make the model accurate — it will not turn a wrong fact right.
- Pitfall: over-the-top personas can reduce usefulness (e.g. heavy character voice obscuring the answer); keep the role in service of the task.

## Worked examples to include
1. **Same question, different personas** — ask `How does a vaccine work?` three times with `system` set to (a) "You are a friendly kindergarten teacher.", (b) "You are an immunology professor.", (c) "You are a stand-up comedian." Print all three replies side by side to show tone/vocabulary shifting while the core facts stay.
2. **Expertise role improves emphasis** — ask `Review this idea: a subscription box for houseplants.` once with no role and once with `system='You are a seasoned startup investor. Assess risks and unit economics.'`; print both to show the role surfacing domain-specific concerns.
3. *(Optional)* **Role + audience combined** — `system='You are a cardiologist explaining to a 10-year-old.'` on a heart-health question; print the reply to show the blend.

## Architecture / workflow / diagram
Text workflow only. Steps to show in a Markdown cell:
1. Define the persona in the `system` prompt.
2. Send the same `user` question under each persona.
3. `chat()` → compare tone, vocabulary, and emphasis across personas.
4. Note which differences are substance vs style.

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
- [ ] Runs top-to-bottom via `pytest --nbmake 01-single-turn/05_role_prompting.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the diagram / workflow described above
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- Anthropic, *Giving Claude a role with a system prompt* — https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/system-prompts
- Course glossary: [Role prompting](../docs/glossary.md#role-prompting), [System prompt](../docs/glossary.md#system-prompt)
