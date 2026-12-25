"""Allowed values and validation for a classified complaint."""
from typing import Literal

from pydantic import BaseModel, ConfigDict


class Classification(BaseModel):
    # Any other value or extra field from the model is rejected.
    model_config = ConfigDict(extra="forbid")

    category: Literal["Electrical", "Mechanical", "Sensor", "Unknown"]
    priority: Literal["Low", "Medium", "High"]
    reason: str
