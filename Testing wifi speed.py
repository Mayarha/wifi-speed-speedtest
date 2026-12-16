import subprocess
import speedtest


def get_windows_wifi():
    try:
        output = subprocess.check_output(
            ["netsh", "wlan", "show", "interfaces"],
            text=True,
            encoding="utf-8",
            errors="ignore",
        )
        for line in output.splitlines():
            line = line.strip()
            if line.startswith("SSID") and not line.startswith("BSSID"):
                return line.split(":", 1)[1].strip()
    except Exception:
        pass
    return "Not connected to Wi-Fi"


ssid = get_windows_wifi()
print(f"Connected Wi-Fi: {ssid}")

wifi = speedtest.Speedtest()
wifi.get_best_server()
download_speed = wifi.download()
upload_speed = wifi.upload()

print(f"Download Speed: {download_speed / 1_000_000:.2f} Mbps")
print(f"Upload Speed: {upload_speed / 1_000_000:.2f} Mbps")
