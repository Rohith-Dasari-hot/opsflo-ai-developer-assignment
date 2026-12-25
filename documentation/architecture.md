# Architecture
```mermaid
flowchart LR
  C[Complaint] --> G[Groq model] --> V[Pydantic check] --> S[(SQLite)] --> J[JSON shown]
```
```mermaid
flowchart LR
  D[Documents] --> K[Chunks] --> E[Embeddings] --> DB[(ChromaDB)]
  Q[Question] --> DB --> T[Top 3 chunks] --> L[Groq model] --> A[Answer and log]
```
