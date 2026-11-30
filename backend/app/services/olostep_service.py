"""Centralized Olostep web data service."""

from __future__ import annotations

import logging
import time
from dataclasses import dataclass
from typing import Any, Dict, Optional

import httpx

from app.core.config import get_settings

logger = logging.getLogger("recruitx.olostep")

_cache: dict[str, tuple[float, Any]] = {}
CACHE_TTL = 300


@dataclass
class OlostepResult:
    ok: bool
    data: Any = None
    error: Optional[str] = None
    cached: bool = False


def _api_key() -> str:
    key = get_settings().OLOSTEP_API_KEY
    if not key:
        raise RuntimeError("OLOSTEP_API_KEY is not configured")
    return key


def _request(method: str, path: str, payload: Optional[Dict[str, Any]] = None, retries: int = 3) -> Any:
    settings = get_settings()
    url = f"{settings.OLOSTEP_BASE_URL.rstrip('/')}/{path.lstrip('/')}"
    headers = {"Authorization": f"Bearer {_api_key()}", "Content-Type": "application/json"}
    last_exc: Optional[Exception] = None
    for attempt in range(retries):
        try:
            with httpx.Client(timeout=settings.OLOSTEP_TIMEOUT_SECONDS) as client:
                resp = client.request(method, url, json=payload, headers=headers)
            if resp.status_code == 429 or resp.status_code >= 500:
                time.sleep(0.5 * (attempt + 1))
                last_exc = RuntimeError(f"Olostep HTTP {resp.status_code}")
                continue
            resp.raise_for_status()
            return resp.json()
        except Exception as exc:  # noqa: BLE001
            last_exc = exc
            logger.warning("Olostep request failed (attempt %s): %s", attempt + 1, exc)
            time.sleep(0.5 * (attempt + 1))
    raise RuntimeError(str(last_exc))


def _cached(key: str, factory):
    now = time.time()
    if key in _cache and now - _cache[key][0] < CACHE_TTL:
        return OlostepResult(ok=True, data=_cache[key][1], cached=True)
    try:
        data = factory()
        _cache[key] = (now, data)
        return OlostepResult(ok=True, data=data)
    except Exception as exc:  # noqa: BLE001
        logger.error("Olostep error: %s", exc)
        return OlostepResult(ok=False, error=str(exc))


def search(query: str, limit: int = 10) -> OlostepResult:
    if not query:
        return OlostepResult(ok=False, error="query is required")
    key = f"search:{query}:{limit}"
    return _cached(key, lambda: _request("POST", "searches", {"query": query, "limit": limit}))


def scrape(url: str, format: str = "markdown") -> OlostepResult:
    if not url:
        return OlostepResult(ok=False, error="url is required")
    key = f"scrape:{url}:{format}"
    return _cached(key, lambda: _request("POST", "scrapes", {"url_to_scrape": url, "formats": [format]}))


def answers(question: str) -> OlostepResult:
    if not question:
        return OlostepResult(ok=False, error="question is required")
    key = f"answers:{question}"
    return _cached(key, lambda: _request("POST", "answers", {"question": question}))


def crawl(start_url: str, max_pages: int = 5, max_depth: int = 2) -> OlostepResult:
    if not start_url:
        return OlostepResult(ok=False, error="start_url is required")
    key = f"crawl:{start_url}:{max_pages}:{max_depth}"
    return _cached(key, lambda: _request("POST", "crawls", {"start_url": start_url, "max_pages": max_pages, "max_depth": max_depth}))
