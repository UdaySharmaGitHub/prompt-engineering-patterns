from __future__ import annotations

import os

from openai import OpenAI

DEFAULT_MODEL = "claude-haiku-5-5"


def make_client() -> OpenAI:
    return OpenAI(
        api_key=os.environ["API_KEY"],
        base_url=os.environ["API_BASE_URL"],
    )


def chat(
    messages: list[dict],
    *,
    model: str = DEFAULT_MODEL,
    system: str = "",
    max_tokens: int = 1024,
    **kwargs,
) -> str:
    """Send messages and return the assistant reply text."""
    client = make_client()
    if system:
        messages = [{"role": "system", "content": system}, *messages]
    response = client.chat.completions.create(
        model=model,
        max_tokens=max_tokens,
        messages=messages,
        **kwargs,
    )
    return response.choices[0].message.content
