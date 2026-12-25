"""Runs the sample questions and saves the real results."""
import json
from pathlib import Path

from main import ask, start

here = Path(__file__).parent
store = start()
lines = (here / "sample_inputs" / "questions.txt").read_text(encoding="utf-8").splitlines()
results = [ask(store, line) for line in lines if line.strip()]
(here / "sample_outputs" / "results.json").write_text(json.dumps(results, indent=4), encoding="utf-8")
for r in results:
    print(f"\nQ: {r['question']}\nA: {r['answer']}")
