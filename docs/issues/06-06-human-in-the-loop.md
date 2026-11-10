# [Notebook] 06-agentic-patterns/06 — Human-in-the-Loop

<!-- issue-meta
title: "[Notebook] 06-agentic-patterns/06 — Human-in-the-Loop"
labels:
  - "new notebook"
  - "module: agentic"
  - "help wanted"
-->


---

## Notebook to build
`06-agentic-patterns/06_human_in_the_loop.ipynb`

## Summary
This notebook teaches the **human-in-the-loop (HITL)** pattern: before taking a risky or irreversible action, the agent pauses at a **checkpoint** and asks a human to **approve, reject, or edit** the proposed action. Only after approval does it execute. The reader builds an agent that proposes an action and waits for human input (simulated with `input()` or a mock so the notebook still runs in CI), then branches on the decision.

## Learning objectives
By the end of this notebook the reader can:
- Explain why risky agent actions should require human approval (safety, reversibility, accountability).
- Insert a checkpoint that pauses the agent before executing a proposed action.
- Handle the three outcomes — approve, reject, edit — and branch accordingly.
- Simulate human input in a notebook so it runs non-interactively in tests.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Human-in-the-Loop` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- **Restate "action / tool call"** (1–2 sentences) so the notebook stands alone.
- **Why HITL**: some actions are irreversible or high-stakes (sending email, deleting data, spending money); a human checkpoint prevents the agent from acting wrongly at full autonomy.
- **Checkpoint placement**: the agent *proposes* an action and stops; execution is gated behind human sign-off. Only "risky" actions need a checkpoint — low-risk ones can run freely (mention this cost/safety trade-off).
- **Three outcomes**: **approve** (run the action as proposed), **reject** (skip it, maybe ask the agent to try again), **edit** (human modifies the action/arguments, then run the edited version).
- **Simulating the human**: use `input()` for interactive use, but provide a mock/approval function (e.g. a variable or a stub returning "approve") so the notebook runs top-to-bottom under `pytest --nbmake` without blocking on stdin. Make the simulated choice explicit and printed.
- **Executing after approval**: only call the real function when approved (or edited); on reject, print that the action was skipped.
- **Pitfalls**: blocking on `input()` in CI will hang — always guard with a mock path; humans can rubber-stamp (approval fatigue); editing must re-validate the action; log what was approved for accountability.

## Worked examples to include
1. **Agent proposes an action** — The agent (via `chat`) proposes a concrete action, e.g. a draft email or a shell/file operation, returned as structured text. `print` the proposed action.
2. **Approval checkpoint** — Implement a `request_approval(action)` that returns `"approve" | "reject" | "edit"`, defaulting to a mock decision so CI passes. On **approve**, execute (a safe stub, e.g. `print("SENT: ...")`); on **reject**, `print` that it was skipped; on **edit**, apply an edited version and execute. Print the branch taken.
3. *(Optional)* **Edit path** — Show the human editing the proposed action (e.g. changing the recipient or wording) and the agent executing the edited version.

## Architecture / workflow / diagram
Include a Markdown cell with an ASCII (or Mermaid) diagram of the HITL checkpoint:

```
agent ──> propose action ──> [ human checkpoint ]
                                 ├─ approve ─> execute ─> result
                                 ├─ edit ────> execute edited ─> result
                                 └─ reject ──> skip (optionally re-plan)
```

Depict: the agent proposing an action, a human checkpoint with three branches (approve / edit / reject), and execution happening only on approve or edit.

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
- [ ] Runs top-to-bottom via `pytest --nbmake 06-agentic-patterns/06_human_in_the_loop.ipynb` (no blocking on stdin — use the mock path)
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms (human-in-the-loop, checkpoint, approve/reject/edit) linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the propose→approve/edit/reject→execute diagram described above
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- Anthropic — Building effective agents (autonomy & human oversight): https://www.anthropic.com/research/building-effective-agents
- Course glossary: `../docs/glossary.md`
