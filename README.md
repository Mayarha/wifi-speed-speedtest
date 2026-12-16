# Wi-Fi Speedtest CLI (Windows)

A lightweight Python script that detects your currently connected Windows Wi-Fi network (SSID) and measures your internet download and upload speeds using `speedtest-cli`.

## Features
- Automatically fetches the active Wi-Fi SSID via Windows `netsh`.
- Finds the optimal Speedtest server based on ping.
- Measures and displays download and upload speeds in Mbps.

## Prerequisites
- **OS:** Windows 10 or Windows 11
- **Python:** Python 3.7+
- **Windows Location Services:** On Windows 11 (24H2+), Location Services must be enabled for desktop apps to read the Wi-Fi SSID.

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com
   cd win-wifi-speedtest
   ```

2. Install the required dependency:
   ```bash
   pip install speedtest-cli
   ```
   *(Note: Ensure you install `speedtest-cli`, not `speedtest`.)*

## Usage

Run the script from your terminal or command prompt:

```bash
python speedtest_wifi.py
```

### Example Output
```text
Connected Wi-Fi: HomeNetwork_5G
Download Speed: 145.32 Mbps
Upload Speed: 52.18 Mbps
```

## Troubleshooting
- **Returns `"Not connected to Wi-Fi"` while connected:** Go to **Windows Settings > Privacy & security > Location** and turn **On** both *Location services* and *Let desktop apps access your location*.
- **`AttributeError` when running:** You likely installed the wrong package. Run `pip uninstall speedtest` followed by `pip install speedtest-cli`.
