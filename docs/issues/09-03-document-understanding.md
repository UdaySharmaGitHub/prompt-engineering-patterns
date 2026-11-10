# [Notebook] 09-multimodal/03 — Document Understanding

<!-- issue-meta
title: "[Notebook] 09-multimodal/03 — Document Understanding"
labels:
  - "new notebook"
  - "module: multimodal"
  - "help wanted"
-->


---

## Notebook to build
`09-multimodal/03_document_understanding.ipynb`

## Summary
This notebook teaches how to turn documents — PDFs, scans, invoices, forms — into
structured, trustworthy data with an LLM. The reader learns to decide between using
a document's **native text layer** and running **OCR** on a scan, to process a
document **page by page** so it fits the context window, to extract fields and tables
into JSON, and to **validate** that the extracted values are actually grounded in the
document. It matters because document extraction is one of the most common real-world
LLM applications and the one where silent hallucination is most costly.

## Learning objectives
By the end of this notebook the reader can:
- Distinguish **native text** PDFs from **scanned/image** documents and choose OCR vs direct text extraction accordingly.
- Chunk a multi-page document **page by page** and extract per page so large documents stay within the context window.
- Prompt the model to extract named fields and simple tables into a **JSON schema** with explicit `null` for missing values.
- **Validate / ground** the output: check required fields are present, types are right, and extracted strings actually appear in the source — flagging anything the model may have invented.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Document Understanding` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — native text vs OCR, page chunking, extract-then-validate; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the examples below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- **Document types:** native-text PDFs (text is embedded and can be read directly, cheaply, losslessly) vs scanned/photographed documents (pixels only — need **OCR** or a vision model to recover text). Explain how to tell them apart in practice (can you select/copy text?).
- **OCR vs native text trade-offs:** native text is exact and cheap; OCR introduces character errors and loses some layout, so downstream prompts should tolerate noise and the output should be validated harder.
- **Page-by-page chunking:** long documents exceed the context window, so process one page (or a small group of pages) per LLM call and merge the results; include the page number in each call so extracted fields can be traced to a page.
- **Field extraction into a schema:** define the target JSON shape up front (e.g. `invoice_number`, `date`, `vendor`, `total`, `line_items: [{description, qty, unit_price, amount}]`), instruct the model to fill it and use `null` for anything not found rather than guessing.
- **Table extraction:** reading a line-item table into a list of objects; note alignment/column pitfalls and that OCR tables are especially error-prone.
- **Grounding & validation:** after extraction, programmatically verify — required keys present, numeric fields parse as numbers, dates parse, and literal values (e.g. the invoice number) actually occur in the source text; surface a list of warnings for anything unverifiable. This is the key defence against hallucinated fields.
- **Pitfalls:** hallucinated totals or dates, mixing values across pages, number/locale formatting (`1,000.00` vs `1.000,00`), and multi-column layouts confusing reading order.

## Worked examples to include
1. **Extract key fields from an invoice-like document into JSON (native text).** Using the bundled sample invoice text, prompt the model with the target schema and `null`-for-missing rule, call `chat(...)`, `json.loads` the reply, and print the parsed dict. Expected output: a JSON object with `invoice_number`, `date`, `vendor`, `total`, and `line_items` filled from the text.
2. **Validate / ground the extraction.** Write a small validator that checks required keys exist, `total` and `unit_price` parse as floats, `date` parses, and that `invoice_number` and `vendor` strings appear in the source text; print a PASS/FAIL report with a list of any warnings. Expected output: a readable validation report (ideally all-pass for the clean sample, with one intentionally missing field shown as a warning).
3. *(Optional)* **Page-by-page extraction + merge.** Feed a two-page sample, extract per page with the page number included, then merge into one record; print the merged result. Expected output: a combined record showing fields sourced from both pages.

## Architecture / workflow / diagram
Include an inline ASCII (or Mermaid) diagram in a Markdown cell:

```
  ┌────────────┐   ┌───────────────────┐   ┌──────────────────┐   ┌─────────────────┐
  │  Document  │ ─▶│  Page extraction  │ ─▶│  LLM → structured │ ─▶│   Validation    │
  │ (PDF/scan) │   │  native text /OCR │   │  fields (JSON)    │   │  (ground/check) │
  └────────────┘   │  page-by-page     │   └──────────────────┘   └─────────────────┘
                   └───────────────────┘                                  │
                                                              PASS ◀───────┴──────▶ WARN/FAIL
```

Depict: document → page extraction (branching native-text vs OCR, processed per
page) → LLM produces structured fields → validation step that grounds each field and
emits pass/warn/fail.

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
- [ ] Runs top-to-bottom via `pytest --nbmake 09-multimodal/03_document_understanding.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the diagram / workflow described above
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)
- [ ] Extraction output is validated/grounded against the source, not trusted blindly

## References
- OpenAI structured outputs guide: https://platform.openai.com/docs/guides/structured-outputs
- Anthropic PDF / document support: https://docs.anthropic.com/en/docs/build-with-claude/pdf-support
- Course glossary: [Structured output](../docs/glossary.md#structured-output), [Grounding](../docs/glossary.md#grounding)
