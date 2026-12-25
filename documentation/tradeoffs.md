# Trade-offs
- LLM instead of keywords: handles varied wording, but needs internet and can be wrong.
- SQLite instead of PostgreSQL: no server to set up.
- Local embeddings: no embedding API cost, but a large install.
- ChromaDB: simple local storage. The index is rebuilt at startup, which only suits small document sets.
