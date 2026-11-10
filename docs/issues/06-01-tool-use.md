# [Notebook] 06-agentic-patterns/01 — Tool Use

<!-- issue-meta
title: "[Notebook] 06-agentic-patterns/01 — Tool Use"
labels:
  - "new notebook"
  - "module: agentic"
  - "help wanted"
-->


---

## Notebook to build
`06-agentic-patterns/01_tool_use.ipynb`

## Summary
This notebook teaches **tool use** (a.k.a. function calling): how to give the model a set of callable functions, let it decide which to call and with what arguments, run that function in Python, and feed the result back so the model can produce a final answer. The reader defines a tool schema with the inline tool-schema helpers, handles the model's `tool_call`, dispatches it to a real Python function, and returns the result. This is the building block every later agentic pattern (ReAct, reflection, multi-agent) relies on.

## Learning objectives
By the end of this notebook the reader can:
- Explain why tools extend an LLM beyond text (calculation, live data, actions it cannot do from memory).
- Define a tool schema with `tool`, `string_prop`, `number_prop`, and `boolean_prop` defined inline in the setup cell.
- Trace the full request → `tool_call` → execute → return result → final answer loop.
- Dispatch a model-requested tool call to the matching Python function and feed the result back.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Tool Use` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- **Why tools**: LLMs can't reliably do arithmetic, look up today's weather, or take actions; a tool is a function the model can ask the host program to run.
- **Tool schema**: a JSON description of the tool's `name`, `description`, and typed input parameters. Show `tool(name, description, properties, required)` and the property builders `string_prop`, `number_prop`, `boolean_prop` defined inline in the setup cell. Note `required` defaults to all properties when omitted.
- **The control loop**: (1) send the user message plus the tool definitions; (2) model responds with a `tool_call` naming a tool and arguments (not a final answer); (3) the host parses the call, runs the matching Python function; (4) the result is sent back to the model as a tool result; (5) the model produces the final natural-language answer.
- **Dispatch**: map the tool name the model returns to the actual Python callable (e.g. a dict `{"calculator": calculator_fn}`) and pass the model-supplied arguments.
- **The model chooses, the host executes**: stress that the model never runs code itself — it only *requests* a call; your code decides whether and how to run it.
- **Pitfalls**: the model may hallucinate arguments or call a tool that doesn't exist; validate inputs before executing; descriptions must be clear or the model picks wrong tools; a tool can be called zero, one, or multiple times.

## Worked examples to include
1. **Define a tool** — Build a `calculator` (or `get_weather`) tool definition using `tool(...)` with `number_prop`/`string_prop` properties, and write the backing Python function. `print` the schema dict so the reader sees its shape.
2. **Let the model call it** — Send a user question that needs the tool (e.g. "What is 347 × 29?"), pass the tool definition, and `print` the model's `tool_call` (tool name + arguments).
3. **Execute and return** — Dispatch the call to the Python function, send the result back to the model, and `print` the final answer that incorporates the computed result.

## Architecture / workflow / diagram
Include a Markdown cell with an ASCII (or Mermaid) diagram of the tool-use loop:

```
user ──> [ LLM ] ──tool_call(name,args)──> [ run Python function ] ──result──> [ LLM ] ──> final answer
```

Depict: the user message plus tool schema going to the LLM, the LLM emitting a tool call instead of an answer, the host running the function, the result flowing back into the LLM, and the final answer.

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
- [ ] Runs top-to-bottom via `pytest --nbmake 06-agentic-patterns/01_tool_use.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms (tool / function calling, tool schema, tool_call, dispatch) linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the user→LLM→tool_call→execute→result→answer diagram described above
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- Anthropic docs — Tool use (function calling): https://docs.anthropic.com/en/docs/build-with-claude/tool-use
- Course glossary: `../docs/glossary.md`
