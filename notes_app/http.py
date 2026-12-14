"""One factory for outbound HTTP clients, so they all share timeouts, proxy and User-Agent."""

import httpx

from notes_app.config import HTTP_OPTIONS


def make_client(base_url: str) -> httpx.Client:
    return httpx.Client(base_url=base_url, **HTTP_OPTIONS)
