import json
import os
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv
from groq import GroqError

from embeddings import get_embeddings
from llm_handler import answer
from retriever import retrieve
from vector_store import build_store

load_dotenv(Path(__file__).resolve().parent.parent / ".env")
LOG_FILE = Path(__file__).parent / "logs" / "retrieval_log.jsonl"


def ask(store, question):
    chunks = retrieve(store, question)
    record = {
        "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "question": question,
        "retrieved_chunks": chunks,
        "answer": answer(question, chunks),
    }
    LOG_FILE.parent.mkdir(exist_ok=True)
    with LOG_FILE.open("a", encoding="utf-8") as log:
        log.write(json.dumps(record) + "\n")
    return record


def start():
    if os.getenv("GROQ_API_KEY", "your_groq_key_here") == "your_groq_key_here":
        raise SystemExit("Add your GROQ_API_KEY to the .env file in the project root.")
    print("Loading documents (first run downloads the embedding model)...")
    return build_store(get_embeddings())


def main():
    store = start()
    print("RAG Assistant. Ask a question, or 'exit' to quit.")
    while True:
        question = input("\nQuestion: ").strip()
        if question.lower() == "exit":
            break
        if not question:
            continue
        try:
            record = ask(store, question)
        except GroqError as error:
            print(f"Groq request failed: {error}")
            continue
        print("\nRetrieved chunks:")
        for i, c in enumerate(record["retrieved_chunks"], 1):
            print(f"\n{i}. {c['source']} (distance {c['distance']})\n{c['text']}")
        print(f"\nAnswer:\n{record['answer']}")


if __name__ == "__main__":
    main()
