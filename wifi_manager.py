import subprocess
import time

from config import WIFI_NAME, CONNECT_WAIT


def get_current_wifi():
    try:
        result = subprocess.check_output(
            ["netsh", "wlan", "show", "interfaces"],
            encoding="utf-8",
            errors="replace",
            stderr=subprocess.DEVNULL,
        )
        for line in result.splitlines():
            line = line.strip()
            if line.startswith("SSID") and not line.startswith("BSSID"):
                return line.split(":", 1)[1].strip() or None
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None
    return None


def is_college_wifi_connected():
    return get_current_wifi() == WIFI_NAME


def connect_to_college_wifi():
    print(f"[*] Asking Windows to connect to {WIFI_NAME}...")
    try:
        result = subprocess.run(
            ["netsh", "wlan", "connect", f"name={WIFI_NAME}"],
            capture_output=True,
            text=True,
            timeout=15,
        )
        if result.stdout.strip():
            print(result.stdout.strip())
        if result.stderr.strip():
            print(result.stderr.strip())
    except (subprocess.SubprocessError, FileNotFoundError) as error:
        print("[!] Wi-Fi connection command failed:", error)
        return False

    deadline = time.time() + CONNECT_WAIT
    while time.time() < deadline:
        if is_college_wifi_connected():
            print("[+] Connected to college Wi-Fi.")
            return True
        time.sleep(1)

    print("[!] Could not connect. Check that the saved Windows Wi-Fi profile exists.")
    return False
