# [Notebook] 04-reasoning/06 — Tree of Thoughts (ToT)

<!-- issue-meta
title: "[Notebook] 04-reasoning/06 — Tree of Thoughts (ToT)"
labels:
  - "new notebook"
  - "module: reasoning"
  - "help wanted"
-->


---

## Notebook to build
`04-reasoning/06_tree_of_thoughts.ipynb`

## Summary
This notebook teaches **Tree of Thoughts (ToT)**: rather than committing to one linear chain, the model generates several candidate "thoughts" (partial steps) at each stage, scores/evaluates them, expands the most promising branches, and backtracks from dead ends — turning reasoning into a deliberate *search* over a tree. The reader will build a small, shallow tree over a simple puzzle, score nodes, and follow the chosen path. This is the most involved reasoning pattern in the module.

## Learning objectives
By the end of this notebook the reader can:
- Explain Tree of Thoughts and how framing reasoning as search differs from a single linear chain.
- Generate multiple candidate thoughts per step and evaluate/score each.
- Expand the best branches and backtrack from low-scoring ones (breadth-limited search).
- Identify problems where exploration and backtracking pay off versus where a single chain suffices.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Tree of Thoughts (ToT)` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the specific examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- Definition of **Tree of Thoughts**: maintain a tree where each node is a partial solution ("thought"); at each step *generate* multiple candidate next thoughts, *evaluate* them, keep the best (beam/breadth limit `b`), and *search* (BFS/DFS) toward a solution, backtracking when a branch looks unpromising. Add a glossary entry for `tree of thoughts`.
- The four ingredients: (1) **thought decomposition** (what counts as one step), (2) a **thought generator** (LLM proposes `k` candidates), (3) a **state evaluator** (LLM scores each thought — e.g. "sure / maybe / impossible" or a 1–10 score), (4) a **search algorithm** (breadth- or depth-first with pruning).
- Why it helps: lets the model explore alternatives and recover from a wrong early step instead of being locked into one chain; strong on puzzles/planning with lookahead.
- Backtracking: abandoning a low-scoring branch and expanding a sibling/parent instead.
- Contrast with self-consistency (one sentence): self-consistency votes over *independent complete* chains; ToT actively *searches and prunes* partial chains. Standalone — keep it brief.
- Pitfalls/cost: many LLM calls per node (generation + evaluation) make ToT expensive; keep the demo shallow (depth 2–3, branching 2–3); evaluator quality bounds overall quality.

## Worked examples to include
1. **Generate candidate thoughts.** For a simple puzzle (e.g. a tiny "reach target 24 from the numbers [4, 9, 10, 13]"-style arithmetic game, or a short word/logic puzzle), prompt the model to propose `k=3` distinct next-step thoughts from the current state. Print the candidates.
2. **Score and expand.** Prompt the model (state evaluator) to score each candidate (e.g. 1–10 or sure/maybe/impossible). Keep the top `b` candidates, expand one more level, and print the scored tree so the pruning is visible.
3. **(Optional) Follow the chosen path and backtrack.** Walk the best-scoring branch to a solution; demonstrate backtracking by showing a branch scored "impossible" being dropped in favour of a sibling. Print the final chosen path.

## Architecture / workflow / diagram
Include a Markdown cell with an inline ASCII diagram of a shallow scored tree:

```
                 root (problem)
            ┌────────┼────────┐
          t1(8)    t2(3)    t3(9)★        ← generate k, score each
          /  \               /  \
     t1a(4) t1b(2)      t3a(9)★ t3b(5)    ← expand best, prune low
                             │
                         solution         ← ★ = chosen path; t2 pruned/backtracked
```

Depict branches, per-node scores, pruned branches, and the chosen path.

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
- Yao et al., 2023 — "Tree of Thoughts: Deliberate Problem Solving with Large Language Models" (https://arxiv.org/abs/2305.10601)
- Course glossary: `../docs/glossary.md#tree-of-thoughts`
