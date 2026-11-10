# [Notebook] 06-agentic-patterns/02 — ReAct Agent

<!-- issue-meta
title: "[Notebook] 06-agentic-patterns/02 — ReAct Agent"
labels:
  - "new notebook"
  - "module: agentic"
  - "help wanted"
-->


---

## Notebook to build
`06-agentic-patterns/02_react_agent.ipynb`

## Summary
This notebook teaches the **ReAct** pattern (Reason + Act): the model interleaves a **Thought** (reasoning in words), an **Action** (a tool call), and an **Observation** (the tool's result), looping until it has enough information to give a final **Answer**. ReAct turns a one-shot tool call into a multi-step agent that can chain lookups. The reader builds a small ReAct loop that answers a question needing one or two tool calls.

## Learning objectives
By the end of this notebook the reader can:
- Describe the Thought → Action → Observation → (loop) → Answer cycle.
- Write the transcript format that drives ReAct and parse an Action out of the model's output.
- Implement a loop that runs the chosen tool, appends the Observation, and re-prompts.
- Define a correct stopping condition (final Answer reached, or max steps hit).

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# ReAct Agent` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- **Restate "tool"** (1–2 sentences) so the notebook stands alone.
- **Reason + Act**: ReAct combines chain-of-thought reasoning (Thought) with acting in the environment (Action), so the model can plan, act, see the result, and re-plan.
- **The transcript format**: a strict text protocol the model must follow, e.g.
  `Thought: <reasoning>` / `Action: <tool>[<input>]` / `Observation: <result>` repeated, ending with `Answer: <final>`.
- **The loop mechanics**: prompt with the question + format instructions + available tools; read the model's output; if it contains an `Action`, run the tool and append an `Observation`; re-prompt with the growing transcript; repeat.
- **Parsing the Action**: extract the tool name and input from the model's text (e.g. regex or simple string parsing) and dispatch to the matching function.
- **Stopping condition**: stop when the model emits `Answer:`, and *also* cap iterations (e.g. `max_steps = 5`) to prevent infinite loops if it never converges.
- **Pitfalls**: the model may deviate from the format (handle gracefully); it may loop or repeat the same Action; a wrong Observation derails later steps; always enforce the max-step cap.

## Worked examples to include
1. **Define 1–2 tools** — e.g. a `lookup(fact)` over a small dict and/or a `calculator`. Write the Python functions and a dispatch map. `print` a direct call to confirm they work.
2. **Run the ReAct loop** — Ask a question that needs at least one tool call (e.g. "Look up the population of CityX, then tell me double it."). Run the loop, printing each `Thought`, `Action`, and `Observation` as it happens, then the final `Answer`. Expected output: a visible multi-step transcript ending in the correct answer.
3. *(Optional)* **Hit the max-step cap** — Show the loop terminating cleanly when `max_steps` is reached without an Answer, printing a fallback message.

## Architecture / workflow / diagram
Include a Markdown cell with an ASCII (or Mermaid) diagram of the ReAct loop:

```
          ┌─────────────────────────────────────────┐
          ▼                                          │
question ─> Thought ─> Action ─> Observation ────────┘  (loop until Answer or max_steps)
                                      │
                                      └─> Answer
```

Depict: the cycle of Thought → Action → Observation feeding back into the next Thought, with exits to a final Answer or a max-steps cap.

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

```python
def tool(name, description, properties, required=None):
    """Build a tool / function definition dict."""
    return {
        "name": name,
        "description": description,
        "input_schema": {
            "type": "object",
            "properties": properties,
            "required": required if required is not None else list(properties),
        },
    }


def string_prop(description):
    return {"type": "string", "description": description}


def number_prop(description):
    return {"type": "number", "description": description}


def boolean_prop(description):
    return {"type": "boolean", "description": description}
```

Requires only `pip install openai python-dotenv` and a local `.env` with `API_KEY` and `API_BASE_URL`.

## Acceptance criteria
- [ ] Follows the 6-part cell structure
- [ ] Runs top-to-bottom via `pytest --nbmake 06-agentic-patterns/02_react_agent.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms (ReAct, Thought/Action/Observation, agent loop, stopping condition) linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the Thought→Action→Observation→Answer loop diagram described above
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- Yao et al., "ReAct: Synergizing Reasoning and Acting in Language Models" (2022): https://arxiv.org/abs/2210.03629
- Course glossary: `../docs/glossary.md`
