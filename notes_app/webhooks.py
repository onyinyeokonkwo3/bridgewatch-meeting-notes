"""Posting summaries to the team channel."""

import requests

from notes_app.config import WEBHOOK_URL
from notes_app.models import Summary


def post_summary(summary: Summary) -> bool:
    response = requests.post(WEBHOOK_URL, json={"text": summary.text, "meeting": summary.meeting_id}, timeout=10)
    return response.status_code == 200
