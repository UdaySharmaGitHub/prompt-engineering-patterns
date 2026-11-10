# [Notebook] 04-reasoning/05 — Self-Consistency

<!-- issue-meta
title: "[Notebook] 04-reasoning/05 — Self-Consistency"
labels:
  - "new notebook"
  - "module: reasoning"
  - "help wanted"
-->


---

## Notebook to build
`04-reasoning/05_self_consistency.ipynb`

## Summary
This notebook teaches **Self-Consistency**: instead of trusting a single reasoning chain, sample *several* independent chains at higher temperature, extract the final answer from each, and take the **majority vote**. Because there are many correct reasoning paths but errors tend to be idiosyncratic, aggregating over samples markedly improves reliability on tasks with a single definite answer. The reader will build the full sample→extract→vote loop and weigh the accuracy gain against the extra token cost.

## Learning objectives
By the end of this notebook the reader can:
- Explain self-consistency and why majority voting over diverse chains beats one greedy chain.
- Sample multiple independent reasoning chains using `temperature` to induce diversity.
- Extract each chain's final answer and compute the majority vote (mode).
- Reason about the accuracy-vs-cost trade-off and choose `N` (number of samples) sensibly.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Self-Consistency` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the specific examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- Definition of **self-consistency**: sample `N` independent Chain-of-Thought chains, extract the final answer from each, return the most frequent answer (majority vote / mode). Add a glossary entry for `self-consistency`.
- Why it works: a correct answer can be reached by many reasoning paths, while mistakes are diverse and inconsistent, so the correct answer tends to win the vote.
- Role of **temperature**: use a higher value (e.g. 0.7–1.0) to make the chains *diverse*; at temperature 0 all chains would be (near) identical and voting adds nothing.
- The mechanism requires a **definite, extractable answer** (a number, a label, a short string). It does not apply to open-ended generation where there is no single right answer.
- Answer extraction: instruct each chain to end with a fixed delimiter (e.g. `Final answer:`) and parse it; normalise (strip whitespace/punctuation) before tallying.
- Voting: use `collections.Counter` / `most_common(1)` to pick the mode; show the full tally and handle ties explicitly.
- **Cost/latency trade-off**: cost scales roughly linearly with `N`; gains diminish after a point. Discuss picking `N` (e.g. 5) for the demo.
- Pitfalls: if the model is *systematically* biased toward a wrong answer, voting reinforces it; extraction bugs silently corrupt the tally.

## Worked examples to include
1. **Sample N chains.** Pick a problem with a definite numeric answer (e.g. a GSM8K-style word problem). Call `chat()` `N` times (e.g. `N=5`) with a CoT prompt and `temperature≈0.8`, each ending in `Final answer:`. Print each chain's final answer.
2. **Extract and vote.** Parse the final answer from each of the `N` responses, build a `Counter`, print the full tally, and print the majority-vote answer. Show the chosen answer is correct even if one or two chains were wrong.
3. **(Optional) N sweep.** Re-run with `N=1` vs `N=5` (or vary temperature) to illustrate how more samples / diversity stabilises the answer, and comment on the added cost.

## Architecture / workflow / diagram
Include a Markdown cell with an inline ASCII diagram:

```
                 ┌─ chain 1 ─▶ answer A ─┐
                 ├─ chain 2 ─▶ answer B ─┤
question ──(T>0)─┼─ chain 3 ─▶ answer A ─┼─▶ majority vote ─▶ final (A)
                 ├─ chain 4 ─▶ answer A ─┤
                 └─ chain 5 ─▶ answer C ─┘
```

Show N diverse chains collapsing to one voted answer.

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
- Wang et al., 2022 — "Self-Consistency Improves Chain of Thought Reasoning in Language Models" (https://arxiv.org/abs/2203.11171)
- Course glossary: `../docs/glossary.md#self-consistency`
