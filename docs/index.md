# Prompt Engineering Patterns

A beginner-to-advanced prompt engineering course built as runnable Jupyter notebooks.

---

## What you will learn

| Module | Topics |
|--------|--------|
| [00 — Fundamentals](../00-fundamentals/) | How LLMs work, tokens, context windows, temperature, instruction hierarchy |
| [01 — Single-turn](../01-single-turn/) | Clear instructions, zero/one/few-shot, role prompting, negative prompting, delimiters |
| [02 — Output control](../02-output-control/) | Formatting, JSON mode, structured output schemas, prompt templates |
| [03 — Multi-turn](../03-multi-turn/) | System prompt design, interview prompting, conversation memory, prompt chaining |
| [04 — Reasoning](../04-reasoning/) | Chain-of-Thought, step-back, least-to-most, Plan-and-Solve, Self-Consistency, Tree of Thoughts, critic loops |
| [05 — External data](../05-external-data/) | RAG, HyDE, citations and grounding, GraphRAG |
| [06 — Agentic patterns](../06-agentic-patterns/) | Tool use, ReAct, reflection, agent memory, multi-agent, human-in-the-loop |
| [07 — Safety & alignment](../07-safety-and-alignment/) | Prompt injection, guardrails, constitutional AI, privacy |
| [08 — Evaluation](../08-evaluation/) | Golden sets, rubrics, LLM-as-judge, regression testing, prompt optimisation |
| [09 — Multimodal](../09-multimodal/) | Image, audio and video prompting, document understanding |
| [10 — Capstone](../10-capstone/) | Build and evaluate a complete LLM application |

---

## Getting started

```bash
git clone https://github.com/UdaySharmaGitHub/prompt-engineering-patterns.git
cd prompt-engineering-patterns

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[dev]"

cp .env.example .env             # add API_KEY and API_BASE_URL
```

Open `00-fundamentals/01_how_llms_work.ipynb` and run from the top.

---

## Reference

- [Glossary](glossary.md) — definitions for every term used in the course
- [CONTRIBUTING](../CONTRIBUTING.md) — how to add notebooks, fix bugs, or improve examples
- [Changelog](../CHANGELOG.md) — what has been added in each release
