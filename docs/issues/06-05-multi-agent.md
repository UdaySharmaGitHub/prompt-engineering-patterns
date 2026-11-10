# [Notebook] 06-agentic-patterns/05 — Multi-Agent

<!-- issue-meta
title: "[Notebook] 06-agentic-patterns/05 — Multi-Agent"
labels:
  - "new notebook"
  - "module: agentic"
  - "help wanted"
-->


---

## Notebook to build
`06-agentic-patterns/05_multi_agent.ipynb`

## Summary
This notebook teaches the **multi-agent** pattern: rather than one model doing everything, several **specialized agents** (each a `chat` call with its own system prompt and role — e.g. researcher, writer, reviewer) collaborate on one task, coordinated by an **orchestrator** that routes messages between them. The reader builds a small 2–3 agent pipeline and sees how specialization and message passing improve the result, while weighing the added cost.

## Learning objectives
By the end of this notebook the reader can:
- Define a specialized agent as a role + system prompt and run it with `chat`.
- Build an orchestrator that routes work and passes messages between agents.
- Compose a 2–3 agent pipeline that collaborates to produce a single output.
- Judge when multi-agent is worth the extra calls and latency vs. a single agent.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Multi-Agent` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- **Restate "system prompt"** (1–2 sentences) so each agent's definition is clear standalone.
- **Specialized agents**: each agent is a focused role with its own system prompt (e.g. Researcher gathers points, Writer drafts, Reviewer critiques/polishes). Specialization keeps each prompt simple and each output high-quality.
- **Orchestrator**: a controller (plain Python) that decides which agent runs next and hands one agent's output to the next as input — a fixed pipeline here, but note routing can be dynamic.
- **Message passing**: the structured handoff between agents (one agent's output becomes the next agent's input); keep the contract between agents explicit.
- **Pipeline vs. debate/parallel**: mention this notebook uses a sequential pipeline; other topologies (parallel, debate, hierarchical) exist.
- **When multi-agent helps vs. adds cost**: helps when a task has genuinely distinct sub-roles or needs separation of concerns (draft vs. critique); adds latency, token cost, and coordination complexity — a single well-prompted agent is often enough. State this trade-off explicitly.
- **Pitfalls**: agents can drift off-brief without a clear contract; errors compound down the pipeline; more agents ≠ better; orchestration bugs (wrong handoff) are easy to introduce.

## Worked examples to include
1. **Define the agents** — Write 2–3 agent functions, each calling `chat` with a distinct `system` role prompt (e.g. `researcher(topic)`, `writer(notes)`, `reviewer(draft)`). `print` each agent's output when called directly on a tiny input.
2. **Orchestrate the pipeline** — Pick one task (e.g. "Write a short blog intro about X"). Run researcher → writer → reviewer, passing each output to the next, printing the intermediate handoffs and the final reviewed result.
3. *(Optional)* **Single-agent baseline** — Solve the same task with one `chat` call and `print` it alongside the pipeline output so the reader can compare quality vs. cost.

## Architecture / workflow / diagram
Include a Markdown cell with an ASCII (or Mermaid) diagram of the orchestrated pipeline:

```
                 ┌──────────── Orchestrator ────────────┐
                 │                                       │
 task ──> [ Researcher ] ──notes──> [ Writer ] ──draft──> [ Reviewer ] ──> final output
```

Or Mermaid:

```mermaid
graph LR
  Task --> Orchestrator
  Orchestrator --> Researcher
  Researcher -- notes --> Writer
  Writer -- draft --> Reviewer
  Reviewer -- final --> Output
```

Depict: the orchestrator coordinating specialized agents and the messages passed along the pipeline.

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
- [ ] Runs top-to-bottom via `pytest --nbmake 06-agentic-patterns/05_multi_agent.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms (multi-agent, specialized agent, orchestrator, message passing) linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the orchestrator + specialized-agents pipeline diagram described above
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- Anthropic — Building effective agents (orchestrator-workers, multi-agent): https://www.anthropic.com/research/building-effective-agents
- Course glossary: `../docs/glossary.md`
