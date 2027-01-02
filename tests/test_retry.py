from unittest.mock import MagicMock, patch

import httpx
from openai import RateLimitError

import agent

request = httpx.Request("POST", "https://example.com")
response = httpx.Response(429, headers={"retry-after": "3"}, request=request)
error = RateLimitError("slow down", response=response, body=None)

client = MagicMock()
client.chat.completions.create.side_effect = [error, error, "ok"]

with patch("agent.time.sleep") as sleep:
    assert agent.create_with_retry(client) == "ok"

assert client.chat.completions.create.call_count == 3
assert sleep.call_count == 2
sleep.assert_called_with(3.0)
print("Retry test passed")