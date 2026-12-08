import getpass
import keyring

SERVICE_NAME = "CollegeWifiAutomation"


def save_credentials():
    username = input("College Wi-Fi username: ").strip()
    if not username:
        print("Username cannot be empty.")
        return

    password = getpass.getpass("College Wi-Fi password: ")
    if not password:
        print("Password cannot be empty.")
        return

    keyring.set_password(SERVICE_NAME, "saved_username", username)
    keyring.set_password(SERVICE_NAME, username, password)
    print("[+] Credentials saved in the Windows credential store.")


def get_credentials():
    username = keyring.get_password(SERVICE_NAME, "saved_username")
    if not username:
        return None, None
    password = keyring.get_password(SERVICE_NAME, username)
    return username, password


if __name__ == "__main__":
    save_credentials()
