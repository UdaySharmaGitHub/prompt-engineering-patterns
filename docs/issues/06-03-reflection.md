# [Notebook] 06-agentic-patterns/03 — Reflection

<!-- issue-meta
title: "[Notebook] 06-agentic-patterns/03 — Reflection"
labels:
  - "new notebook"
  - "module: agentic"
  - "help wanted"
-->


---

## Notebook to build
`06-agentic-patterns/03_reflection.ipynb`

## Summary
This notebook teaches **reflection**: the agent produces an answer, then *reviews its own output*, names concrete flaws, and revises — looping until the output is good enough or a max-iteration cap is hit. Reflection reliably improves writing and code without any extra tools or data. The reader builds a generate → self-reflect → revise loop and watches the output improve across iterations.

## Learning objectives
By the end of this notebook the reader can:
- Explain the generate → reflect → revise cycle and why self-review raises quality.
- Prompt a model to critique its own output against explicit criteria.
- Feed the critique back to produce a revised output, and repeat.
- Distinguish reflection (self-critique) from a critic loop (a separate critic agent), and set a sensible max-iteration cap.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Reflection` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- **What reflection is**: the same model first generates, then is prompted to critique that generation and produce an improved version.
- **Why it works**: critiquing is often easier than generating perfectly in one shot; a focused review surfaces errors, missing requirements, and weak phrasing the first draft missed.
- **The loop**: `draft → reflect (list specific problems) → revise (fix them) → optionally reflect again`. Pass the draft and the critique into the revision prompt.
- **Explicit criteria**: give the reflection step concrete things to check (correctness, completeness, clarity, meeting the constraints) so the critique isn't vague praise.
- **Reflection vs. critic loop**: reflection uses the *same* agent to review itself; a critic loop uses a *separate* critic (often a different system prompt or model). Note the trade-off: self-reflection is cheaper but can be blind to its own biases.
- **Max iterations / stopping**: cap iterations (e.g. 2–3) and/or stop when the reflection reports "no significant issues," to avoid endless or degrading rewrites.
- **Pitfalls**: the model may rubber-stamp its own work ("looks good") — prompt it to be critical; over-iterating can drift or over-edit; keep the original task constraints visible every round.

## Worked examples to include
1. **Initial draft** — Ask the model to do a small bounded task (e.g. "Write a 3-sentence product description for X" or a short Python function). `print` the first draft.
2. **Self-reflection** — Prompt the model to critique that draft against explicit criteria and list concrete problems. `print` the critique.
3. **Revision (loop)** — Feed draft + critique back to produce a revised version; `print` it. Optionally run a second reflect→revise round and print the final output so the improvement is visible across iterations.

## Architecture / workflow / diagram
Include a Markdown cell with an ASCII (or Mermaid) diagram of the reflection loop:

```
task ──> [ generate draft ] ──> draft ──> [ self-reflect: list flaws ] ──> critique
                                   ▲                                          │
                                   └──────── [ revise using critique ] <──────┘
                                              (loop until clean or max_iters)
                                                        │
                                                        └──> final output
```

Depict: an initial draft, a self-reflection step producing a critique, a revise step consuming draft+critique, the loop back, and an exit to the final output when clean or capped.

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
- [ ] Runs top-to-bottom via `pytest --nbmake 06-agentic-patterns/03_reflection.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms (reflection, self-critique, critic loop, max iterations) linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the generate→reflect→revise loop diagram described above
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- Shinn et al., "Reflexion: Language Agents with Verbal Reinforcement Learning" (2023): https://arxiv.org/abs/2303.11366
- Course glossary: `../docs/glossary.md`
