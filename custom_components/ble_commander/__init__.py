"""The BLE Commander integration."""

from __future__ import annotations

import logging

from bleak import BleakClient
from homeassistant.components import bluetooth
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, ServiceCall
from homeassistant.exceptions import HomeAssistantError

from .const import DOMAIN

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up BLE Commander from a config entry."""

    async def handle_send_command(call: ServiceCall) -> None:
        """Handle the service/action call to send a BLE command."""
        mac = call.data["mac_address"].upper()
        char_uuid = call.data["characteristic_uuid"]
        hex_val = call.data["value"]

        try:
            payload = bytearray.fromhex(hex_val)
        except ValueError as err:
            raise HomeAssistantError(
                f"Invalid hex payload '{hex_val}': {err}"
            ) from err

        ble_device = bluetooth.async_ble_device_from_address(
            hass, mac, connectable=True
        )

        if not ble_device:
            diagnostics = bluetooth.async_address_reachability_diagnostics(hass, mac)
            raise HomeAssistantError(
                f"BLE Device {mac} is not reachable by your Bluetooth proxy network. "
                f"System Diagnostics: {diagnostics}"
            )

        _LOGGER.info(
            "Connecting to %s via active Bluetooth proxy network...", mac
        )

        try:
            async with BleakClient(ble_device) as client:
                _LOGGER.info(
                    "Connected successfully. Writing payload to characteristic: %s",
                    char_uuid,
                )
                await client.write_gatt_char(char_uuid, payload)
                _LOGGER.info("Command successfully sent to %s", mac)
        except Exception as err:
            raise HomeAssistantError(
                f"Failed to communicate with BLE device {mac}: {err}"
            ) from err

    hass.services.async_register(DOMAIN, "send_command", handle_send_command)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload a config entry."""
    hass.services.async_remove(DOMAIN, "send_command")
    return True
