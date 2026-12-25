# OpsFlo AI Developer Intern Assignment
- Task 1: Intelligent Maintenance Agent (Groq, Pydantic, SQLite)
- Task 4: RAG Assistant (LangChain, sentence-transformers, ChromaDB, Groq)

## Setup in VS Code
Needs Python 3.10 to 3.12 and the VS Code Python extension.
1. Unzip, then File > Open Folder > `opsflo-ai-developer-assignment`.
2. Open Terminal > New Terminal and create the environment:
   - Windows: `python -m venv .venv` then `.venv\Scripts\activate`
   - Mac/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
3. `pip install -r requirements.txt` (large download because of PyTorch)
4. Copy `.env.example` to `.env` and put your Groq key in it.
5. Ctrl+Shift+P > Python: Select Interpreter > choose `.venv`.
6. Open Run and Debug (Ctrl+Shift+D), pick an app and press F5.

## Tests (no API key needed)
    python -m unittest discover -s task-1-maintenance-agent/tests
    python -m unittest discover -s task-4-rag-assistant/tests

## Sample outputs (needs API key)
    python task-1-maintenance-agent/run_samples.py
    python task-4-rag-assistant/run_samples.py
Check the results by hand, then commit them.
