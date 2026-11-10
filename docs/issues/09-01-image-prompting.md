# [Notebook] 09-multimodal/01 — Image Prompting

<!-- issue-meta
title: "[Notebook] 09-multimodal/01 — Image Prompting"
labels:
  - "new notebook"
  - "module: multimodal"
  - "help wanted"
-->


---

## Notebook to build
`09-multimodal/01_image_prompting.ipynb`

## Summary
This notebook teaches how to prompt a **vision-capable** model: sending an image
alongside text so the model can describe, classify, read, or answer questions about
what it sees. It matters because many real tasks (reading a screenshot, pulling
numbers off a chart, triaging a photo) are multimodal, and the message format for
images is different from the plain-text `messages` list used everywhere else in the
course. The reader finishes able to build an image+text request and parse a
structured answer back out.

## Learning objectives
By the end of this notebook the reader can:
- Explain what a vision-capable (multimodal) model is and why a text-only model cannot answer questions about an image.
- Build a multimodal message where `content` is a **list of parts** — a text part plus one or more image parts (base64 data URL or remote URL).
- Run the three core vision tasks: describe an image, classify it, and extract text / chart data from it (OCR-style and visual Q&A).
- Ask for the answer as structured JSON and parse it, so the vision output is usable downstream.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Image Prompting` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — what a vision model is and how the multimodal `content` list is shaped; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the examples below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- A **vision-capable model** accepts images as input; a text-only model cannot and will error or ignore the image. State that `DEFAULT_MODEL` must be a vision model, and show how the reader swaps in one via the `model=` argument.
- The multimodal **message content format**: `content` becomes a list like
  `[{"type": "text", "text": "..."}, {"type": "image_url", "image_url": {"url": "<data-or-http-url>"}}]`.
- Two ways to pass an image: a **base64 data URL** (`data:image/png;base64,<...>` — good for local files, no public hosting needed) vs a **remote HTTP(S) URL** (model fetches it). Note the trade-offs: base64 inflates the request size / token count; URLs require the image to be publicly reachable.
- Encoding a local file: read bytes, `base64.b64encode`, prefix with the correct MIME type (`image/png`, `image/jpeg`).
- The task types: **describe** (open-ended caption), **classify** (choose from a fixed label set), **extract text / chart data** (OCR-style reading, reading values off a plot or table), and **visual Q&A** (answer a specific question about the image).
- Prompting tips specific to vision: be explicit about the output you want ("list every axis label", "return the total as a number"), constrain the label set for classification, and ask for JSON when you need machine-readable fields.
- Pitfalls: images consume tokens and count toward the context window; models can **hallucinate** details not present in the image ([glossary: Hallucination](../docs/glossary.md#hallucination)) — mitigate by asking it to say "not visible" when unsure; very small or low-resolution images give poor OCR; multiple images in one message are ordered and the prompt should refer to them by position.
- Note that the model must support vision; if not available, the reader can point `API_BASE_URL`/`model` at one that does.

## Worked examples to include
1. **Describe an image.** Encode a small local sample image (ship a tiny asset under `diagrams/` or generate one inline with e.g. a solid-color PNG) to a base64 data URL, send `[text: "Describe this image in two sentences.", image]`, print the model's caption. Expected visible output: a short natural-language description.
2. **Classify an image.** Send the same (or a second) image with a constrained prompt: "Classify this image as one of: chart, screenshot, photo, diagram. Reply with only the label." Print the single-word label. Expected output: one of the allowed labels.
3. **Extract chart / screenshot data as JSON.** Send an image of a simple bar chart or a screenshot containing text, prompt: "Read this chart and return JSON with keys `title`, `x_axis`, `y_axis`, and `values` (a list of {label, value}). If a field is not visible, use null." Parse with `json.loads` and print the parsed dict. Expected output: a Python dict printed, showing extracted fields — demonstrates visual Q&A + structured output together.

## Architecture / workflow / diagram
Include an inline ASCII (or Mermaid) diagram in a Markdown cell showing the flow:

```
  ┌────────────┐     ┌──────────────────────────────┐     ┌──────────────┐     ┌────────────────┐
  │   Image    │     │  content = [                  │     │   Vision     │     │   Structured   │
  │ (file/URL) │ ──▶ │    {type:"text",  text:...},  │ ──▶ │  LLM         │ ──▶ │   answer       │
  └────────────┘     │    {type:"image_url", url:..} │     │ (multimodal) │     │ (text / JSON)  │
  ┌────────────┐     │  ]                            │     └──────────────┘     └────────────────┘
  │ Text prompt│ ──▶ └──────────────────────────────┘
  └────────────┘
```

Depict: an image source and a text prompt combining into a single multimodal
`content` list, flowing into the vision model, producing a structured answer.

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
- [ ] Runs top-to-bottom via `pytest --nbmake 09-multimodal/01_image_prompting.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the diagram / workflow described above
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)
- [ ] Explicitly documents that the image payload is built against `make_client()` because `chat()` is text-only

## References
- OpenAI vision / image inputs guide: https://platform.openai.com/docs/guides/vision
- Anthropic vision docs: https://docs.anthropic.com/en/docs/build-with-claude/vision
- Course glossary: [Structured output](../docs/glossary.md#structured-output), [Hallucination](../docs/glossary.md#hallucination)
