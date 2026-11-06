# [Notebook] 00-fundamentals/03 — Temperature and Sampling

<!-- issue-meta
title: "[Notebook] 00-fundamentals/03 — Temperature and Sampling"
labels:
  - "new notebook"
  - "module: fundamentals"
  - "good first issue"
-->


---

## Notebook to build
`00-fundamentals/03_temperature_and_sampling.ipynb`

## Summary
This notebook explains how an LLM actually picks each token from the probability distribution it produces, and how the sampling parameters — temperature, top-p, and top-k — let you dial behaviour between deterministic and creative. Readers run the same prompt at different settings to see determinism and diversity for themselves, then learn a practical rule for when to use low settings (facts, code, extraction) versus high settings (brainstorming, creative writing). It turns sampling from a mysterious knob into a tool with predictable effects.

## Learning objectives
By the end of this notebook the reader can:
- Explain that the model emits a probability distribution over next tokens and that sampling chooses from it
- Describe the difference between greedy decoding and sampling
- Predict the effect of temperature, top-p, and top-k on output determinism and diversity
- Choose sensible sampling settings for facts/code versus brainstorming

## Standalone scope
This notebook is **fully self-contained** — a learner or developer can read it top to bottom and understand the complete topic in one sitting. It depends on **no other notebook** and on **no shared `utils/` code**; every helper it needs is defined in its own setup cell (see below).
It assumes only:
- Python ≥ 3.10
- `pip install openai python-dotenv`
- a local `.env` with `API_KEY` and `API_BASE_URL`

## Required cell structure
Follow the course's standard 6-part structure (see `CONTRIBUTING.md`):
1. **Title cell** (Markdown) — `# Temperature and Sampling` + one sentence on what the reader learns.
2. **Concept explanation** (Markdown) — the idea in plain language; link terms to `../docs/glossary.md`.
3. **Setup cell** (Code) — imports, load `.env`, and define the inline client + helper functions from the **Setup cell** section below. Do not import from `utils/`.
4. **Worked examples** (alternating Markdown + Code) — the specific examples listed below; each self-contained and prints visible output.
5. **Exercise cell** (Code) — a `# TODO` skeleton for the reader to complete.
6. **Key takeaways** (Markdown) — 3–5 bullets.

## Concepts to cover (every point)
- **Probability distribution over next tokens**: at each step the model assigns a probability to every possible next token; sampling is how one is chosen.
- **Greedy decoding**: always take the highest-probability token — repeatable but can be dull or repetitive.
- **Sampling**: draw from the distribution so lower-probability tokens can occasionally be chosen, adding variety. Link: [sampling](../docs/glossary.md#sampling).
- **Temperature**: scales the distribution before sampling. `0` ≈ greedy/deterministic; higher (→1 and beyond) flattens the distribution so unlikely tokens become more probable. Link: [temperature](../docs/glossary.md#temperature).
- **Top-p (nucleus sampling)**: restrict sampling to the smallest set of tokens whose cumulative probability ≥ p (e.g. 0.9); cuts the long tail.
- **Top-k**: restrict sampling to the k most probable tokens. (Note: not all OpenAI-compatible endpoints accept `top_k`; pass it via `extra_body` if needed and say so.)
- **Determinism vs diversity**: low temperature / low top-p → consistent, focused output; high → varied, exploratory output.
- **When to use low**: factual Q&A, code generation, data extraction, classification — you want the single best answer.
- **When to use high**: brainstorming, naming, story/ad copy — you want many different candidates.
- Pitfall: even at temperature 0, output is not guaranteed bit-for-bit identical across model versions or providers; it is only *more* reproducible.

## Worked examples to include
1. **Determinism at temperature 0 vs diversity at temperature 1** — call `chat()` on `Write a one-line tagline for a coffee shop.` three times at `temperature=0` (print all three — expect near-identical) and three times at `temperature=1` (print all three — expect varied). Make the contrast visible in the printed output.
2. **Top-p effect** — same creative prompt at `top_p=0.1` vs `top_p=1.0` (temperature fixed), run a few times, print results to show the narrow nucleus producing safer, more repetitive text.
3. *(Optional)* **Low temperature for a factual task** — ask a factual question (e.g. `What is the capital of France?`) at temperature 0 and 1 and show the answer stays correct while only phrasing varies — illustrating why facts want low temperature.

## Architecture / workflow / diagram
Include a Markdown cell showing how temperature reshapes the distribution:

```text
next-token probabilities for "The sky is ___"

temperature = 0 (peaked, near-greedy)      temperature = 1 (flattened, diverse)
 blue  ████████████████  0.82               blue  ███████      0.34
 clear ██                0.08               clear ████         0.20
 grey  █                 0.05               grey  ███          0.17
 ...   ·                 ...                ...   ██           ...
        ▲ almost always "blue"                     ▲ "clear"/"grey" now plausible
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
- [ ] Runs top-to-bottom via `pytest --nbmake 00-fundamentals/03_temperature_and_sampling.ipynb`
- [ ] Standalone — no dependency on any other notebook or on `utils/`
- [ ] Every LLM code cell prints its output
- [ ] New terms linked to `docs/glossary.md` (add the term if missing)
- [ ] Includes the diagram / workflow described above
- [ ] Self-contained — all helpers defined inline in the notebook; nothing imported from `utils/`; no hard-coded API keys (read from `.env`)

## References
- Holtzman et al., *The Curious Case of Neural Text Degeneration* (nucleus sampling) — https://arxiv.org/abs/1904.09751
- OpenAI API reference — temperature & top_p — https://platform.openai.com/docs/api-reference/chat/create
- Course glossary: [Temperature](../docs/glossary.md#temperature), [Sampling](../docs/glossary.md#sampling)
