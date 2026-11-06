# Contributing to Prompt Engineering Patterns

Thank you for your interest in contributing. Contributions of all kinds are welcome — new notebooks, bug fixes, clearer explanations, better examples, or doc improvements.

---

## Table of Contents

- [Ways to Contribute](#ways-to-contribute)
- [Development Setup](#development-setup)
- [Project Structure](#project-structure)
- [Writing a Notebook](#writing-a-notebook)
- [Editing Shared Code](#editing-shared-code)
- [Running Tests](#running-tests)
- [Pull Request Process](#pull-request-process)
- [Branch Naming Convention](#branch-naming-convention)
- [Commit Style](#commit-style)
- [Code of Conduct](#code-of-conduct)

---

## Ways to Contribute

| Type | How |
|------|-----|
| New lesson | Write a notebook for an open issue or propose one |
| Bug or typo fix | Open a PR directly for small changes |
| Improve an example | Edit the relevant notebook cell(s) |
| Add shared utility | Add to `utils/` and cover it with tests in `tests/` |
| Improve docs | Edit `README.md`, `docs/glossary.md`, or this file |
| Report a problem | [Open an issue](https://github.com/UdaySharmaGitHub/prompt-engineering-patterns/issues/new?labels=bug) |
| Request a lesson | [Open a feature request](https://github.com/UdaySharmaGitHub/prompt-engineering-patterns/issues/new?labels=enhancement) |

Before starting a non-trivial piece of work, [check open issues](https://github.com/UdaySharmaGitHub/prompt-engineering-patterns/issues) or open one first to avoid duplicate effort.

---

## Development Setup

```bash
git clone https://github.com/UdaySharmaGitHub/prompt-engineering-patterns.git
cd prompt-engineering-patterns

python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

pip install -e ".[dev]"

cp .env.example .env               # add your API key inside .env
```

Requirements: Python ≥ 3.10.

---

## Project Structure

```text
00-fundamentals/ … 10-capstone/   # numbered lesson modules
utils/                             # shared helpers used by notebooks
tests/                             # unit tests for utils/
docs/                              # glossary and reference docs
diagrams/                          # diagrams referenced in notebooks
```

Notebooks are numbered within each module (`01_`, `02_`, …). Work through earlier modules before adding to a later one — each module builds on the previous.

---

## Writing a Notebook

### Naming

Use the existing convention: `NN_short_snake_case_name.ipynb` where `NN` is the next available two-digit number in that module's folder.

### Cell structure

Follow this order for every lesson notebook:

1. **Title cell** (Markdown) — `# Topic Name` + one sentence saying what the reader will learn.
2. **Concept explanation** (Markdown) — explain the idea in plain language. Keep it concise; link to `docs/glossary.md` for terms defined there.
3. **Setup cell** (Code) — imports and any client/model initialisation. Use helpers from `utils/` where they exist.
4. **Worked examples** (alternating Markdown + Code) — show the pattern with runnable code. Each example should be self-contained and produce visible output.
5. **Exercise cell** (Code) — a skeleton for the reader to complete, with a `# TODO` comment.
6. **Key takeaways** (Markdown) — bullet list of 3–5 points.

### Style rules

- Keep cells short and focused. One concept per code cell.
- Every code cell that calls an LLM must print its output so the notebook is readable without re-running.
- Use `print()` rather than relying on the final expression to display values — it works in CI too.
- Avoid hard-coded API keys. Load them from environment variables via `utils/` helpers or `os.getenv`.
- Do not commit cell outputs that contain sensitive data.

### Checking your notebook runs end-to-end

```bash
pytest --nbmake path/to/your_notebook.ipynb
```

---

## Editing Shared Code

Code in `utils/` is used across many notebooks. When editing it:

- Keep functions focused — one clear responsibility each.
- Add or update the corresponding test in `tests/` before opening a PR.
- Run `pytest` to confirm nothing is broken.

---

## Running Tests

```bash
# Unit tests for utils/
pytest

# Smoke-run a specific notebook
pytest --nbmake 00-fundamentals/01_how_llms_work.ipynb

# Smoke-run all notebooks in a module
pytest --nbmake 01-single-turn/
```

All tests must pass before a PR can be merged.

---

## Pull Request Process

1. Fork the repo and create a branch from `main`:
   ```bash
   git checkout -b feat/short-description
   ```
2. Make your changes.
3. Run `pytest` (and `pytest --nbmake` if you changed notebooks).
4. Open a PR against `main` with a clear title and description:
   - What you changed and why.
   - Which issue it closes (e.g. `Closes #42`).
5. Address any review feedback.

---

## Branch Naming Convention

Always branch from `main` using one of these prefixes:

| Prefix | Use for |
|--------|---------|
| `feat/` | Adding a new notebook or feature |
| `fix/` | Correcting a bug, broken cell, or wrong output |
| `update/` | Improving or expanding existing content |
| `docs/` | Changes to docs, glossary, README, or CONTRIBUTING |

Examples:
- `feat/add-tree-of-thoughts-notebook`
- `fix/cot-typo-in-04-01`
- `update/expand-rag-examples`
- `docs/expand-glossary`

---

## Commit Style

Use short, imperative subject lines (≤72 characters):

```
add 04_plan_and_solve notebook to reasoning module
fix typo in zero-shot explanation
add llm.py helper and unit tests
```

No need for conventional-commit prefixes unless you prefer them.

---

## Code of Conduct

Be respectful and constructive. We follow the [Contributor Covenant v2.1](https://www.contributor-covenant.org/version/2/1/code_of_conduct/).
