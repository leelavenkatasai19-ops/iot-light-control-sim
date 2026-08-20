"""
device.py
----------
Software stand-in for the ESP8266 + relay/LED in the original project.

Equivalent to the real firmware's BLYNK_WRITE(V0) handler: exposes an HTTP
endpoint that flips an in-memory relay state, and prints to console exactly
like `Serial.println(value ? "Relay ON" : "Relay OFF");` in the handbook.
"""

from flask import Flask, request, jsonify
import time

app = Flask(__name__)

state = {
    "relay_on": False,
    "last_changed": time.time(),
}


@app.route("/set", methods=["POST"])
def set_relay():
    """Equivalent of BLYNK_WRITE(V0) { digitalWrite(RELAY_PIN, value); }"""
    payload = request.get_json(force=True)
    value = bool(payload.get("value"))

    state["relay_on"] = value
    state["last_changed"] = time.time()

    print("Relay ON" if value else "Relay OFF")
    return jsonify({"relay_on": state["relay_on"]})


@app.route("/status", methods=["GET"])
def status():
    return jsonify(state)


if __name__ == "__main__":
    print("Simulated ESP8266 device running on http://localhost:5011")
    print("Waiting for commands from the mock Blynk server...")
    app.run(port=5011, debug=False)
