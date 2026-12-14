"""The calendar API: where meetings and their transcripts come from."""

from notes_app.config import CALENDAR_URL
from notes_app.http import make_client
from notes_app.models import Meeting


def get_meeting(meeting_id: str) -> Meeting:
    with make_client(CALENDAR_URL) as client:
        response = client.get(f"/meetings/{meeting_id}")
        response.raise_for_status()
    return Meeting.model_validate(response.json())
