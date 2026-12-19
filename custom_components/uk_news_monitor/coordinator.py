"""Data coordinator for RSS news feeds."""
from __future__ import annotations

import asyncio
import logging
import re
import xml.etree.ElementTree as ET
from datetime import timedelta
from html import unescape
from urllib.parse import urlparse

import aiohttp
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import DOMAIN, MAX_ARTICLES, REQUEST_TIMEOUT

_LOGGER = logging.getLogger(__name__)
_TAG_RE = re.compile(r"<[^>]+>")
_IMAGE_RE = re.compile(r'<img[^>]+src="([^"]+)"', re.IGNORECASE)


def _local_name(tag: str) -> str:
    """Return an XML local tag name without its namespace."""
    return tag.rsplit("}", 1)[-1].lower()


def _child_text(element: ET.Element, name: str) -> str:
    """Get text from a direct child."""
    for child in element:
        if _local_name(child.tag) == name:
            return "".join(child.itertext()).strip()
    return ""


def _child_raw_text(element: ET.Element, name: str) -> str:
    """Get raw text from a direct child, retaining embedded HTML."""
    for child in element:
        if _local_name(child.tag) == name:
            return child.text or ""
    return ""


def _clean_summary(value: str) -> str:
    """Convert RSS HTML description to readable text."""
    value = unescape(value or "")
    value = re.sub(r"<br\\s*/?>", " ", value, flags=re.IGNORECASE)
    value = _TAG_RE.sub(" ", value)
    return re.sub(r"\\s+", " ", value).strip()


def _extract_image(item: ET.Element, raw_description: str) -> str | None:
    """Extract an image URL from common RSS fields."""
    for child in item.iter():
        tag = _local_name(child.tag)
        if tag in {"thumbnail", "content"}:
            url = child.attrib.get("url")
            if url and url.startswith(("https://", "http://")):
                return url
        if tag == "enclosure":
            url = child.attrib.get("url")
            if url and child.attrib.get("type", "").startswith("image/"):
                if url.startswith(("https://", "http://")):
                    return url
    match = _IMAGE_RE.search(raw_description)
    if match:
        url = unescape(match.group(1))
        if url.startswith(("https://", "http://")):
            return url
    return None


def _parse_feed(xml_text: str, feed_key: str, feed: dict) -> list[dict]:
    """Parse RSS XML into article dictionaries."""
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError as err:
        raise UpdateFailed(f"Invalid RSS XML from {feed['name']}") from err

    articles = []
    for item in root.iter():
        if _local_name(item.tag) != "item":
            continue
        title = _child_text(item, "title")
        link = _child_text(item, "link")
        description = _child_text(item, "description")
        raw_description = _child_raw_text(item, "description")
        if not title or not link or urlparse(link).scheme not in {"http", "https"}:
            continue
        articles.append({
            "id": _child_text(item, "guid") or link,
            "title": title,
            "summary": _clean_summary(description),
            "link": link,
            "published": _child_text(item, "pubdate"),
            "image": _extract_image(item, raw_description),
            "source": feed["source"],
            "feed": feed_key,
            "feed_name": feed["name"],
        })
        if len(articles) >= MAX_ARTICLES:
            break
    return articles


class UKNewsCoordinator(DataUpdateCoordinator):
    """Fetch and parse the configured RSS feeds."""

    def __init__(self, hass, interval: timedelta, feeds: dict) -> None:
        self.session = async_get_clientsession(hass)
        self.feeds = feeds
        super().__init__(hass, _LOGGER, name=DOMAIN, update_interval=interval)

    async def _fetch_feed(self, key: str, feed: dict) -> dict:
        """Fetch one feed without blocking other feeds on failure."""
        timeout = aiohttp.ClientTimeout(total=REQUEST_TIMEOUT)
        try:
            async with self.session.get(
                feed["url"],
                timeout=timeout,
                headers={"User-Agent": "HomeAssistant-UK-News-Monitor/0.2.0"},
            ) as response:
                response.raise_for_status()
                body = await response.text()
            return {
                "articles": _parse_feed(body, key, feed),
                "error": None,
                "url": feed["url"],
            }
        except (aiohttp.ClientError, asyncio.TimeoutError, UpdateFailed) as err:
            _LOGGER.warning("Unable to update %s: %s", feed["name"], err)
            return {"articles": [], "error": str(err), "url": feed["url"]}

    async def _async_update_data(self) -> dict:
        """Update all configured RSS feeds."""
        results = await asyncio.gather(
            *(self._fetch_feed(key, feed) for key, feed in self.feeds.items())
        )
        data = {}
        for key, result in zip(self.feeds, results):
            previous = (self.data or {}).get(key, {})
            if result["error"] and previous.get("articles"):
                result["articles"] = previous["articles"]
            result["last_error"] = result["error"]
            data[key] = result

        if all(data[key]["error"] for key in data) and not any(
            (self.data or {}).get(key, {}).get("articles") for key in data
        ):
            raise UpdateFailed("All configured news feeds are currently unavailable")
        return data
