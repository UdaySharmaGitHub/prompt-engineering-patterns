# [Notebook] 04-reasoning/01 — Chain-of-Thought (CoT)

<!-- issue-meta
title: "[Notebook] 04-reasoning/01 — Chain-of-Thought (CoT)"
labels:
  - "new notebook"
  - "module: reasoning"
  - "help wanted"
-->


---

## Notebook to build
`04-reasoning/01_chain_of_thought.ipynb`

## Summary
This notebook teaches **Chain-of-Thought (CoT)** prompting: asking the model to spell out its intermediate reasoning *before* committing to a final answer. It is the first lesson in the reasoning module and the foundation every later technique (step-back, least-to-most, self-consistency, tree-of-thoughts) builds on. The reader will see first-hand how a problem the model gets *wrong* when answering directly becomes *correct* once it reasons step by step, and will learn how to cleanly separate the reasoning trace from the final answer so downstream code can use it.

## Learning objectives
By the end of this notebook the reader can:
- Explain what Chain-of-Thought prompting is and why eliciting intermediate steps improves accuracy on arithmetic and logic tasks.
- Trigger **zero-shot CoT** with a cue like "Let's think step by step" and distinguish it from **few-shot CoT** (worked exemplars in the prompt).
- Reliably separate the reasoning trace from the final answer (e.g. a `Final answer:` delimiter) so the answer can be parsed programmatically.
- Recognise when CoT helps and when it adds cost without benefit.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Chain-of-Thought (CoT)` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the specific examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- Definition of **Chain-of-Thought**: prompting the model to produce intermediate reasoning steps before the final answer. Link/add a glossary entry for `chain-of-thought`.
- *Why* it helps: generating steps gives the model more "thinking tokens" to decompose multi-step arithmetic/logic, reducing errors that come from jumping straight to an answer.
- **Zero-shot CoT**: appending a trigger phrase such as "Let's think step by step." to an ordinary prompt — no examples required.
- **Few-shot CoT**: including one or more *worked* question→reasoning→answer exemplars in the prompt so the model imitates the reasoning style; note it costs more tokens but can steer the format precisely.
- The distinction between the **reasoning trace** and the **final answer**, and why mixing them makes answers hard to parse.
- A robust pattern for separating them: instruct the model to end with a fixed delimiter (e.g. `Final answer: <X>`) and parse the text after it.
- Pitfalls: CoT can still produce a confident-but-wrong trace (plausible reasoning ≠ correct); it adds latency and token cost; for trivial lookups it is wasted; the reasoning text is not a faithful audit of internal computation.
- When to prefer CoT: multi-step word problems, logic/deduction, anything needing intermediate state.

## Worked examples to include
1. **Direct vs. CoT on a word problem.** Ask a multi-step arithmetic word problem (e.g. "A shop sold 3 boxes of 12 apples, gave away 7, then received 2 more boxes — how many apples now?") first with `chat()` plainly, then again with "Let's think step by step." appended. Print both; the direct answer should be noticeably more error-prone and the CoT answer correct. Show the printed reasoning.
2. **Zero-shot CoT with answer extraction.** Re-ask the same (or a similar logic) problem instructing the model to finish with `Final answer: <number>`. Parse out the final answer with simple string handling and print both the trace and the extracted answer separately.
3. **Few-shot CoT (optional).** Provide two short exemplars (question + reasoning + `Final answer:`) in the prompt, then pose a new question of the same type. Print the response to show the model matching the demonstrated reasoning format.

## Architecture / workflow / diagram
Include a Markdown cell with an inline ASCII diagram of the CoT flow:

```
          ┌──────────────────┐
question → │  reasoning steps │ → final answer
          │  (step 1,2,3…)   │
          └──────────────────┘
   "Let's think step by step."
```

Emphasise that the reasoning steps are generated *before* and *separately from* the final answer.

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
- Wei et al., 2022 — "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models" (https://arxiv.org/abs/2201.11903)
- Kojima et al., 2022 — "Large Language Models are Zero-Shot Reasoners" (https://arxiv.org/abs/2205.11916)
- Course glossary: `../docs/glossary.md#chain-of-thought`
