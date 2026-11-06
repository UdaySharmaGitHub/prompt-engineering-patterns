from __future__ import annotations

from pathlib import Path

from dotenv import load_dotenv


def load_env(path: str | None = None) -> None:
    """Load .env from the repo root, or from *path* if given."""
    env_path = Path(path) if path else Path(__file__).parent.parent / ".env"
    load_dotenv(env_path)


def user(content: str) -> dict:
    return {"role": "user", "content": content}


def assistant(content: str) -> dict:
    return {"role": "assistant", "content": content}
