"""Web page for both apps (Streamlit)."""
import os
import sqlite3
import sys
from contextlib import closing
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent
sys.path += [str(ROOT / "task-1-maintenance-agent"), str(ROOT / "task-4-rag-assistant")]

load_dotenv(ROOT / ".env")  # local run
try:  # deployed run: Streamlit secrets
    for name, value in st.secrets.items():
        os.environ[name] = str(value)
except FileNotFoundError:
    pass

from classifier import classify
from database import DB_PATH, save
from embeddings import get_embeddings
from llm_handler import answer
from retriever import retrieve
from vector_store import build_store


@st.cache_resource(show_spinner="Loading documents...")
def get_store():
    return build_store(get_embeddings())


st.set_page_config(page_title="OpsFlo Maintenance Assistant")
st.title("OpsFlo Maintenance Assistant")
st.caption("Public demo: do not enter personal or confidential information.")

if not os.getenv("GROQ_API_KEY"):
    st.error("GROQ_API_KEY is not set.")
    st.stop()

agent_tab, rag_tab = st.tabs(["Complaint Agent", "Document Q&A"])

with agent_tab:
    complaint = st.text_input("Describe the problem", max_chars=500)
    if st.button("Submit complaint") and complaint.strip():
        try:
            record = {"complaint": complaint.strip(), **classify(complaint.strip()).model_dump()}
            record["id"] = save(record)
            st.json(record)
            st.success("Saved to database.")
        except Exception as error:
            st.error(f"Request failed: {type(error).__name__}")
    if DB_PATH.exists():
        with closing(sqlite3.connect(DB_PATH)) as conn:
            rows = conn.execute(
                "SELECT id, complaint, category, priority, created_at "
                "FROM maintenance_complaints ORDER BY id DESC LIMIT 10"
            ).fetchall()
        st.subheader("Recent complaints")
        st.dataframe(
            [dict(zip(["id", "complaint", "category", "priority", "created_at"], r)) for r in rows],
            hide_index=True,
        )

with rag_tab:
    question = st.text_input("Ask about maintenance", max_chars=500)
    if st.button("Ask") and question.strip():
        try:
            chunks = retrieve(get_store(), question.strip())
            reply = answer(question.strip(), chunks)
            print({"question": question, "chunks": chunks, "answer": reply})  # server log
            st.subheader("Answer")
            st.write(reply)
            st.subheader("Retrieved chunks")
            for chunk in chunks:
                with st.expander(f"{chunk['source']} (distance {chunk['distance']})"):
                    st.text(chunk["text"])
        except Exception as error:
            st.error(f"Request failed: {type(error).__name__}")