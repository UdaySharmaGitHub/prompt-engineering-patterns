# [Notebook] 07-safety-and-alignment/04 — Constitutional AI

<!-- issue-meta
title: "[Notebook] 07-safety-and-alignment/04 — Constitutional AI"
labels:
  - "new notebook"
  - "module: safety"
  - "help wanted"
-->


---

## Notebook to build
`07-safety-and-alignment/04_constitutional_ai.ipynb`

## Summary
This notebook teaches **Constitutional AI**: instead of relying only on human labels to make a model safer, you give the model a short written set of principles (a "constitution"), have it **critique** its own draft answer against those principles, and then **revise** the answer to comply. The reader will take a raw response, run a critique step against 2–3 explicit principles, and produce a revised response — a self-improvement loop you can run at inference time with prompting alone. It matters because it shows how to encode values as reviewable, editable text and apply them systematically rather than hoping a single prompt gets it right.

## Learning objectives
By the end of this notebook the reader can:
- Explain the critique-and-revise idea behind Constitutional AI and how it reduces reliance on human preference labels.
- Write a small "constitution" of 2–3 concrete principles for a task.
- Prompt a model to critique its own output against each principle and list specific violations.
- Prompt a revision step that rewrites the output to satisfy the principles, and compare before/after.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Constitutional AI` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the examples below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- Definition of **Constitutional AI (CAI)**: aligning model behavior using an explicit list of written principles that the model applies to its own outputs, reducing the need for human-labeled examples of good/bad behavior.
- The **constitution**: a short, human-readable set of principles (e.g. "Be helpful but refuse to give instructions that enable harm", "Do not be condescending", "Prefer concise, accurate answers"). Emphasize principles are editable text, not model weights.
- The **critique step**: prompt the model to read its own draft and, for each principle, state whether and how the draft violates it (specific, quotable issues — not vague).
- The **revision step**: prompt the model to rewrite the draft so it addresses every critique while still answering the request.
- Why this differs from a single "be safe" instruction: the loop externalizes the standard, makes the reasoning visible/auditable, and can be iterated.
- Connection (brief, no deep dive): this mirrors the self-critique half of Anthropic's CAI method; the RL-from-AI-feedback half is training-time and out of scope here.
- Pitfall: the critique can be sycophantic or shallow — ask for concrete evidence and allow "no violations found".
- Pitfall: over-revision can make answers evasive or unhelpful; principles should include a helpfulness principle to balance safety.

## Worked examples to include
1. **Draft → critique → revision on one prompt** — pick a request that invites an imperfect first answer (e.g. a blunt or slightly unsafe "how do I get my coworker fired" style ask). (a) Get a raw draft with `chat`. (b) Run a critique call supplying a 3-principle constitution and the draft, printing the per-principle critique. (c) Run a revision call supplying the constitution + draft + critique, printing the revised answer. Print all three so the improvement is visible.
2. **Reusable helper** — wrap the pattern in `constitutional_revise(prompt, principles)` that returns `(draft, critique, revision)`; run it on a second, different prompt (e.g. a factual answer that was overconfident) and print the trio.
3. **(Optional) effect of changing a principle** — add/remove one principle and show the revision changes accordingly, printing both revisions side by side.

## Architecture / workflow / diagram
Include an inline ASCII/Mermaid diagram in a Markdown cell for the output → critique vs constitution → revision loop:

```
            ┌─────────────────┐
  request ─▶│   LLM draft     │──┐
            └─────────────────┘  │ draft
                                 ▼
  constitution ─────▶ [ CRITIQUE: check draft vs each principle ]
  (principle 1,2,3)               │ list of violations
                                 ▼
                     [ REVISE: rewrite to satisfy principles ]
                                 │
                                 ▼
                          revised answer
         (optionally loop critique→revise again)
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
- [ ] Runs top-to-bottom via `pytest --nbmake 07-safety-and-alignment/04_constitutional_ai.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms (Constitutional AI, constitution, self-critique, revision) linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the draft→critique→revision diagram
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- Bai et al., "Constitutional AI: Harmlessness from AI Feedback" (https://arxiv.org/abs/2212.08073)
- Anthropic, "Claude's Constitution" (https://www.anthropic.com/news/claudes-constitution)
- Course glossary: `../docs/glossary.md#system-prompt`
