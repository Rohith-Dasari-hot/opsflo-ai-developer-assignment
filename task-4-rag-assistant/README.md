# Task 4: RAG Assistant
Run: `python main.py`
Documents are chunked (400 characters, 60 overlap), embedded with all-MiniLM-L6-v2, stored in ChromaDB,
and the top 3 chunks are passed to the Groq model. Chunks and answers are logged to `logs/`.
Unsupported questions are handled by a prompt instruction, which reduces but does not eliminate made-up answers.
The documents are short self-written samples, not real manuals.
