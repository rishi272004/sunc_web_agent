"""
Synchronous Serper Web Search Agent
"""

import os
import time
import requests
from typing import Dict, Optional


SERPER_ENDPOINT = "https://google.serper.dev/search"


class SimpleCache:
    def __init__(self, ttl_seconds: int = 300):
        self.ttl = ttl_seconds
        self._store = {}

    def get(self, key: str):
        v = self._store.get(key)
        if not v:
            return None
        value, ts = v
        if time.time() - ts > self.ttl:
            del self._store[key]
            return None
        return value

    def set(self, key: str, value):
        self._store[key] = (value, time.time())


class SerperSearchAgent:
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.environ.get("SERPER_API_KEY")
        if not self.api_key:
            raise ValueError("Please set SERPER_API_KEY environment variable or pass api_key.")
        self.cache = SimpleCache(ttl_seconds=300)

    def search(self, query: str, gl: str = "us", hl: str = "en", num: int = 10) -> Dict:
        cached = self.cache.get((query, gl, hl, num))
        if cached:
            return cached

        payload = {"q": query, "gl": gl, "hl": hl, "num": num}
        headers = {"X-API-KEY": self.api_key, "Content-Type": "application/json"}

        resp = requests.post(SERPER_ENDPOINT, json=payload, headers=headers, timeout=30)
        if resp.status_code != 200:
            raise RuntimeError(f"Serper returned {resp.status_code}: {resp.text}")

        result = resp.json()
        self.cache.set((query, gl, hl, num), result)
        return result

    def summarize_snippets(self, serper_response: Dict, max_chars: int = 800) -> str:
        parts = []
        if serper_response.get("answer_box"):
            ab = serper_response["answer_box"]
            if ab.get("answer"):
                parts.append(str(ab["answer"]))
            elif ab.get("snippet"):
                parts.append(str(ab["snippet"]))

        organic = serper_response.get("organic", [])
        for r in organic[:5]:
            if r.get("snippet"):
                parts.append(r["snippet"])
            elif r.get("title"):
                parts.append(r["title"])

        joined = "\n\n".join(parts)
        if len(joined) > max_chars:
            return joined[:max_chars].rsplit(" ", 1)[0] + "..."
        return joined
