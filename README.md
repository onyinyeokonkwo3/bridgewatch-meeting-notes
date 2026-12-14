# Meeting notes

A small Flask app that pulls a meeting from the calendar API, has OpenAI summarize it, and posts the summary
to the team channel.

```
notes_app/
  app.py        Flask routes
  calendar.py   calendar API client
  http.py       shared HTTP client factory (timeouts, proxy, User-Agent)
  models.py     pydantic models
  summarize.py  OpenAI summaries
  webhooks.py   posting to the team channel
```

Run the tests (offline: fake calendar, OpenAI and channel servers start in `tests/conftest.py`):

```sh
pip install -r requirements.txt pytest
python -m pytest -q
```

This is a demo repository for [Bridgewatch](https://bridgewatch.dev): it pins `httpx` 0.27 and `pydantic`
1.10, and uses APIs their newer releases removed.
