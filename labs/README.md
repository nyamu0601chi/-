# Frontier Tech Lab
Python 3.10+ learning demos. Original Focus Tasks remains at repository root.

Run `python labs/<name>/main.py` for fde, agent, rag, evals, edge-ai, workflow, llmops. These include basic assertions. Install optional dependencies with `pip install -r labs/requirements.txt` for MCP and API. Run MCP with `python labs/mcp/main.py` (stdio client required). Run API with `cd labs/api && uvicorn main:app --reload`, then visit http://127.0.0.1:8000/docs.

Limitations: FDE is a sample data integration; agent is deterministic tool dispatch; RAG is lexical retrieval only, without generation; edge-ai is simulated quantization; API uses in-memory storage. No external model or API keys required. Not production-ready. Tests have not been executed.
