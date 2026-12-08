# College Wi-Fi Auto Login

This version uses the payload structure from your friend's sample:
`dst`, `popup`, `username`, and `password`.

## Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Save your credentials securely

Run this once:

```bash
python credentials.py
```

Your username and password are saved through Python `keyring` (Windows
Credential Manager on a typical Windows installation). Do not paste your
password into source code or send it in chat.

## Test Wi-Fi detection

```bash
python wifi_manager.py
```

## Run the monitor

```bash
python main.py
```

It watches for `ISM-Campus-Wi-Fi`, and when it detects a new connection it
checks whether internet access already works. If not, it attempts the POST
request using the field names from your friend's code.

## Important limitations

- This is based on the sample payload, not a verified inspection of the live
  IIT ISM portal. The portal may require a different endpoint, hidden form
  fields, CSRF tokens, cookies, or JavaScript-generated values.
- A successful HTTP response does not itself prove that the login succeeded.
  The script checks internet access afterward.
- You are currently away from campus, so the portal login cannot be tested
  from home. Test only on your authorized college network.
- The script does not continuously retry a failed login on every loop; it
  attempts when it detects a new connection. Reconnect to the Wi-Fi to trigger
  another attempt, or restart the monitor.
- Windows must already have the `ISM-Campus-Wi-Fi` profile saved. The monitor
  does not force-connect to a network while at home.
