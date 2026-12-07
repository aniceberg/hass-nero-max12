"""Tests for removing stale devices from the device registry."""

from __future__ import annotations

from homeassistant.core import HomeAssistant
from homeassistant.helpers import device_registry as dr
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.nero_max_12 import async_remove_config_entry_device
from custom_components.nero_max_12.const import CONF_AMP_TYPE, CONF_PORT, DOMAIN


async def test_remove_stale_device_allowed_active_device_blocked(
    hass: HomeAssistant,
) -> None:
    """A device for an old port can be removed; the current amp cannot."""
    entry = MockConfigEntry(
        domain=DOMAIN,
        data={
            CONF_AMP_TYPE: 'osd_nero_max12',
            CONF_PORT: 'socket://192.168.0.51:8080',
        },
    )
    entry.add_to_hass(hass)
    registry = dr.async_get(hass)

    active = registry.async_get_or_create(
        config_entry_id=entry.entry_id,
        identifiers={(DOMAIN, 'osd_nero_max12_socket:__192.168.0.51:8080')},
    )
    stale = registry.async_get_or_create(
        config_entry_id=entry.entry_id,
        identifiers={(DOMAIN, 'osd_nero_max12_socket:__192.168.0.49:8080')},
    )

    assert await async_remove_config_entry_device(hass, entry, stale) is True
    assert await async_remove_config_entry_device(hass, entry, active) is False
