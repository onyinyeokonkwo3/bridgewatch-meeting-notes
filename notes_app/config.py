"""Settings, read from the environment."""

import os

CALENDAR_URL = os.getenv("CALENDAR_URL", "https://calendar.example.com/api")
WEBHOOK_URL = os.getenv("WEBHOOK_URL", "https://hooks.example.com/notes")
SUMMARY_MODEL = os.getenv("SUMMARY_MODEL", "gpt-5-mini")

# Options for the calendar client. The office network sends outbound traffic
# through a proxy when HTTPS_PROXY is set.
HTTP_OPTIONS = {
    "timeout": float(os.getenv("HTTP_TIMEOUT", "10")),
    "proxies": os.getenv("HTTPS_PROXY") or None,
    "headers": {"User-Agent": "meeting-notes/1.4"},
}
