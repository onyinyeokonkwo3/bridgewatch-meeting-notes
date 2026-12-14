import pytest
from pydantic import ValidationError

from notes_app.models import Meeting


def test_a_meeting_loads():
    meeting = Meeting(id="m1", title="Launch review", room="B-204")
    assert meeting.attendees == [] and meeting.summary is None


def test_a_badly_named_room_is_refused():
    with pytest.raises(ValidationError):
        Meeting(id="m1", title="Launch review", room="the big room")
