# Changelog

All notable changes to this project are documented here.

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Versions follow [Semantic Versioning](https://semver.org/).

---

## [Unreleased]

---

## [0.1.0] — 2026-11-06

### Added

- Full repository scaffold: 11 module folders with 51 empty notebooks ready for content
- `utils/` shared helper package
  - `llm.py` — OpenAI-compatible client wrapper (`make_client`, `chat`)
  - `utils.py` — `load_env`, `user`, `assistant` message helpers
  - `retriever.py` — dependency-free `SimpleRetriever` for RAG notebooks
  - `tools.py` — Anthropic tool definition builders (`tool`, `string_prop`, etc.)
  - `eval.py` — evaluation utilities (`exact_match`, `contains_all`, `score_rubric`)
- `tests/` unit test suite covering all `utils/` modules
- `00-fundamentals/01_how_llms_work.ipynb` — first complete reference notebook
- `docs/glossary.md` — 40-term A–Z reference linked from notebooks
- `CONTRIBUTING.md` — setup guide, notebook cell structure, branch naming, PR process
- `.github/ISSUE_TEMPLATE/` — bug report, feature request, and new notebook templates
- `.github/pull_request_template.md` — PR checklist
- `.github/workflows/ci.yml` — unit tests on Python 3.10–3.12; nbmake smoke-run on changed notebooks
- `.github/workflows/codeql.yml` — CodeQL security scanning
- `.github/labels.yml` — label definitions for type, effort, and module filtering
- `pyproject.toml` — project metadata, runtime deps (`openai`, `python-dotenv`), dev deps
- `requirements.txt` — pinned runtime dependencies
- `.env.example` — `API_KEY` and `API_BASE_URL` placeholders

[Unreleased]: https://github.com/UdaySharmaGitHub/prompt-engineering-patterns/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/UdaySharmaGitHub/prompt-engineering-patterns/releases/tag/v0.1.0
