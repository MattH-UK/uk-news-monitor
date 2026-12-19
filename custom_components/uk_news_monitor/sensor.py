"""Sensors for UK News Monitor."""
from __future__ import annotations

from homeassistant.components.sensor import SensorEntity
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .coordinator import UKNewsCoordinator


async def async_setup_entry(hass, entry, async_add_entities):
    """Set up news feed sensors."""
    coordinator: UKNewsCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities(
        UKNewsFeedSensor(coordinator, key, feed)
        for key, feed in coordinator.feeds.items()
    )


class UKNewsFeedSensor(CoordinatorEntity, SensorEntity):
    """Expose one RSS feed as a sensor with article attributes."""

    _attr_icon = "mdi:newspaper-variant-multiple"

    def __init__(self, coordinator, key: str, feed: dict) -> None:
        super().__init__(coordinator)
        self.feed_key = key
        self.feed = feed
        self._attr_unique_id = f"{key}_headlines"
        self._attr_name = f"{feed['name']} Headlines"
        self._attr_suggested_object_id = f"uk_news_monitor_{key}_headlines"

    @property
    def native_value(self):
        """Return number of available articles."""
        return len(self.coordinator.data.get(self.feed_key, {}).get("articles", []))

    @property
    def extra_state_attributes(self):
        """Expose articles, feed details and health."""
        result = self.coordinator.data.get(self.feed_key, {})
        return {
            "articles": result.get("articles", []),
            "feed_name": self.feed["name"],
            "feed_url": result.get("url", self.feed["url"]),
            "last_error": result.get("last_error"),
            "article_count": len(result.get("articles", [])),
        }

    @property
    def device_info(self):
        """Group feed sensors under one device."""
        return {
            "identifiers": {(DOMAIN, "news_feeds")},
            "name": "UK News Monitor",
            "manufacturer": "RSS news feeds",
            "model": "RSS news feeds",
        }
