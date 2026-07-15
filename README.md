# BLE Commander

Home Assistant custom integration that writes hex payloads to any BLE GATT characteristic via a **Send BLE Command** action. Connections are routed through Home Assistant's Bluetooth proxy network (for example ESPHome Bluetooth proxies), so the target device does not need to be in range of the Home Assistant host directly.

## Features

- Write arbitrary hex data to any BLE characteristic
- Automatic proxy selection (strongest signal wins)
- Useful diagnostics when a device is unreachable
- UI setup via config flow — no YAML required

## Requirements

- Home Assistant **2024.1.0** or newer
- The [Bluetooth](https://www.home-assistant.io/integrations/bluetooth/) integration enabled
- At least one Bluetooth proxy that can see your target device

## Installation (HACS)

1. Open **HACS** → **Integrations** → **⋮** → **Custom repositories**.
2. Add this repository URL and select category **Integration**.
3. Search for **BLE Commander**, download it, and restart Home Assistant.
4. Go to **Settings** → **Devices & services** → **Add integration** → **BLE Commander**.

## Manual installation

Copy the `custom_components/ble_commander` folder into your Home Assistant `config/custom_components/` directory, then restart Home Assistant and add the integration from the UI.

## Usage

After setup, use the **BLE Commander: Send BLE Command** action in automations or scripts:

| Field | Description | Example |
| --- | --- | --- |
| MAC address | Target device address | `AA:BB:CC:DD:EE:FF` |
| Service UUID | GATT service UUID | `0000180f-0000-1000-8000-00805f9b34fb` |
| Characteristic UUID | GATT characteristic to write | `00002a19-0000-1000-8000-00805f9b34fb` |
| Value (hex) | Payload as a hex string (no spaces) | `01abff` |

### Automation example

```yaml
action: ble_commander.send_command
data:
  mac_address: "AA:BB:CC:DD:EE:FF"
  service_uuid: "0000180f-0000-1000-8000-00805f9b34fb"
  characteristic_uuid: "00002a19-0000-1000-8000-00805f9b34fb"
  value: "01"
```

## Troubleshooting

If the action fails with a reachability error, check that:

- The device MAC address is correct
- A Bluetooth proxy can see the device (verify in **Settings** → **Devices & services** → **Bluetooth**)
- The characteristic supports write operations

## Development

Repository layout:

```
custom_components/ble_commander/
├── __init__.py
├── config_flow.py
├── const.py
├── manifest.json
├── services.yaml
└── translations/
    └── en.json
hacs.json
README.md
```
