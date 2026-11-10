# [Notebook] 09-multimodal/02 — Audio and Video Prompting

<!-- issue-meta
title: "[Notebook] 09-multimodal/02 — Audio and Video Prompting"
labels:
  - "new notebook"
  - "module: multimodal"
  - "help wanted"
-->


---

## Notebook to build
`09-multimodal/02_audio_and_video_prompting.ipynb`

## Summary
This notebook teaches how to work with audio and video, which today's LLMs rarely
"watch" or "listen to" directly. The practical pattern is **two steps**: first
*extract* a text or image representation (transcribe audio to text, sample video
into a handful of frames), then *reason* over that representation with the LLM. The
reader learns why this decomposition is necessary, how to build each step, and what
the current limits are, so they can handle time-based media instead of only text and
still images.

## Learning objectives
By the end of this notebook the reader can:
- Explain why audio and video are usually handled with a two-step **extract → reason** pattern rather than fed to a text LLM directly.
- Transcribe or summarise a short audio clip (via a speech-to-text step) and then reason over the resulting transcript with the LLM.
- Sample a video into representative frames and ask a vision model questions about those frames.
- State the current limitations: duration/context limits, cost, temporal reasoning gaps, and transcription errors propagating into the answer.

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Audio and Video Prompting` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the extract→reason pattern and why it exists; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the examples below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- Why **not** one-shot: most text LLMs cannot consume raw audio waveforms or video streams; even multimodal models have strict duration/size limits. The reliable, portable approach is to convert media into text or images first.
- **Audio → text (transcription):** a speech-to-text step produces a transcript; the LLM then summarises, extracts action items, answers questions, or classifies sentiment over that transcript.
- **Video → frames:** sampling a small number of frames (e.g. one every N seconds, or keyframes) turns a clip into a short image sequence the vision path can handle. Explain the sampling trade-off: more frames = more detail but more tokens/cost and more context pressure.
- The **two-step pattern** generalises: `extract(media) -> representation`, then `reason(representation, question) -> answer`. Each step is independently testable and debuggable — a form of prompt chaining.
- **Ordering / timestamps:** when sending multiple frames or a transcript, include order or timestamps so the model can reason about sequence ("what happens after the second frame?").
- **Limits of current models (be concrete):** transcription errors cascade into wrong answers; sampled frames miss events between samples (poor fine-grained temporal reasoning); long media blows the context window; audio/video tokens are expensive; and support varies by provider, so the notebook must degrade gracefully.
- **Grounding:** instruct the model to answer only from the transcript/frames and to say when something is not present, to reduce hallucination ([glossary: Hallucination](../docs/glossary.md#hallucination)).

## Worked examples to include
1. **Transcribe then summarise (audio).** Take a short clip (bundled sample or fallback transcript), run the transcription helper to get text, then `chat([user("Summarise this transcript in 3 bullet points and list any action items:\n" + transcript)])`. Print both the transcript and the summary. Expected output: visible transcript text followed by a 3-bullet summary.
2. **Sample frames then ask (video).** Sample ~3 frames from a short clip (bundled sample or fallback pre-sampled images), build a multimodal message containing the frames in order plus the question "Describe what is happening across these frames and in what order." Print the model's answer. Expected output: a short narrative referencing the frame sequence.
3. *(Optional)* **Grounded Q&A over the transcript.** Ask a specific question whose answer is / isn't in the transcript and show the model answering from it, including replying "not mentioned" when the info is absent. Expected output: a correct grounded answer and a correct "not mentioned" for the absent case.

## Architecture / workflow / diagram
Include an inline ASCII (or Mermaid) diagram in a Markdown cell:

```
            EXTRACT                         REASON
  ┌───────────────┐   transcript   ┌──────────────┐   ┌──────────┐
  │  Audio clip   │ ─────────────▶ │              │   │          │
  └───────────────┘   (speech→text)│     LLM      │ ─▶│  Answer  │
  ┌───────────────┐   frames       │ (text/vision)│   │          │
  │  Video clip   │ ─────────────▶ │              │   └──────────┘
  └───────────────┘   (sample N)   └──────────────┘
```

Depict two media sources passing through an extract stage (transcription for audio,
frame-sampling for video) into the LLM reasoning stage, which emits the final answer.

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
- [ ] Runs top-to-bottom via `pytest --nbmake 09-multimodal/02_audio_and_video_prompting.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the diagram / workflow described above
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)
- [ ] Runs in CI without heavy media — bundles a tiny sample or falls back to a canned transcript / frames, documented in the notebook

## References
- OpenAI speech-to-text (transcription) guide: https://platform.openai.com/docs/guides/speech-to-text
- Gemini video understanding (frame sampling pattern): https://ai.google.dev/gemini-api/docs/vision
- Course glossary: [Prompt chaining](../docs/glossary.md#prompt-chaining), [Hallucination](../docs/glossary.md#hallucination)
