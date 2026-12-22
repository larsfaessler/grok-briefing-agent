"""Minimal client for the xAI (Grok) API.

Uses only the Python standard library. The xAI API is OpenAI-compatible,
so this posts to /v1/chat/completions with a bearer token.
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from dataclasses import dataclass

DEFAULT_BASE_URL = "https://api.x.ai/v1"
DEFAULT_MODEL = "grok-4.7"


class GrokAPIError(RuntimeError):
    """Raised when the Grok API returns an error or cannot be reached."""


@dataclass
class GrokClient:
    api_key: str
    model: str = DEFAULT_MODEL
    base_url: str = DEFAULT_BASE_URL
    timeout: float = 60.0

    @classmethod
    def from_env(cls) -> "GrokClient":
        api_key = os.environ.get("XAI_API_KEY", "").strip()
        if not api_key:
            raise GrokAPIError(
                "XAI_API_KEY is not set. Create a key at https://console.x.ai "
                "and export it: export XAI_API_KEY=your_key_here"
            )
        return cls(
            api_key=api_key,
            model=os.environ.get("XAI_MODEL", DEFAULT_MODEL),
            base_url=os.environ.get("XAI_BASE_URL", DEFAULT_BASE_URL).rstrip("/"),
        )

    def chat(self, messages: list[dict], temperature: float = 0.4) -> str:
        """Send a chat completion request and return the reply text."""
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
        }
        request = urllib.request.Request(
            f"{self.base_url}/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                data = json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")
            raise GrokAPIError(f"Grok API error {exc.code}: {detail}") from exc
        except urllib.error.URLError as exc:
            raise GrokAPIError(f"Could not reach the Grok API: {exc.reason}") from exc

        try:
            return data["choices"][0]["message"]["content"].strip()
        except (KeyError, IndexError, TypeError) as exc:
            raise GrokAPIError(f"Unexpected Grok API response: {data!r}") from exc
