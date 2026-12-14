"""Local stand-ins for the calendar API, OpenAI and the team channel, so the tests run offline (also in CI)."""

import json
import os
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

MEETINGS = {
    "m1": {"id": "m1", "title": "Launch review", "room": "B-204", "attendees": ["ada", "alan"],
           "transcript": "We agreed to ship on Friday. Alan owns the release notes."},
}
POSTED = []


class FakeServices(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def _json(self, status, payload):
        body = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        meeting = MEETINGS.get(self.path.rsplit("/", 1)[-1]) if self.path.startswith("/calendar/meetings/") else None
        return self._json(200, meeting) if meeting else self._json(404, {"error": "not found"})

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers.get("content-length", 0))) or b"{}")
        if self.path == "/hook":
            POSTED.append(body)
            return self._json(200, {"ok": True})
        if self.path.endswith("/chat/completions"):
            title = body["messages"][-1]["content"].splitlines()[0]
            return self._json(200, {
                "id": "c1", "object": "chat.completion", "created": 0, "model": body["model"],
                "choices": [{"index": 0, "finish_reason": "stop",
                             "message": {"role": "assistant", "content": f"- {title}: ship Friday\n"}}],
                "usage": {"prompt_tokens": 20, "completion_tokens": 6, "total_tokens": 26},
            })
        return self._json(404, {"error": "unknown path"})


SERVER = ThreadingHTTPServer(("127.0.0.1", 0), FakeServices)
threading.Thread(target=SERVER.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{SERVER.server_port}"
# Read by notes_app.config (when imported) and by the OpenAI client.
os.environ.update(CALENDAR_URL=f"{BASE}/calendar", WEBHOOK_URL=f"{BASE}/hook",
                  OPENAI_API_KEY="test-key", OPENAI_BASE_URL=f"{BASE}/v1")
