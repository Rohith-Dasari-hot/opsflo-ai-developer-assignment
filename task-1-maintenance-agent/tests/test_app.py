import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace as NS

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from classifier import FALLBACK, classify
from database import save


def fake_client(reply):
    response = NS(choices=[NS(message=NS(content=reply))])
    return NS(chat=NS(completions=NS(create=lambda **_: response)))


class AppTests(unittest.TestCase):
    def test_valid_reply(self):
        reply = '{"category":"Electrical","priority":"High","reason":"Wiring"}'
        self.assertEqual(classify("x", fake_client(reply)).category, "Electrical")

    def test_bad_reply_falls_back(self):
        reply = '{"category":"Plumbing","priority":"Urgent","reason":"x"}'
        self.assertEqual(classify("x", fake_client(reply)), FALLBACK)

    def test_save(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "t.db"
            save({"complaint": "a'b", "category": "Unknown", "priority": "Low"}, path)
            conn = sqlite3.connect(path)
            self.assertEqual(conn.execute("SELECT complaint FROM maintenance_complaints").fetchone()[0], "a'b")
            conn.close()


if __name__ == "__main__":
    unittest.main()
