"""The OmniRoute integration."""

from homeassistant.const import Platform
from homeassistant.core import HomeAssistant

from .coordinator import OmniRouteConfigEntry, OmniRouteDataUpdateCoordinator

PLATFORMS = [Platform.AI_TASK, Platform.CONVERSATION]


async def async_setup_entry(hass: HomeAssistant, entry: OmniRouteConfigEntry) -> bool:
    """Set up OmniRoute from a config entry."""
    coordinator = OmniRouteDataUpdateCoordinator(hass, entry)
    await coordinator.async_config_entry_first_refresh()
    entry.runtime_data = coordinator

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    entry.async_on_unload(entry.add_update_listener(_async_update_listener))

    return True


async def _async_update_listener(
    hass: HomeAssistant, entry: OmniRouteConfigEntry
) -> None:
    """Handle update."""
    await hass.config_entries.async_reload(entry.entry_id)


async def async_unload_entry(hass: HomeAssistant, entry: OmniRouteConfigEntry) -> bool:
    """Unload OmniRoute."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
