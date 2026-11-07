# [Notebook] 01-single-turn/04 — Few-Shot Prompting

<!-- issue-meta
title: "[Notebook] 01-single-turn/04 — Few-Shot Prompting"
labels:
  - "new notebook"
  - "module: single-turn"
  - "good first issue"
-->


---

## Notebook to build
`01-single-turn/04_few_shot.ipynb`

## Summary
This notebook covers **few-shot prompting**: giving the model several input–output examples so it learns the pattern from demonstrations. Readers see how multiple examples teach nuanced behaviour that instructions alone cannot, and learn the practical levers that make few-shot work — example selection, ordering/recency effects, and label balance. It is the capstone of the single-turn example-based techniques (zero → one → few).

## Learning objectives
By the end of this notebook the reader can:
- Define few-shot prompting and explain how examples drive pattern learning
- Build a few-shot prompt with 3–4 balanced examples for classification or extraction
- Explain example selection, ordering/recency effects, and label balance
- Diagnose when adding or reordering examples changes the output

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Few-Shot Prompting` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the specific examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- **Definition**: few-shot = two or more input→output examples in the prompt. Link: [few-shot prompting](../docs/glossary.md#few-shot-prompting).
- **Pattern learning**: the model infers the mapping (format, label scheme, style) from the demonstrations rather than a description.
- **Example selection**: examples should be representative, cover the variety the real inputs will show, and be unambiguously labeled.
- **Ordering and recency effects**: models can be biased toward patterns in the most recent examples; order matters, especially for borderline cases.
- **Label balance**: if all examples share one label the model may over-predict it; balance classes so the prompt isn't skewed.
- **Number of examples**: more examples help up to a point, then cost tokens with diminishing returns; 3–5 is a common sweet spot.
- **Consistent formatting**: every example must use the exact same delimiters/structure so the pattern is unambiguous.
- Pitfall: a single mislabeled example can poison the whole pattern; verify your demonstrations.

## Worked examples to include
1. **Few-shot sentiment classification** — provide 4 labeled examples with balanced positive/negative labels and a consistent `Text: ... → Sentiment: ...` format, then a new unlabeled text; print the predicted label and note it matches the format.
2. **Label-balance / ordering experiment** — run the same new input twice: once with examples ordered positive-heavy and once balanced (or reordered); print both predictions to show ordering/balance can move a borderline case.
3. *(Optional)* **Few-shot extraction** — 3 examples mapping a sentence to a small JSON object (e.g. `{"product": ..., "issue": ...}`), then a new sentence; print the extracted object.

## Architecture / workflow / diagram
Text workflow only. Steps to show in a Markdown cell:
1. Assemble N balanced, consistently-formatted examples.
2. Append the new input in the same format.
3. `chat()` → prediction following the learned pattern.
4. Vary selection/order/balance and observe the effect on borderline inputs.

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
- [ ] Runs top-to-bottom via `pytest --nbmake 01-single-turn/04_few_shot.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the diagram / workflow described above
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- Brown et al., *Language Models are Few-Shot Learners* — https://arxiv.org/abs/2005.14165
- Zhao et al., *Calibrate Before Use* (order/recency bias in few-shot) — https://arxiv.org/abs/2102.09690
- Course glossary: [Few-shot prompting](../docs/glossary.md#few-shot-prompting)
