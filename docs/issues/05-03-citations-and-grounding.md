# [Notebook] 05-external-data/03 — Citations and Grounding

<!-- issue-meta
title: "[Notebook] 05-external-data/03 — Citations and Grounding"
labels:
  - "new notebook"
  - "module: external-data"
  - "help wanted"
-->


---

## Notebook to build
`05-external-data/03_citations_and_grounding.ipynb`

## Summary
This notebook teaches how to make a retrieval-augmented answer **cite its sources** and stay **grounded**: each source chunk gets a numbered id, the model is instructed to attach inline `[1][2]` citations to every claim, and — critically — to **refuse to answer** when the provided sources do not support the question. The reader also writes a small verification step that checks every cited id actually exists. This is what turns a plausible-sounding answer into a *trustworthy, auditable* one.

## Learning objectives
By the end of this notebook the reader can:
- Assign numbered ids to retrieved sources and format them for the prompt.
- Prompt the model to produce inline `[n]` citations tied to specific claims.
- Make the model refuse ("not found in the provided sources") instead of hallucinating when evidence is missing.
- Verify an answer's citations programmatically (every `[n]` maps to a real source).

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Citations and Grounding` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- **Why citations matter**: they make answers auditable, let users verify claims, and expose hallucinations; an uncited fact is unverifiable.
- **Numbered source ids**: present sources as an enumerated list (`[1] ...`, `[2] ...`) in the prompt so the model has stable handles to reference.
- **Inline citation format**: instruct the model to append `[n]` (or `[n][m]`) immediately after each claim, citing the source(s) that support it.
- **Refusal / abstention**: tell the model to answer *only* from the sources and to reply with a fixed phrase (e.g. "I cannot answer from the provided sources.") when nothing supports the question — this prevents confident fabrication.
- **Verification**: after generation, extract the `[n]` ids (e.g. with a regex) and confirm each one is within range of the source list; flag any citation that points to a non-existent source.
- **Pitfalls**: models may cite the wrong source, over-cite, or cite plausibly but inaccurately; citation presence ≠ citation correctness, which is why verification matters; a model told to refuse may still try to answer unless the instruction is firm.

## Worked examples to include
1. **Cited answer** — Provide 3–4 numbered source chunks and a question they *do* answer. Prompt: list the sources, then "Answer using only these sources and cite them inline as [n] after each claim." Print the answer; expected output contains inline `[1]`, `[2]`, etc.
2. **Refusal on unsupported question** — Keep the same sources but ask something they do **not** cover. Expected output: the fixed refusal phrase rather than a made-up answer.
3. **Citation verification** — Parse the `[n]` ids out of the answer from example 1 with a regex, check each id is `1..len(sources)`, and `print` a pass/fail report (e.g. "All 3 citations valid" or "Citation [5] out of range").

## Architecture / workflow / diagram
Include a Markdown cell with an ASCII (or Mermaid) diagram:

```
sources: [1] ... [2] ... [3] ...
        │
        ▼
[ LLM: answer using only sources, cite inline [n] ] ──> answer with [1][2] ──> [ verify: each [n] exists? ] ──> report
                                                   └─ (no support) ──> "cannot answer from sources"
```

Depict: numbered sources feeding the LLM, the answer carrying inline citations, a branch to a refusal when unsupported, and a final verification step that checks the citations.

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

Requires only `pip install openai python-dotenv` and a local `.env` with `API_KEY` and `API_BASE_URL`.

## Acceptance criteria
- [ ] Follows the 6-part cell structure
- [ ] Runs top-to-bottom via `pytest --nbmake 05-external-data/03_citations_and_grounding.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms (citation, grounding, abstention/refusal) linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the sources→cited answer→verification diagram described above
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- Anthropic docs — reducing hallucinations / grounding answers in provided context: https://docs.anthropic.com/en/docs/build-with-claude/reduce-hallucinations
- Course glossary: `../docs/glossary.md`
