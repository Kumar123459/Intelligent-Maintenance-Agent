from pydantic import BaseModel, Field
from typing import Literal


class MaintenanceResult(BaseModel):

    category: Literal[
        "Electrical",
        "Mechanical",
        "Sensor",
        "Unknown"
    ]

    priority: Literal[
        "Low",
        "Medium",
        "High"
    ]

    explanation: str = Field(min_length=1)