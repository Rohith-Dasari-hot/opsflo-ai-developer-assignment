import sys
import tempfile
import unittest
from pathlib import Path

from langchain_core.embeddings import DeterministicFakeEmbedding

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from retriever import retrieve
from vector_store import build_store


class RetrievalTests(unittest.TestCase):
    # Fake embeddings: tests the pipeline, not the quality of the search.
    def test_store_and_retrieve(self):
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
            store = build_store(DeterministicFakeEmbedding(size=32), folder)
            chunks = retrieve(store, "belt vibration")
            self.assertEqual(len(chunks), 3)
            self.assertTrue(all(c["source"].endswith(".txt") for c in chunks))


if __name__ == "__main__":
    unittest.main()
