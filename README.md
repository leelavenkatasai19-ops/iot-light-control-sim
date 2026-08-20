# IoT Light Control via Mobile App — Software Simulation

A pure-software recreation of the Blynk-based ESP8266 light/relay controller.
Instead of a real relay, LED, and the Blynk mobile app, this project uses:

- `device.py` — simulates the ESP8266 "firmware": holds the current
  relay/LED state in memory and exposes it over a small HTTP API, exactly
  the way `BLYNK_WRITE(V0)` would flip a physical GPIO pin in the original
  code.
- `mock_app_server.py` — a Flask server that stands in for the Blynk cloud +
  mobile app: it forwards button presses to the device and lets you view
  current state, mirroring how the real Blynk app talks to hardware over the
  internet.
- `web_remote.py` — a tiny browser-based "mobile app" (a single HTML page
  with an ON/OFF switch) so you can click a button in your browser exactly
  like tapping the Blynk app's Switch widget.

## Why simulate instead of using real hardware?
The original project's real logic is trivial state-toggling triggered
remotely — the interesting part is the *bidirectional remote-control
pipeline* (app -> cloud -> device -> confirmation back to app). This
simulation reproduces that full pipeline in software so you can test and
demo it without a relay, LED, breadboard, or Blynk account.

## Quick start
```bash
pip install -r requirements.txt

# Terminal 1: start the simulated device (the "ESP8266")
python device.py

# Terminal 2: start the mock Blynk-like server
python mock_app_server.py

# Terminal 3: open the web remote in your browser
python web_remote.py
# then visit http://localhost:5060
```

Click the switch in the browser — you'll see the device process log
`Relay ON` / `Relay OFF`, just like the real Serial Monitor output in the
original handbook project.

## Tests
```bash
python -m pytest tests/ -v
```

## Project structure
```
p02-iot-light-control/
├── device.py            # simulated ESP8266 device + relay state (port 5011)
├── mock_app_server.py   # Blynk-like cloud relay server (port 5010)
├── web_remote.py        # browser-based remote control UI (port 5060)
├── requirements.txt
└── tests/
    └── test_device.py
```

## Mapping back to the original hardware project
| Original (hardware)                  | This simulation                         |
|----------------------------------------|-------------------------------------------|
| ESP8266 NodeMCU running Blynk firmware | `device.py`                               |
| 5V Relay / LED                         | In-memory `relay_state` in `device.py`    |
| Blynk cloud                            | `mock_app_server.py`                      |
| Blynk mobile app Switch widget         | `web_remote.py` (browser page)            |
| `BLYNK_WRITE(V0)` handler              | `/set` endpoint in `device.py`            |
