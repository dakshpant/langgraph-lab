# AGENTS.md

Learning workspace for LangChain Academy "Introduction to LangGraph". The official course repo is
`../langchain-academy`: treat it as read-only reference and never edit it.

## Setup and commands
- Python 3.13, managed with **uv**. Install: `uv sync`. Add deps: `uv add <pkg>` (never `pip install`).
- Sanity check: `uv run python scripts/check_setup.py`
- Notebooks: run in VS Code / Cursor with the `.venv` kernel. Jupyter UI is intentionally not installed (disk space); don't add it.
- Studio graphs: `cd studio/module-N && uv run langgraph dev`

## Conventions
- Get chat models only through `langgraph_lab.get_llm()` (`src/langgraph_lab/llm.py`). Don't instantiate
  `ChatOpenAI`/`ChatGroq` directly in lessons. Default provider is Groq (`openai/gpt-oss-120b`).
- Secrets live only in `.env` (gitignored); `.env.example` holds placeholders. Never hardcode keys
  or print them.
- Notebooks: `notebooks/module-N/<lesson>.ipynb`, named after the course notebook they follow.
- Studio copies: `studio/module-N/`, with `langgraph.json` `"env": "../../.env"`.

## Gotchas
- Groq has no embeddings. Use FastEmbed (`langchain_community.embeddings.fastembed`) + Qdrant local mode.
- Groq free tier rate-limits per model per day; 429 means wait or switch to `openai/gpt-oss-20b`.
- Structured output on Groq gpt-oss models can fail; try `with_structured_output(..., method="json_schema")`.
- When helping with a lesson, explain the LangGraph concept. The goal is learning, not just working code.
