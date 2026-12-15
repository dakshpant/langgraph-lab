# Studio graphs

When a lesson uses Studio (from Module 1), copy that module's folder here instead of running it in the clone:

```bash
cp -r ../langchain-academy/module-1/studio studio/module-1
```

Then in the copy:
1. Replace `from langchain_openai import ChatOpenAI` / `ChatOpenAI(...)` with `from langgraph_lab import get_llm` / `get_llm()`.
2. In `langgraph.json`, point `"env"` at the project file: `"env": "../../.env"`.
3. From that folder run: `uv run langgraph dev`, then open the Studio URL it prints.

`langgraph_lab` is installed in this project's venv, so the graph files can import it.
