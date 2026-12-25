import json
import os
from pathlib import Path

from dotenv import load_dotenv
from groq import GroqError

from classifier import classify
from database import save

load_dotenv(Path(__file__).resolve().parent.parent / ".env")


def process(complaint):
    record = {"complaint": complaint, **classify(complaint).model_dump()}
    record["id"] = save(record)
    return record


def main():
    if os.getenv("GROQ_API_KEY", "your_groq_key_here") == "your_groq_key_here":
        raise SystemExit("Add your GROQ_API_KEY to the .env file in the project root.")
    print("Maintenance Agent. Type a complaint, or 'exit' to quit.")
    while True:
        complaint = input("\nComplaint: ").strip()
        if complaint.lower() == "exit":
            break
        if not complaint:
            continue
        try:
            print(json.dumps(process(complaint), indent=4))
            print("Saved to database.")
        except GroqError as error:
            print(f"Groq request failed: {error}")


if __name__ == "__main__":
    main()
