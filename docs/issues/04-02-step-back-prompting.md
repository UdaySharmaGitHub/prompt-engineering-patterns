# [Notebook] 04-reasoning/02 — Step-Back Prompting

<!-- issue-meta
title: "[Notebook] 04-reasoning/02 — Step-Back Prompting"
labels:
  - "new notebook"
  - "module: reasoning"
  - "help wanted"
-->


---

## Notebook to build
`04-reasoning/02_step_back_prompting.ipynb`

## Summary
This notebook teaches **Step-Back Prompting**: before answering a specific question, first ask the model a more general, abstract question — a governing principle, definition, or high-level concept — and then use that answer to ground the specific one. It is especially effective on knowledge-intensive questions where jumping straight to specifics leads the model to miss or misapply the underlying rule. The reader will compare a direct answer against a two-stage step-back answer and see the accuracy and grounding improve.

## Learning objectives
By the end of this notebook the reader can:
- Explain what step-back prompting is and why abstracting to a general principle first improves knowledge-intensive answers.
- Write a prompt that elicits a good "step-back" question from a specific one.
- Chain two calls — principle first, then grounded specific answer — passing the first result into the second prompt.
- Judge which kinds of questions benefit from stepping back versus answering directly.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Step-Back Prompting` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the specific examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- Definition of **step-back prompting**: derive a more general/abstract question from the specific one, answer the general question to recover the governing principle, then answer the specific question using that principle. Add a glossary entry for `step-back prompting`.
- The two-stage structure: (1) *abstraction* — "What general concept/principle is needed to answer this?"; (2) *reasoning* — answer the specific question grounded in that principle.
- Why it helps: it prevents the model from latching onto surface details and forces it to retrieve the relevant rule first; strong on physics/chemistry/history and other knowledge-intensive tasks.
- How to prompt for a good step-back question (ask for the underlying concept/principle, not a paraphrase of the original).
- How to feed the principle forward: include the first answer as context in the second prompt.
- Contrast with plain CoT: CoT reasons forward through *this* problem; step-back first zooms *out* to the general case, then back in.
- Pitfalls: a bad or overly broad step-back question can mislead; it doubles the number of calls (latency/cost); not worth it for simple factual lookups.

## Worked examples to include
1. **Direct vs. step-back on a knowledge question.** Pose a specific question whose answer depends on a principle (e.g. "If the pressure of an ideal gas is tripled while temperature is held constant, what happens to its volume?"). Answer it directly, then run the step-back pipeline (first ask "What physical law governs the relationship between pressure and volume at constant temperature?", get Boyle's Law, then answer the specific question using it). Print both and highlight the grounding.
2. **Generating the step-back question automatically.** Take a specific question and prompt the model to produce the general/abstract question itself; print the generated step-back question, then its principle answer, then the final grounded answer — a fully chained 3-call flow.
3. **(Optional) A case where stepping back is unnecessary.** Show a simple factual question where direct answering is fine, to teach judgement about when to apply the technique.

## Architecture / workflow / diagram
Include a Markdown cell with an inline ASCII diagram:

```
specific Q ──▶ step-back (general Q) ──▶ principle ──▶ specific answer
     │                                      ▲
     └──────────── grounds ─────────────────┘
```

Depict two LLM calls: the first produces the principle, which is injected into the second call that produces the final answer.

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
- Zheng et al., 2023 — "Take a Step Back: Evoking Reasoning via Abstraction in Large Language Models" (https://arxiv.org/abs/2310.06117)
- Course glossary: `../docs/glossary.md#step-back-prompting`
