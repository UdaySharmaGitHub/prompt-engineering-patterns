# [Notebook] 05-external-data/04 — GraphRAG

<!-- issue-meta
title: "[Notebook] 05-external-data/04 — GraphRAG"
labels:
  - "new notebook"
  - "module: external-data"
  - "help wanted"
-->


---

## Notebook to build
`05-external-data/04_graphrag.ipynb`

## Summary
This notebook teaches **GraphRAG**: instead of retrieving flat text chunks by similarity, you represent your knowledge as a graph of **entities** (nodes) connected by **relationships** (edges), and answer by *traversing* those relationships. This shines on **multi-hop** questions ("Who manages the person who wrote X?") where the answer requires chaining several facts that no single chunk contains. The reader builds a tiny in-memory graph with plain Python dicts and answers a multi-hop question by traversal plus an LLM.

## Learning objectives
By the end of this notebook the reader can:
- Explain how a knowledge graph (entities + relationships) differs from a flat chunk corpus.
- Build a small in-memory graph with nodes and edges using plain dicts.
- Traverse the graph to gather the facts needed for a multi-hop question.
- Explain when graph retrieval beats flat similarity retrieval (and when it does not).

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# GraphRAG` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- **Restate RAG** (1–2 sentences) so the notebook stands alone.
- **Knowledge graph**: data modelled as **entities** (nodes, e.g. people, projects) and **relationships** (edges with a label/type, e.g. `wrote`, `manages`, `located_in`).
- **Graph representation in Python**: a dict of nodes and a list/dict of edges as `(source, relation, target)` triples; show how to look up a node's neighbours.
- **Graph traversal retrieval**: start from the entity named in the query and follow edges to collect connected facts, rather than scoring text by word overlap.
- **Multi-hop questions**: questions whose answer requires chaining ≥2 relationships; a single flat chunk rarely contains the whole chain, so flat retrieval struggles while traversal naturally follows the path.
- **Assembling context for the LLM**: serialise the traversed path/sub-graph into readable text ("Alice wrote PaperX; PaperX is owned by TeamY; TeamY is managed by Bob") and pass it to `chat` to compose the final answer.
- **When GraphRAG helps vs. not**: helps for connected/multi-hop/relational queries; overkill for simple single-fact lookups where flat retrieval is simpler and cheaper; note the cost of building and maintaining the graph.

## Worked examples to include
1. **Build the graph** — Define a small graph (≈5–7 nodes, several labelled edges) as Python dicts, e.g. people → papers → teams → managers. `print` the nodes and edges so the structure is visible.
2. **Traverse for a multi-hop question** — Write a helper that, given a start entity, follows edges to collect the chain of facts needed (e.g. from an author to the manager of the author's paper's team). `print` the traversal path.
3. **Answer with the LLM** — Serialise the collected facts into a context string, build a prompt with the multi-hop question, call `chat`, and `print` the grounded answer. Expected output: the correct multi-hop answer, justified by the traversed facts.

## Architecture / workflow / diagram
Include a Markdown cell with an ASCII (or Mermaid) diagram of the entity graph with a multi-hop path highlighted. Example:

```
(Alice) --wrote--> (PaperX) --owned_by--> (TeamY) --managed_by--> (Bob)
   │                                                                 ▲
   └───────────────── multi-hop path for "Who manages Alice's paper's team?" ──┘
```

Or Mermaid:

```mermaid
graph LR
  Alice -- wrote --> PaperX
  PaperX -- owned_by --> TeamY
  TeamY -- managed_by --> Bob
```

Depict the entities as nodes, labelled relationships as edges, and highlight the traversal path that answers the multi-hop question.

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
- [ ] Runs top-to-bottom via `pytest --nbmake 05-external-data/04_graphrag.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms (knowledge graph, entity, relationship/edge, multi-hop, traversal) linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the entity-graph diagram with a highlighted multi-hop path
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- Microsoft Research, "GraphRAG: Unlocking LLM discovery on narrative private data": https://www.microsoft.com/en-us/research/blog/graphrag-unlocking-llm-discovery-on-narrative-private-data/
- Course glossary: `../docs/glossary.md`
