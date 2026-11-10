# [Notebook] 10-capstone/01 — Build and Evaluate an LLM App

<!-- issue-meta
title: "[Notebook] 10-capstone/01 — Build and Evaluate an LLM App"
labels:
  - "new notebook"
  - "module: capstone"
  - "help wanted"
-->


---

## Notebook to build
`10-capstone/01_build_and_evaluate_an_llm_app.ipynb`

## Summary
This is the culminating project of the course. The reader combines the patterns
learned across every module into one small, end-to-end application — a **grounded
Q&A assistant** that retrieves relevant context (RAG), answers through a system
prompt and prompt template, returns **structured output**, and is wrapped in
**guardrails** — and then **evaluates** it against a golden test set with both
automatic checks and a rubric, using the results to iterate. It matters because
building an LLM app and *measuring* whether it works are separate skills; this
notebook ties the whole course together and shows the build→measure→improve loop.

## Learning objectives
By the end of this notebook the reader can:
- Assemble a single end-to-end LLM app that demonstrates the course's core patterns: system prompt, prompt template, RAG retrieval, structured output, and guardrails.
- Build the app as one callable function with a clear input→output contract.
- Evaluate it against a **golden set** using automatic metrics (`exact_match`, `contains_all`) and an **LLM-/rubric-based** score (`score_rubric`).
- Read the eval results and make at least one concrete improvement, re-running the harness to show the change.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Build and Evaluate an LLM App` + one sentence on what the reader builds.
2. **Concept explanation** (Markdown) — the app architecture and the build→measure→improve loop; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the staged build and the evaluation below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to extend the app or the eval set.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- **The pattern checklist** the app must demonstrate, each called out explicitly in a cell:
  1. **System prompt** defining the assistant's role and answering rules (e.g. "answer only from the provided context; if the answer isn't there, say you don't know").
  2. **Prompt template** that slots the retrieved context and the user question into a consistent structure.
  3. **RAG retrieval** using `SimpleRetriever` over a small bundled knowledge base to fetch the top-k relevant passages.
  4. **Structured output** — the app returns JSON like `{"answer": ..., "sources": [...], "confidence": ...}` and the notebook parses it.
  5. **Guardrails** — an input check (reject empty / off-topic / unsafe questions) and an output check (if no relevant context was retrieved, refuse rather than hallucinate).
- **Assembling the app as a function:** `def answer(question: str) -> dict:` that runs guardrails → retrieve → fill template → call `chat()` → parse JSON → post-check, returning the structured result. Describe the input→output contract precisely.
- **Grounding & abstention:** the app must prefer "I don't know" over a guessed answer when retrieval misses, to avoid hallucination ([glossary: Hallucination](../docs/glossary.md#hallucination)).
- **Evaluation concepts:** a **golden set** of `(question, expected)` cases covering answerable, unanswerable, and out-of-scope inputs; **automatic metrics** (`exact_match` for crisp answers, `contains_all` for required keywords/sources); and a **rubric score** (`score_rubric` over criteria like "grounded in sources", "refused when it should", "valid JSON").
- **The iterate loop:** read per-case results and the aggregate score, identify a failure (e.g. a wrong refusal or a hallucinated source), make one concrete change (tweak the system prompt, raise k, tighten the guardrail), and re-run the harness to show the metric move. Mention this is how you avoid "vibes-based" prompt tuning.
- **Pitfalls:** tiny eval sets mislead; metrics must match the task (don't use `exact_match` on free-form answers); and the rubric/LLM-judge can itself be wrong, so keep rubric criteria concrete and binary.

## Worked examples to include
1. **Build the app (staged, then combined).** Show each piece — system prompt string, prompt template, `SimpleRetriever` loaded with the knowledge base, a JSON-returning `chat()` call, and the guardrail checks — then compose them into one `answer(question)` function. Run it on 2–3 sample queries (one answerable, one unanswerable, one off-topic) and print the structured result for each. Expected output: a grounded JSON answer, a graceful "I don't know", and a guardrail refusal.
2. **Evaluate against the golden set.** Define a golden set of ~5–8 cases, run `answer()` on each, and score with `exact_match` / `contains_all` for the factual cases and `score_rubric` for grounding/refusal/JSON-validity. Print a per-case table and an aggregate score. Expected output: a results table plus an overall pass rate / rubric fraction.
3. **Iterate.** Change one thing based on a failing case (e.g. strengthen the "only answer from context" instruction or increase retrieval `k`), re-run the harness, and print the before/after aggregate score. Expected output: two scores showing the effect of the change.

## Architecture / workflow / diagram
Include an inline ASCII (or Mermaid) diagram in a Markdown cell depicting the full
app architecture and the eval harness wrapping it:

```
                         ┌──────────────────────── answer(question) ────────────────────────┐
   user question ──▶  [ Guardrails ] ──▶ [ Retriever (RAG) ] ──▶ [ Prompt template + system ]
                         │ reject bad       top-k passages          fills {context},{question}
                         ▼                                                   │
                      refuse / "don't know"                                  ▼
                                                                          [  LLM  ]
                                                                             │
                                                                             ▼
                                                          [ Structured output {answer,sources} ]
                         └───────────────────────────────────────────────────┬───────────────┘
                                                                              ▼
                                           [ Eval harness: golden set → exact_match / contains_all / score_rubric ]
                                                                              ▼
                                                               aggregate score ──▶ iterate
```

Depict: input → guardrails → retriever → prompt template (+system) → LLM →
structured output, with the whole function feeding an eval harness that scores
against a golden set and loops back to iterate.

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
class SimpleRetriever:
    """Tiny token-overlap retriever — dependency-free, not production-grade."""

    def __init__(self):
        self._docs = []

    def add(self, docs):
        self._docs.extend(docs)

    def query(self, query, k=3):
        if not self._docs:
            return []
        q = set(query.lower().split())
        ranked = sorted(self._docs, key=lambda d: self._overlap(q, d), reverse=True)
        return ranked[:k]

    @staticmethod
    def _overlap(q, doc):
        toks = doc.lower().split()
        return sum(1 for t in toks if t in q) / len(toks) if toks else 0.0
```

```python
def exact_match(prediction, reference):
    return prediction.strip().lower() == reference.strip().lower()


def contains_all(prediction, keywords):
    pred = prediction.lower()
    return all(kw.lower() in pred for kw in keywords)


def score_rubric(rubric):
    """Fraction of rubric criteria that are True (0.0 for an empty rubric)."""
    return sum(rubric.values()) / len(rubric) if rubric else 0.0
```

Requires only `pip install openai python-dotenv` and a local `.env` with `API_KEY` and `API_BASE_URL`.

## Acceptance criteria
- [ ] Follows the 6-part cell structure
- [ ] Runs top-to-bottom via `pytest --nbmake 10-capstone/01_build_and_evaluate_an_llm_app.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Demonstrates all five patterns: system prompt, prompt template, RAG retrieval, structured output, guardrails
- [ ] Every LLM code cell prints its output
- [ ] Includes an eval step over a golden set using `exact_match` / `contains_all` / `score_rubric`, plus one iterate-and-rescore loop
- [ ] New terms linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the diagram / workflow described above
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- RAG (Lewis et al., 2020): https://arxiv.org/abs/2005.11401
- OpenAI evals / how to evaluate LLM apps: https://platform.openai.com/docs/guides/evals
- Course glossary: [RAG](../docs/glossary.md#rag-retrieval-augmented-generation), [Guardrails](../docs/glossary.md#guardrails), [LLM-as-judge](../docs/glossary.md#llm-as-judge)
