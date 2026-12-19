"""Config flow for UK News Monitor."""
from __future__ import annotations

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.core import callback

from .const import (
    CONF_LOCAL_FEED_NAME,
    CONF_LOCAL_FEED_URL,
    CONF_SCAN_INTERVAL,
    DEFAULT_LOCAL_FEED_NAME,
    DEFAULT_LOCAL_FEED_URL,
    DEFAULT_SCAN_INTERVAL,
    DOMAIN,
    MAX_SCAN_INTERVAL,
    MIN_SCAN_INTERVAL,
)


class UKNewsConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for UK News Monitor."""

    VERSION = 1

    async def async_step_user(self, user_input=None):
        """Set up the integration and choose a local RSS feed."""
        if self._async_current_entries():
            return self.async_abort(reason="already_configured")
        if user_input is not None:
            return self.async_create_entry(
                title="UK News Monitor",
                data={
                    CONF_LOCAL_FEED_NAME: user_input[CONF_LOCAL_FEED_NAME].strip(),
                    CONF_LOCAL_FEED_URL: user_input[CONF_LOCAL_FEED_URL].strip(),
                },
            )
        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema({
                vol.Required(
                    CONF_LOCAL_FEED_NAME, default=DEFAULT_LOCAL_FEED_NAME
                ): str,
                vol.Required(
                    CONF_LOCAL_FEED_URL, default=DEFAULT_LOCAL_FEED_URL
                ): vol.All(str, vol.Match(r"^https?://\\S+$")),
            }),
        )

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        """Get the options flow."""
        return UKNewsOptionsFlow()


class UKNewsOptionsFlow(config_entries.OptionsFlow):
    """Configure polling interval and local news feed."""

    async def async_step_init(self, user_input=None):
        """Manage options."""
        if user_input is not None:
            return self.async_create_entry(
                title="",
                data={
                    CONF_SCAN_INTERVAL: user_input[CONF_SCAN_INTERVAL],
                    CONF_LOCAL_FEED_NAME: user_input[CONF_LOCAL_FEED_NAME].strip(),
                    CONF_LOCAL_FEED_URL: user_input[CONF_LOCAL_FEED_URL].strip(),
                },
            )

        current_interval = self.config_entry.options.get(
            CONF_SCAN_INTERVAL, DEFAULT_SCAN_INTERVAL
        )
        current_name = self.config_entry.options.get(
            CONF_LOCAL_FEED_NAME,
            self.config_entry.data.get(CONF_LOCAL_FEED_NAME, DEFAULT_LOCAL_FEED_NAME),
        )
        current_url = self.config_entry.options.get(
            CONF_LOCAL_FEED_URL,
            self.config_entry.data.get(CONF_LOCAL_FEED_URL, DEFAULT_LOCAL_FEED_URL),
        )
        return self.async_show_form(
            step_id="init",
            data_schema=vol.Schema({
                vol.Required(
                    CONF_SCAN_INTERVAL, default=current_interval
                ): vol.All(
                    vol.Coerce(int),
                    vol.Range(min=MIN_SCAN_INTERVAL, max=MAX_SCAN_INTERVAL),
                ),
                vol.Required(CONF_LOCAL_FEED_NAME, default=current_name): str,
                vol.Required(
                    CONF_LOCAL_FEED_URL, default=current_url
                ): vol.All(str, vol.Match(r"^https?://\\S+$")),
            }),
        )
