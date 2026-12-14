"""Summaries, written by OpenAI."""

from openai import OpenAI

from notes_app.config import SUMMARY_MODEL
from notes_app.models import Meeting

PROMPT = "Summarize this meeting in three short bullet points for people who missed it."


def summarize(meeting: Meeting, client: OpenAI | None = None) -> str:
    client = client or OpenAI()
    response = client.chat.completions.create(
        model=SUMMARY_MODEL,
        messages=[
            {"role": "system", "content": PROMPT},
            {"role": "user", "content": f"{meeting.title}\n\n{meeting.transcript}"},
        ],
    )
    return response.choices[0].message.content.strip()
