"""One place to choose the chat model for every lesson.

Usage in a notebook or script:

    from langgraph_lab import get_llm
    llm = get_llm()                      # Groq, model from GROQ_MODEL
    llm = get_llm(temperature=0.7)       # override any setting
    llm = get_llm("openai/gpt-oss-20b")  # a different Groq model

Switch provider for everything by setting LLM_PROVIDER=openai in .env
(then OPENAI_API_KEY is required instead of GROQ_API_KEY).
"""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.language_models.chat_models import BaseChatModel

PROJECT_ROOT = Path(__file__).resolve().parents[2]

_DEFAULT_MODELS = {
    "groq": "openai/gpt-oss-120b",
    "openai": "gpt-4o",
}


def load_env(override: bool = False) -> Path:
    """Load the project's .env, wherever the notebook/script runs from."""
    env_path = PROJECT_ROOT / ".env"
    load_dotenv(env_path, override=override)
    return env_path


def get_llm(model: str | None = None, temperature: float = 0, **kwargs) -> BaseChatModel:
    """Return the chat model used in place of the course's ChatOpenAI(...)."""
    load_env()
    provider = os.getenv("LLM_PROVIDER", "groq").strip().lower()

    if provider == "groq":
        from langchain_groq import ChatGroq

        kwargs.setdefault("max_retries", 3)  # free tier returns 429s; retry with backoff
        return ChatGroq(
            model=model or os.getenv("GROQ_MODEL", _DEFAULT_MODELS["groq"]),
            temperature=temperature,
            **kwargs,
        )

    if provider == "openai":
        from langchain_openai import ChatOpenAI

        return ChatOpenAI(
            model=model or os.getenv("OPENAI_MODEL", _DEFAULT_MODELS["openai"]),
            temperature=temperature,
            **kwargs,
        )

    raise ValueError(f"Unknown LLM_PROVIDER={provider!r}; use 'groq' or 'openai'.")
