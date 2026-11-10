# [Notebook] 08-evaluation/03 — LLM-as-Judge

<!-- issue-meta
title: "[Notebook] 08-evaluation/03 — LLM-as-Judge"
labels:
  - "new notebook"
  - "module: evaluation"
  - "help wanted"
-->


---

## Notebook to build
`08-evaluation/03_llm_as_judge.ipynb`

## Summary
This notebook teaches **LLM-as-judge**: using one language model to score or rank the outputs of another against a rubric, so you can evaluate open-ended answers at scale without a human grading every one. The reader will write a judge prompt that reads two candidate answers and a rubric, scores them, and picks a winner, and will learn the two main modes — **pointwise** (score each answer on its own) and **pairwise** (compare A vs B) — plus the real caveats: position bias, verbosity bias, and self-preference. It matters because judges unlock automated evaluation of subjective quality, but only if you design them to be reliable and stay skeptical of their output.

## Learning objectives
By the end of this notebook the reader can:
- Explain what an LLM judge is and when to use it instead of rule-based grading.
- Distinguish pointwise from pairwise judging and choose appropriately.
- Write a judge prompt that returns a structured, parseable verdict against explicit criteria.
- Name and mitigate common judge biases (position, verbosity, self-preference).

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# LLM-as-Judge` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the examples below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- Definition of **LLM-as-judge**: prompting a model to evaluate text (score or rank) against stated criteria, standing in for a human grader.
- **Pointwise** judging: give the judge one answer + rubric, get an absolute score (e.g. 1–5) with a justification.
- **Pairwise** judging: give the judge two answers (A and B) + rubric, get a preference ("A", "B", or "tie"); often more reliable than absolute scores because relative comparison is easier.
- **Judge prompt design for reliability**: state the exact criteria; require a short justification *before* the verdict (reasoning helps); demand a strict output format (e.g. a final line `VERDICT: A`) that you parse deterministically; keep temperature low.
- **Position bias**: judges tend to favor the first (or last) option — mitigate by running both orders (A,B) and (B,A) and only trusting a consistent winner.
- **Verbosity bias**: judges often prefer longer answers — instruct the judge to ignore length and reward correctness/conciseness.
- **Self-preference / self-enhancement bias**: a model may favor outputs from its own family — mitigate by using a different/stronger model as judge when possible, and by validating judge agreement against a few human labels.
- **Variance**: judge verdicts can vary run to run; mention averaging multiple runs or requiring consistency.
- Pitfall: never let the candidate answers contain instructions the judge might follow (injection) — treat them as data.

## Worked examples to include
1. **Pointwise judge** — generate (or hard-code) one answer to a question, then a judge `chat` call that scores it 1–5 against a 2–3 item rubric and must end with `SCORE: <n>`. Parse and print the justification and the numeric score.
2. **Pairwise judge picks a winner** — produce two candidate answers (A clearly better, B weaker) to the same prompt; a judge call that reads both + rubric and ends with `VERDICT: A|B|tie`. Print the justification and verdict.
3. **Position-bias check** — run the pairwise judge twice with the order swapped (A,B then B,A); print both verdicts and whether they agree, and explain that a flipped verdict signals position bias / a genuine tie.

## Architecture / workflow / diagram
Include an inline ASCII/Mermaid diagram in a Markdown cell for candidate answers → judge prompt → score/verdict:

```
  question ──▶ model(s) ──▶ candidate A
                       └──▶ candidate B
                               │
           rubric ──▶ [ JUDGE PROMPT: compare A vs B on criteria ]
                               │  "reason... then VERDICT: A"
                               ▼
                        parse → verdict / score
                               │
             (swap order A↔B, re-judge → check consistency)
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
- [ ] Runs top-to-bottom via `pytest --nbmake 08-evaluation/03_llm_as_judge.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms (LLM-as-judge, pointwise, pairwise, position/verbosity/self-preference bias) linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the candidates → judge → verdict diagram
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena" (https://arxiv.org/abs/2306.05685)
- Anthropic, "Create strong empirical evaluations" (https://docs.anthropic.com/en/docs/test-and-evaluate/develop-tests)
- Course glossary: `../docs/glossary.md#system-prompt`
