from pathlib import Path

from langchain_core.documents import Document

DOCS_DIR = Path(__file__).parent / "documents"


def load_documents(folder=DOCS_DIR):
    return [
        Document(page_content=f.read_text(encoding="utf-8"), metadata={"source": f.name})
        for f in sorted(Path(folder).glob("*.txt"))
    ]
