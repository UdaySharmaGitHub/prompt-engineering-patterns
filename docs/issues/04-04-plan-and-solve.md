# [Notebook] 04-reasoning/04 — Plan-and-Solve

<!-- issue-meta
title: "[Notebook] 04-reasoning/04 — Plan-and-Solve"
labels:
  - "new notebook"
  - "module: reasoning"
  - "help wanted"
-->


---

## Notebook to build
`04-reasoning/04_plan_and_solve.ipynb`

## Summary
This notebook teaches **Plan-and-Solve** prompting: instructing the model to first write an explicit plan — a list of steps it intends to carry out — and then execute that plan to produce the answer. Separating planning from execution reduces the "missed step" and calculation errors common when a model improvises its reasoning. The reader will contrast Plan-and-Solve with plain Chain-of-Thought and see how an upfront plan produces more complete, organised solutions.

## Learning objectives
By the end of this notebook the reader can:
- Explain Plan-and-Solve and why writing a plan before executing improves completeness.
- Write a prompt that first elicits a plan, then directs execution of that plan.
- Compare Plan-and-Solve output against a plain Chain-of-Thought baseline.
- Decide when an explicit plan is worth the extra tokens.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Plan-and-Solve` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the specific examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- Definition of **Plan-and-Solve (PS)**: prompt the model to "first understand the problem and devise a plan, then carry out the plan step by step to find the answer." Add a glossary entry for `plan-and-solve`.
- The explicit two-part output: a **plan** (ordered intended steps) followed by **execution** (working each step to the answer).
- The "PS+" refinement: adding detailed instructions to the plan (e.g. "extract relevant variables, compute intermediate results, pay attention to calculation") to cut arithmetic/omission errors.
- Why it helps over plain CoT: committing to a plan first reduces skipped steps and keeps long solutions organised; the plan acts as a checklist during execution.
- Contrast with least-to-most: Plan-and-Solve writes one plan and executes it in a single reasoning pass; least-to-most solves separately-generated sub-problems in sequential calls. (Mention in one sentence only — standalone.)
- Pitfalls: a flawed plan leads to a confidently wrong execution; longer output costs more tokens; for trivial tasks the plan is overhead.

## Worked examples to include
1. **Plan-and-Solve in one call.** Pose a multi-step problem (e.g. a rate/time word problem or a small multi-constraint scheduling question). Use a prompt that asks the model to output a numbered **Plan** section and then an **Execution** section ending in a final answer. Print the full response showing both sections.
2. **Plan-and-Solve vs. plain CoT.** Run the same problem with (a) a plain "Let's think step by step." prompt and (b) the Plan-and-Solve prompt. Print both and discuss how the plan improves structure/completeness.
3. **(Optional) Separate plan then execute (two calls).** First call returns only the plan; second call is given the plan back and asked to execute it. Print the plan and the executed answer separately to show the two phases explicitly.

## Architecture / workflow / diagram
Include a Markdown cell with an inline ASCII diagram:

```
task ──▶ devise PLAN ──▶ execute plan step by step ──▶ answer
          (1. …          (work step 1,
           2. …           work step 2, …)
           3. …)
```

Make clear the plan is produced first and then followed during execution.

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
- Wang et al., 2023 — "Plan-and-Solve Prompting: Improving Zero-Shot Chain-of-Thought Reasoning by Large Language Models" (https://arxiv.org/abs/2305.04091)
- Course glossary: `../docs/glossary.md#plan-and-solve`
