"""The data the app passes around."""

from typing import List, Optional

from pydantic import BaseModel, Field


class Meeting(BaseModel):
    id: str
    title: str = Field(..., min_length=1)
    # Rooms are named like "B-204": building letter, dash, three digits.
    room: str = Field(..., pattern=r"^[A-Z]-\d{3}$")
    attendees: List[str] = []
    transcript: str = ""
    summary: Optional[str] = None


class Summary(BaseModel):
    meeting_id: str
    text: str
    posted: bool = False
