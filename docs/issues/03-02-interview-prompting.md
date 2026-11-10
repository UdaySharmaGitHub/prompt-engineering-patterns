# [Notebook] 03-multi-turn/02 — Interview Prompting

<!-- issue-meta
title: "[Notebook] 03-multi-turn/02 — Interview Prompting"
labels:
  - "new notebook"
  - "module: multi-turn"
  - "help wanted"
-->


---

## Notebook to build
`03-multi-turn/02_interview_prompting.ipynb`

## Summary
This notebook teaches **interview prompting**: instructing the model to ask clarifying questions *before* answering, gathering requirements one turn at a time until it has enough to produce a good result. Instead of guessing from an underspecified request, the model interviews the user — reducing hallucination and rework. The reader learns to prompt for one question at a time, feed answers back into the conversation, and detect the stopping point where the model has enough information to deliver the final answer.

## Learning objectives
By the end of this notebook the reader can:
- Write a system prompt that makes the model ask clarifying questions before answering.
- Run a multi-turn loop that collects the model's questions and supplies answers.
- Keep the growing conversation in a `messages` history across turns.
- Detect when the model signals it has enough information and switch it to produce the final answer.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Interview Prompting` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the specific examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- The idea: for underspecified tasks, asking first beats guessing. The model gathers requirements through questions, lowering the chance of a wrong or [hallucinated](../docs/glossary.md#hallucination) answer.
- The system prompt that drives it: "Before answering, ask the user clarifying questions one at a time. Ask only what you still need. When you have enough to proceed, stop asking and produce the final answer prefixed with `FINAL:`."
- **One question per turn** — instruct the model to ask a single focused question, not a wall of questions; this mirrors a natural interview and keeps answers clean.
- Maintaining the conversation: append the model's question as an `assistant` message and the (scripted, in-notebook) answer as a `user` message, then re-send the full history. Because CI cannot type, the reader supplies answers as a list/dict of canned responses.
- **Stopping condition** — how to know the interview is done:
  - A sentinel the model is told to emit (e.g. a `FINAL:` prefix) that the loop checks for, or
  - A turn cap (ask at most N questions, then force the answer).
  Show detecting the sentinel to break the loop.
- Forcing the finish: if the cap is hit, send a final user turn like "You have enough information. Give the final answer now."
- Trade-offs: too many questions annoys the user; too few defeats the purpose. Tune with a max-questions budget.
- Pitfall: the model asks everything at once — tighten the "one at a time" instruction.
- Pitfall: the model answers immediately without interviewing — strengthen the system prompt ("Do NOT answer until you have asked at least one clarifying question").
- Pitfall: never emitting the sentinel → infinite loop; always pair the sentinel check with a turn cap as a safety net.

## Worked examples to include
1. **Single clarifying question.** Give a deliberately vague request ("Help me plan a trip."). With the interview system prompt, make one `chat` call and print the model's first clarifying question (e.g. "Where would you like to go?") to show it asks instead of guessing.
2. **Full interview loop to a final answer.** Drive a loop: start with the vague request and a list of canned answers (e.g. destination, dates, budget). On each iteration, send history, print the model's question, append a canned `user` answer, and continue. Break when the reply starts with `FINAL:` or the question budget (e.g. 4) is exhausted. Print the complete transcript and the final answer.
3. **Forced finish at the cap.** Run the same loop but with fewer canned answers than questions; when the cap is reached, send "You have enough information; answer now." and print the forced final answer — demonstrating the safety net.

## Architecture / workflow / diagram
Include an inline ASCII/Mermaid diagram in a markdown cell depicting the ask → answer → ask → … → final-answer loop with the stop check:

```
 vague request
      │
      ▼
   ┌────────────── model asks a question
   │                     │
   │                answer appended to history
   │                     │
   │             enough info?  ── no ──┐
   └───────────────────────────────────┘
                 │ yes (FINAL: sentinel or cap hit)
                 ▼
            final answer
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
- Course glossary: [system prompt](../docs/glossary.md#system-prompt), [hallucination](../docs/glossary.md#hallucination)
