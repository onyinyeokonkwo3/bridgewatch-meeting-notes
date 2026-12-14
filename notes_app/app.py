"""The web app: look up a meeting, or summarize it and share the summary."""

from flask import Flask, jsonify

from notes_app.calendar import get_meeting
from notes_app.models import Summary
from notes_app.summarize import summarize
from notes_app.webhooks import post_summary

app = Flask(__name__)


@app.get("/meetings/<meeting_id>")
def meeting(meeting_id):
    return jsonify(get_meeting(meeting_id).model_dump(exclude={"transcript"}))


@app.post("/meetings/<meeting_id>/summary")
def share_summary(meeting_id):
    found = get_meeting(meeting_id)
    summary = Summary(meeting_id=found.id, text=summarize(found))
    summary.posted = post_summary(summary)
    return jsonify(summary.model_dump())
