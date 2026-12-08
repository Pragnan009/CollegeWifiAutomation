import time

from config import WIFI_NAME, CHECK_INTERVAL
from wifi_manager import (
    get_current_wifi,
    is_college_wifi_connected,
    connect_to_college_wifi,
)
from portal import has_internet_access, login_portal


def handle_college_wifi():
    print("[+] College Wi-Fi detected.")

    if has_internet_access():
        print("[+] Internet is already available. No login needed.")
        return

    print("[*] No internet detected; attempting portal login.")
    login_portal()


def main():
    print("College Wi-Fi Auto Login started.")
    print("Watching for:", WIFI_NAME)
    print("Press Ctrl+C to stop.")

    was_connected = False

    while True:
        current = get_current_wifi()
        connected = current == WIFI_NAME

        if connected and not was_connected:
            handle_college_wifi()

        elif not connected and was_connected:
            print("[-] College Wi-Fi disconnected.")

        elif not connected and current != WIFI_NAME:
            # Try connecting only when Windows sees a saved profile/network.
            # This is useful when the monitor is already running on campus.
            pass

        was_connected = connected
        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[+] Monitor stopped.")
