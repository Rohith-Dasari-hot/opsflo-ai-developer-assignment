# Task 1: Maintenance Agent
Run: `python main.py`
The Groq model picks category and priority, Pydantic validates the reply, and SQLite stores it.
An invalid reply is retried once, then saved as Unknown / Medium for manual review.
Inputs are in `sample_inputs/`; `run_samples.py` writes `sample_outputs/`.
