"""Runs the sample complaints and saves the real results."""
import json
from pathlib import Path

from main import process

here = Path(__file__).parent
lines = (here / "sample_inputs" / "complaints.txt").read_text(encoding="utf-8").splitlines()
results = [process(line) for line in lines if line.strip()]
(here / "sample_outputs" / "results.json").write_text(json.dumps(results, indent=4), encoding="utf-8")
print(json.dumps(results, indent=4))
