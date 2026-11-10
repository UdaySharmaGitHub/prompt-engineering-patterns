# [Notebook] 04-reasoning/03 — Least-to-Most Prompting

<!-- issue-meta
title: "[Notebook] 04-reasoning/03 — Least-to-Most Prompting"
labels:
  - "new notebook"
  - "module: reasoning"
  - "help wanted"
-->


---

## Notebook to build
`04-reasoning/03_least_to_most.ipynb`

## Summary
This notebook teaches **Least-to-Most Prompting**: explicitly decomposing a hard problem into an ordered list of sub-problems from easiest to hardest, then solving them in sequence while feeding each sub-answer forward into the next step. It targets *compositional* problems where the final answer depends on earlier intermediate results. The reader will watch a problem that is fragile under one-shot Chain-of-Thought become reliable when solved stage by stage.

## Learning objectives
By the end of this notebook the reader can:
- Explain least-to-most prompting and how it differs from plain step-by-step reasoning.
- Decompose a compositional problem into ordered sub-problems (decomposition stage).
- Solve sub-problems sequentially, injecting each previous answer into the next prompt (solution stage).
- Identify problems that generalise better with least-to-most than with single-pass CoT.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Least-to-Most Prompting` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the specific examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- Definition of **least-to-most prompting**: a two-phase method — (1) *decomposition*: break the problem into ordered sub-problems, easiest first; (2) *sequential solving*: answer each sub-problem in order, passing earlier answers forward. Add a glossary entry for `least-to-most prompting`.
- Why ordering matters: later sub-problems depend on the results of earlier ones (compositionality); solving easy parts first builds the context the hard parts need.
- The key mechanism: each solution call includes the original problem plus the already-solved sub-problems and their answers.
- Contrast with CoT: CoT produces one undivided reasoning pass; least-to-most makes the decomposition *explicit and separate* and solves pieces in distinct steps, which generalises better to problems harder than any seen in the prompt.
- Pitfalls: a wrong decomposition propagates errors downstream; it uses multiple calls (cost/latency); over-decomposing trivial problems wastes effort.
- Practical tip: have the model emit the sub-problem list in a parseable form (numbered list) so code can iterate over it.

## Worked examples to include
1. **Decomposition stage.** Give a compositional word problem (e.g. "Anna has twice as many marbles as Ben. Ben has 3 fewer than Carl. Carl has 10. How many does Anna have?"). Prompt the model to output *only* an ordered list of sub-problems (easiest→hardest). Print the list.
2. **Sequential solution stage.** Loop over the sub-problems: for each, call `chat()` with the original problem plus all previously solved `(sub-problem, answer)` pairs, append the new answer, and print each step's intermediate answer. End by printing the final composed answer.
3. **(Optional) Contrast run.** Solve the same problem with a single plain CoT call and compare; discuss why the staged version is more robust on harder variants.

## Architecture / workflow / diagram
Include a Markdown cell with an inline ASCII diagram:

```
problem ──▶ decompose ──▶ [ sub-Q1(easy) → sub-Q2 → sub-Q3(hard) ]
                               │ answer1 ─┐
                                          ▼
                               solve sub-Q2 with answer1 ─┐
                                                          ▼
                                          solve sub-Q3 with answer1,answer2 ──▶ final answer
```

Show answers chaining forward from easy to hard.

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
- Zhou et al., 2022 — "Least-to-Most Prompting Enables Complex Reasoning in Large Language Models" (https://arxiv.org/abs/2205.10625)
- Course glossary: `../docs/glossary.md#least-to-most-prompting`
