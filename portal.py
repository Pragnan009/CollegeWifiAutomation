import requests

from config import (
    LOGIN_URL,
    DESTINATION_URL,
    POPUP_VALUE,
)
from credentials import get_credentials

SESSION = requests.Session()
SESSION.headers.update({
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 Chrome/120 Safari/537.36"
    ),
    "Referer": LOGIN_URL,
})


def has_internet_access():
    """Return True only if a plain connectivity check is not redirected."""
    try:
        response = SESSION.get(
            "http://www.msftconnecttest.com/connecttest.txt",
            timeout=8,
            allow_redirects=False,
        )
        return (
            response.status_code == 200
            and "Microsoft Connect Test" in response.text
        )
    except requests.RequestException:
        return False


def inspect_login_page():
    """Fetch the login page and print a short diagnostic; no credentials sent."""
    try:
        response = SESSION.get(LOGIN_URL, timeout=10, allow_redirects=True)
        print("[+] Portal HTTP status:", response.status_code)
        print("[+] Portal final URL:", response.url)
        print("[+] Response content type:", response.headers.get("Content-Type"))
        return response
    except requests.RequestException as error:
        print("[!] Could not reach login portal:", error)
        return None


def login_portal():
    """
    Submit the field names and values used in your friend's sample.
    This is a best-effort implementation: the campus portal may require
    additional hidden fields, cookies, CSRF tokens, or a different endpoint.
    """
    username, password = get_credentials()
    if not username or not password:
        print("[!] No saved credentials. Run: python credentials.py")
        return False

    # Load the login page first so the session can receive any portal cookies.
    page = inspect_login_page()
    if page is None:
        return False

    payload = {
        "dst": DESTINATION_URL,
        "popup": POPUP_VALUE,
        "username": username,
        "password": password,
    }

    try:
        print("[*] Submitting the login request using the sample form fields...")
        response = SESSION.post(
            LOGIN_URL,
            data=payload,
            timeout=15,
            allow_redirects=True,
        )
        print("[+] Login response HTTP status:", response.status_code)
        print("[+] Login response URL:", response.url)

        # HTTP 200 alone does not prove authentication succeeded.
        if has_internet_access():
            print("[+] Internet check passed. Login appears successful.")
            return True

        print("[!] Internet check did not pass. Login is not confirmed.")
        print("[!] The portal may require different fields or an additional token.")
        return False

    except requests.RequestException as error:
        print("[!] Login request failed:", error)
        return False
