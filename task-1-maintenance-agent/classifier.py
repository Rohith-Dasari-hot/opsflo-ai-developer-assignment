"""Sends a complaint to Groq and validates the reply."""
import os

from groq import Groq
from pydantic import ValidationError

from models import Classification
from prompt import SYSTEM_PROMPT

# Used when the model gives an unusable reply twice. Medium so a person looks at it.
FALLBACK = Classification(
    category="Unknown", priority="Medium",
    reason="Automatic classification failed; please review manually.",
)


def classify(complaint, client=None, attempts=2):
    client = client or Groq()
    for _ in range(attempts):
        response = client.chat.completions.create(
            model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
            temperature=0,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": complaint},
            ],
        )
        try:
            return Classification.model_validate_json(response.choices[0].message.content or "")
        except ValidationError:
            continue
    return FALLBACK
