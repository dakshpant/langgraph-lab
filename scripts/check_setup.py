"""Verify keys and connectivity before starting the course.

Run:  uv run python scripts/check_setup.py
"""

from __future__ import annotations

import os
import sys

from langgraph_lab import get_llm, load_env

REQUIRED = ["GROQ_API_KEY", "TAVILY_API_KEY", "LANGSMITH_API_KEY"]


def is_placeholder(value: str) -> bool:
    return not value or value.endswith("...") or "xxx" in value


def main() -> int:
    env_path = load_env()
    print(f"Python {sys.version.split()[0]}  |  .env: {env_path} ({'found' if env_path.exists() else 'MISSING'})")

    ok = True
    for key in REQUIRED:
        value = os.getenv(key, "")
        status = "MISSING / placeholder" if is_placeholder(value) else "set"
        ok &= status == "set"
        print(f"  {key:<20} {status}")
    print(f"  LANGSMITH_TRACING    {os.getenv('LANGSMITH_TRACING', 'unset')}")

    if not ok:
        print("\nFill in the missing keys in .env, then re-run.")
        return 1

    print("\nCalling the model...")
    try:
        reply = get_llm().invoke("Reply with exactly: setup ok")
        print(f"  Model replied: {reply.content!r}")
    except Exception as exc:  # show the real error, e.g. 401 bad key or 429 rate limit
        print(f"  Model call failed: {type(exc).__name__}: {exc}")
        return 1

    print("\nTavily search...")
    try:
        from langchain_tavily import TavilySearch

        data = TavilySearch(max_results=1).invoke({"query": "What is LangGraph?"})
        results = data.get("results", []) if isinstance(data, dict) else data
        print(f"  Tavily returned {len(results)} result(s)")
    except Exception as exc:
        print(f"  Tavily failed: {type(exc).__name__}: {exc}")
        return 1

    print("\nAll good - open notebooks/module-0 and start the course.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
