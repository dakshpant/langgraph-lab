# langgraph-lab

My hands-on workspace for LangChain Academy's **Introduction to LangGraph**.
The official repo sits next to this folder (`../langchain-academy`) as a read-only reference;
everything I type and run lives here.

## Stack
| Piece | Choice |
|---|---|
| Python / env | 3.13 via **uv** |
| Chat model | **Groq** `openai/gpt-oss-120b` (free tier) via `langgraph_lab.get_llm()` |
| Search | Tavily |
| Tracing | LangSmith |
| Embeddings / vector DB (later, own projects) | FastEmbed + Qdrant local mode |

## First-time setup
```bash
cd ~/Developer/langgraph-course/langgraph-lab
uv sync                                   # creates .venv, installs everything
# edit .env and paste your real keys
uv run python scripts/check_setup.py      # verifies keys + a Groq call + Tavily
git init && git add -A && git commit -m "Initial setup"   # .env is gitignored
```

## Daily workflow
Open the `langgraph-lab` folder in VS Code or Cursor, open a notebook, and pick
**Select Kernel → `.venv` (Python 3.13)**. (No Jupyter UI is installed, to save disk space;
only `ipykernel` is.)
- Open the course notebook in `../langchain-academy/module-N/` side by side.
- Retype it in `notebooks/module-N/`; don't copy-paste.
- In each notebook, replace the course's setup and model cells with:
  ```python
  from langgraph_lab import get_llm, load_env
  load_env()
  llm = get_llm()
  ```
- Pull course updates without conflicts: `cd ../langchain-academy && git pull`

## Groq notes
- Free-tier limits are per model and per day. Check yours at https://console.groq.com/settings/limits.
  If you hit 429s, switch to `get_llm("openai/gpt-oss-20b")` or wait for the reset.
- Modules 4-5 use structured output. If `llm.with_structured_output(Schema)` fails on Groq, try
  `method="json_schema"`.
- To run any lesson on OpenAI instead, set `LLM_PROVIDER=openai` and `OPENAI_API_KEY` in `.env`.

## Layout
```
langgraph-lab/
├── src/langgraph_lab/llm.py   # get_llm(), load_env(): one place to choose the model
├── notebooks/module-0..6/     # my versions of each lesson
├── studio/                    # copied Studio graphs (see studio/README.md)
├── scripts/check_setup.py     # sanity check for keys and connectivity
├── .env.example               # template; real keys go in .env (gitignored)
├── AGENTS.md / CLAUDE.md      # instructions for coding agents
└── pyproject.toml / uv.lock
```
