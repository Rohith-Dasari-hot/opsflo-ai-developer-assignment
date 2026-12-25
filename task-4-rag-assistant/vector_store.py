from pathlib import Path

from langchain_chroma import Chroma

from chunking import split
from document_loader import load_documents

DB_DIR = Path(__file__).parent / "vector_db"


def build_store(embeddings, persist_directory=DB_DIR):
    store = Chroma(
        collection_name="maintenance_documents",
        embedding_function=embeddings,
        persist_directory=str(persist_directory),
        collection_metadata={"hnsw:space": "cosine"},
    )
    # Rebuild at startup so edited or deleted documents are never left stale.
    store.reset_collection()
    store.add_documents(split(load_documents()))
    return store
