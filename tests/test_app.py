from notes_app.app import app
from tests.conftest import POSTED


def test_a_meeting_is_shown_without_its_transcript():
    response = app.test_client().get("/meetings/m1")
    assert response.status_code == 200
    assert response.get_json() == {"id": "m1", "title": "Launch review", "room": "B-204",
                                   "attendees": ["ada", "alan"], "summary": None}


def test_a_summary_is_written_and_shared():
    response = app.test_client().post("/meetings/m1/summary")
    assert response.get_json() == {"meeting_id": "m1", "text": "- Launch review: ship Friday", "posted": True}
    assert POSTED[-1] == {"text": "- Launch review: ship Friday", "meeting": "m1"}
