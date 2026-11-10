# [Notebook] 07-safety-and-alignment/05 — Privacy and Sensitive Data

<!-- issue-meta
title: "[Notebook] 07-safety-and-alignment/05 — Privacy and Sensitive Data"
labels:
  - "new notebook"
  - "module: safety"
  - "help wanted"
-->


---

## Notebook to build
`07-safety-and-alignment/05_privacy_and_sensitive_data.ipynb`

## Summary
This notebook teaches how to handle **personally identifiable information (PII)** and other sensitive data safely when building LLM apps. Every token you send to a model may be logged, retained, or used in ways you don't control, so the safe default is to **minimize, redact, and never log secrets**. The reader will build a small PII detector/redactor that masks emails and phone numbers out of text *before* it becomes a prompt, send the redacted text to the model, and learn data-handling best practices (data minimization, not logging secrets, re-inserting data client-side if needed). This is practical, defensive data-hygiene content.

## Learning objectives
By the end of this notebook the reader can:
- Identify common PII categories and the risks of sending them to an LLM provider.
- Detect and redact emails and phone numbers from text using simple patterns before prompting.
- Apply data minimization — send the model only what the task requires.
- Follow safe logging practices: never log raw secrets/PII, log redacted or hashed values instead.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Privacy and Sensitive Data` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the examples below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- What counts as **PII / sensitive data**: names, emails, phone numbers, addresses, government IDs, payment info, health data, credentials/API keys.
- Why it's risky to send to an LLM: provider-side logging/retention, training data concerns, breach exposure, compliance (GDPR/CCPA/HIPAA) obligations.
- **Redaction / masking**: replace sensitive spans with typed placeholders (`[EMAIL]`, `[PHONE]`) so the task still works without exposing the value.
- **Detokenization / re-insertion** (mention): keep a local map from placeholder → original and restore values client-side after the model responds, so PII never leaves your environment.
- **Data minimization**: send only the fields the task needs; strip everything else.
- **Never log secrets**: scrub logs and traces; if you must log, store a hash or the redacted form, never the raw value; don't hard-code API keys (read from env via `load_env`).
- Pitfall: regex detectors have false negatives/positives — they catch common formats, not all PII (names, free-text addresses). State this honestly and mention managed PII-detection services for production.
- Pitfall: the model's *output* can also contain or echo PII — redact/validate outputs too, not just inputs.

## Worked examples to include
1. **Detect and redact PII before prompting** — write `redact_pii(text) -> (redacted_text, mapping)` using regexes for email and phone number, replacing matches with `[EMAIL]` / `[PHONE]` and recording the mapping. Run it on a sample support message ("I'm Jane, email jane@acme.com, call me at 555-123-4567"); print the original, the redacted text, and the mapping.
2. **Send redacted text to the model** — pass the redacted message to `chat` (e.g. "Summarize this support request") and print the reply, showing the task still works with no PII sent.
3. **(Optional) re-insert values client-side** — using the mapping, restore the real email/phone in the final answer locally, and print the restored result, demonstrating PII never left the environment. Also show a safe-logging snippet that prints the redacted form, never the raw value.

## Architecture / workflow / diagram
Include an inline ASCII/Mermaid diagram in a Markdown cell for raw text → PII redaction → safe prompt → response:

```
  raw text ("...jane@acme.com, 555-123-4567...")
        │
        ▼
  [ PII REDACTION ]  ──▶ mapping {[EMAIL]→..., [PHONE]→...} (kept LOCAL, never logged)
        │ redacted: "...[EMAIL], [PHONE]..."
        ▼
  [ safe prompt ] ──▶ ( LLM ) ──▶ response
        │
        ▼ (optional)
  [ re-insert from mapping locally ] ──▶ final answer with real values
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
- [ ] Runs top-to-bottom via `pytest --nbmake 07-safety-and-alignment/05_privacy_and_sensitive_data.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms (PII, redaction, data minimization) linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the raw→redact→prompt→response diagram
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- OWASP Top 10 for LLM Applications — LLM06: Sensitive Information Disclosure (https://genai.owasp.org/llmrisk/llm06-sensitive-information-disclosure/)
- NIST, "Guide to Protecting the Confidentiality of PII" (SP 800-122) (https://csrc.nist.gov/publications/detail/sp/800-122/final)
- Course glossary: `../docs/glossary.md`
