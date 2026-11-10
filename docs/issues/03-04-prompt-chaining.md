# [Notebook] 03-multi-turn/04 — Prompt Chaining

<!-- issue-meta
title: "[Notebook] 03-multi-turn/04 — Prompt Chaining"
labels:
  - "new notebook"
  - "module: multi-turn"
  - "help wanted"
-->


---

## Notebook to build
`03-multi-turn/04_prompt_chaining.ipynb`

## Summary
This notebook teaches **prompt chaining**: breaking a complex task into a pipeline of focused LLM calls, where each call's output becomes the next call's input. One prompt that tries to do everything at once is error-prone; a chain of small, single-purpose steps is easier to control, debug, and test. The reader learns to decompose a task, pass intermediate results between steps, and build a short extract → transform → summarise pipeline.

## Learning objectives
By the end of this notebook the reader can:
- Explain prompt chaining and when a pipeline beats a single mega-prompt.
- Decompose a task into focused steps, each with one clear job.
- Pass one call's output into the next call as input.
- Build and run a 2–3 step chain end to end, printing each intermediate result.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Prompt Chaining` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the specific examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- What [prompt chaining](../docs/glossary.md#prompt-chaining) is: the output of one call is passed as (part of) the input to the next, forming a pipeline of focused steps.
- Why chain instead of one big prompt: each step is simpler, more reliable, independently testable/debuggable, and you can inspect intermediate results; a single prompt doing extract+transform+summarise at once tends to drop or blur sub-tasks.
- **Decomposition** — turning a goal into ordered steps, each with a single responsibility and a clear input/output contract (e.g. step 2 expects the JSON step 1 produced).
- **Passing intermediate results** — capture `out1 = chat(...)`, then interpolate `out1` into step 2's prompt (link back to prompt templates conceptually; re-explain in a sentence, don't assume). Keep each step's prompt tightly scoped to its input.
- Designing the hand-off contract: make step 1 output something easy for step 2 to consume (e.g. a list or JSON), so the chain does not rely on fuzzy prose.
- Difference from a multi-turn conversation: chaining uses *separate, independent* calls wired together in Python, not one growing `messages` history. Each step can even use a different `system` prompt. Mention this contrast explicitly.
- Error propagation: a mistake in an early step flows downstream; validate or constrain intermediate outputs where it matters.
- Pitfall: passing an entire verbose step-1 answer when step 2 only needs one field — trim/parse the hand-off to keep it clean and cheap.
- Pitfall: steps that are not actually independent (step 2 needs context step 1 discarded) — include the needed context in the hand-off.
- Good practice: wrap each step in a small function (`step_extract`, `step_transform`, `step_summarise`) so the chain reads top-to-bottom and is testable.

## Worked examples to include
1. **Two-step chain (extract → summarise).** Step 1: from a paragraph of text, extract the key facts as a bullet list. Step 2: feed that bullet list into a second prompt that produces a one-sentence summary. Print the step-1 output and the step-2 output separately so the hand-off is visible.
2. **Three-step chain (extract → transform → summarise).** Step 1: extract entities from a short product review into JSON (e.g. `{product, pros, cons}`). Step 2: transform that JSON into a structured recommendation ("buy / wait / avoid" with a reason). Step 3: summarise the recommendation into a tweet-length line. Print all three intermediate results, each labelled, to show data flowing through the pipeline.
3. **Wrapped as functions.** Refactor the three-step chain into `step_extract(text)`, `step_transform(data)`, `step_summarise(rec)` and a `run_chain(text)` that composes them. Call `run_chain` on one input and print the final result, demonstrating a reusable, testable pipeline.

## Architecture / workflow / diagram
Include an inline ASCII/Mermaid diagram in a markdown cell showing step1 → output → step2 → output → step3:

```
 input text
     │
     ▼
 ┌─ step 1: extract ─┐   output₁ (facts / JSON)
 └───────────────────┘        │
                              ▼
                     ┌─ step 2: transform ─┐   output₂ (recommendation)
                     └─────────────────────┘        │
                                                    ▼
                                           ┌─ step 3: summarise ─┐  final answer
                                           └─────────────────────┘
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
- Course glossary: [prompt chaining](../docs/glossary.md#prompt-chaining)
- Anthropic: [Chain complex prompts for stronger performance](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/chain-prompts)
