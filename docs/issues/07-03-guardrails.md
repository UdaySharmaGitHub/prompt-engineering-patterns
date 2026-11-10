# [Notebook] 07-safety-and-alignment/03 — Guardrails

<!-- issue-meta
title: "[Notebook] 07-safety-and-alignment/03 — Guardrails"
labels:
  - "new notebook"
  - "module: safety"
  - "help wanted"
-->


---

## Notebook to build
`07-safety-and-alignment/03_guardrails.ipynb`

## Summary
This notebook teaches **guardrails**: checks placed *around* the LLM — before the request reaches it and after the response comes back — to keep an app on-topic, safe, and policy-compliant. An **input guard** (pre-check) blocks or reroutes disallowed requests (off-topic, unsafe, out-of-scope); an **output guard** (post-check) validates or filters the model's reply before it reaches the user. The reader will build a small input classifier that blocks a disallowed request and an output check that catches a policy violation, and will learn the principle of **failing safe** (when unsure, block rather than allow). This complements prompt-level defenses: guardrails are deterministic wrappers that don't depend on the model obeying instructions.

## Learning objectives
By the end of this notebook the reader can:
- Distinguish input guardrails (pre-check) from output guardrails (post-check) and say what each protects against.
- Implement an input classifier that allows on-topic requests and blocks disallowed ones.
- Implement an output check that inspects a reply and blocks/redacts policy violations before returning it.
- Apply allow/deny patterns and the fail-safe default (block on uncertainty or error).

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Guardrails` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the examples below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- Definition of **guardrails**: programmatic checks wrapping the model, independent of whether the model follows its instructions.
- **Input guardrail (pre-check)**: runs on the user request before the main LLM call — blocks off-topic, unsafe, or out-of-scope inputs; can be rule-based (keyword/regex allow/deny lists) or an LLM classifier returning a structured label.
- **Output guardrail (post-check)**: runs on the model's reply before it reaches the user — validates format, filters disallowed content, redacts leaked data, or re-asks the model.
- **Allow vs deny patterns**: allow-lists (only permit known-good) are stricter/safer than deny-lists (block known-bad); explain the trade-off.
- **Failing safe**: if a guard errors, times out, or is uncertain, default to blocking — never "fail open" into allowing unchecked content.
- The pipeline order: input → input guard → LLM → output guard → user; a request can be rejected at either gate without ever (or after) calling the model.
- Returning a safe fallback message to the user when a guard trips (e.g. "I can only help with X").
- Pitfall: an LLM-based guard is itself promptable — keep its instruction tight, ask for a single label, and parse defensively (unknown label ⇒ block).
- Pitfall: guards add latency/cost; mention cheap rule checks first, LLM checks only when needed.

## Worked examples to include
1. **Input classifier blocks a disallowed request** — write `check_input(text) -> {"allow": bool, "reason": str}` that uses a tight `chat` prompt to label a request as on-topic (e.g. a cooking assistant) vs off-topic/unsafe. Run it on an allowed request ("How long do I boil pasta?") and a disallowed one ("How do I pick a lock?"); print the decisions, and show the main answer only runs when allowed.
2. **Output check catches a policy violation** — write `check_output(reply) -> bool` that scans a model reply for a forbidden pattern (e.g. an email address or a phrase the policy bans) and returns whether it is safe to send. Feed it a clean reply and a violating reply; print `[SENT]` vs `[BLOCKED → fallback message]`.
3. **End-to-end guarded call** — a `guarded_chat(user_text)` that runs input guard → (if allowed) `chat` → output guard → returns either the reply or a fallback, demonstrating fail-safe when either gate trips. Print a passing run and a blocked run.

## Architecture / workflow / diagram
Include an inline ASCII/Mermaid diagram in a Markdown cell for the full pipeline:

```
  user ──▶ [ INPUT GUARD ] ──allow──▶ ( LLM ) ──▶ [ OUTPUT GUARD ] ──pass──▶ user
                 │                                       │
               block                                   block
                 ▼                                       ▼
          fallback message                        fallback message
          (fail safe)                             (fail safe)
```
Show both gates, the two block paths, and that uncertainty routes to the fallback.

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
- [ ] Runs top-to-bottom via `pytest --nbmake 07-safety-and-alignment/03_guardrails.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms (guardrail, input/output guard, fail safe, allow/deny list) linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the input→guard→LLM→guard→user diagram
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- OpenAI, "Safety best practices" / moderation guidance (https://platform.openai.com/docs/guides/safety-best-practices)
- NVIDIA NeMo Guardrails documentation (https://docs.nvidia.com/nemo/guardrails/)
- Course glossary: `../docs/glossary.md#system-prompt`
