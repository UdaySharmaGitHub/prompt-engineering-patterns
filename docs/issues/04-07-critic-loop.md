# [Notebook] 04-reasoning/07 — Critic Loop

<!-- issue-meta
title: "[Notebook] 04-reasoning/07 — Critic Loop"
labels:
  - "new notebook"
  - "module: reasoning"
  - "help wanted"
-->


---

## Notebook to build
`04-reasoning/07_critic_loop.ipynb`

## Summary
This notebook teaches the **Critic Loop** (self-refinement): a first call drafts an answer, a second "critic" call reviews and scores that draft, and its feedback drives a revision — repeating until the answer is good enough or a maximum number of rounds is hit. Splitting *generation* from *critique* lets the model catch its own mistakes it would not fix in a single pass. The reader will build the draft→critique→revise loop with an explicit stopping condition. This is the final, most engineering-heavy pattern in the reasoning module.

## Learning objectives
By the end of this notebook the reader can:
- Explain the critic loop and why a separate critique step improves an initial draft.
- Write distinct generator, critic, and reviser prompts (with a clear critic rubric).
- Implement an iterative loop with a stopping condition (quality threshold **or** max rounds).
- Recognise failure modes of self-critique and guard against infinite or unproductive loops.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Critic Loop` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the specific examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- Definition of the **critic loop** (a.k.a. self-refine / generate-critique-revise): iterate draft → critique → revise until satisfactory. Add a glossary entry for `critic loop`.
- The three roles and why they are separate calls/prompts: **generator** (produces a draft), **critic** (reviews against a rubric and gives actionable feedback + a score), **reviser** (rewrites the draft using the feedback).
- Giving the critic a **rubric**: concrete criteria (correctness, completeness, clarity, constraints met) and a numeric score so the loop has a measurable signal.
- The **stopping condition**: stop when the critic's score clears a threshold **or** a `max_rounds` cap is reached — always bound the loop.
- Passing feedback forward: the reviser prompt must include the previous draft *and* the critic's feedback.
- Why it helps: critique reframes the task as evaluation, surfacing errors the generator glossed over in one pass.
- Pitfalls: the model may be a poor judge of its own work (over-praise or endless nitpicking); loops can oscillate or never converge — hence `max_rounds`; extra calls add cost/latency; feedback that is vague yields no improvement.

## Worked examples to include
1. **Single draft → critique.** Ask the generator for a draft of a task with checkable quality (e.g. "Write a clear 4-step explanation of how DNS resolves a domain name" or a short function/spec). Then call the critic with a rubric to score it (e.g. 1–10) and list concrete issues. Print the draft and the critique.
2. **One revision round.** Feed the draft + critique into the reviser; print the revised answer and show how it addressed the feedback. Re-run the critic on the revision and print the new (higher) score.
3. **Full loop with stopping condition.** Wrap draft/critique/revise in a `while` loop bounded by `max_rounds` (e.g. 3) and a score threshold (e.g. ≥ 8). Print each round's score and the final accepted answer, and state why the loop stopped (threshold met vs. max rounds).

## Architecture / workflow / diagram
Include a Markdown cell with an inline ASCII diagram of the loop:

```
            ┌───────────────── revise (with feedback) ◀─┐
            ▼                                            │
task ──▶ draft ──▶ critic (score + feedback) ──▶ good enough? ──no──┘
                                                    │
                                                   yes / max rounds
                                                    ▼
                                                 final answer
```

Show the revise→critic cycle and both exit conditions (threshold met or max rounds).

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
- [ ] Includes the diagram / workflow described above (loop with a bounded stopping condition)
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- Madaan et al., 2023 — "Self-Refine: Iterative Refinement with Self-Feedback" (https://arxiv.org/abs/2303.17651)
- Course glossary: `../docs/glossary.md#critic-loop`
