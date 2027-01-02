from unittest.mock import MagicMock

import httpx
from openai import RateLimitError

import agent

def test_retry(monkeypatch):
    monkeypatch.setattr(agent.time, "sleep", lambda seconds: None)
    request = httpx.Request("POST", "https://example.com")
    response = httpx.Response(429, request=request)
    error = RateLimitError("slow down", response=response, body=None)
    client = MagicMock()
    client.chat.completions.create.side_effect = [error, "ok"]
    assert agent.create_with_retry(client) == "ok"

def test_trim():
    system = {"role": "system", "content": "s"}
    old = {"role": "user", "content": "old"}
    new = {"role": "user", "content": "new"}
    messages = [system, old, new]
    assert agent.trim(messages, budget=1) == [system, new]
    assert messages == [system, old, new]