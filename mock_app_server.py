"""
mock_app_server.py
--------------------
Stands in for the Blynk cloud. Receives button-press events from the "mobile
app" (web_remote.py) using a fake Auth Token, then forwards the command to
the simulated device (device.py) over HTTP — mirroring how Blynk relays
widget events from your phone to your hardware over the internet.
"""

from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

AUTH_TOKEN = "DEMO_BLYNK_AUTH_TOKEN"
DEVICE_URL = "http://localhost:5011/set"


@app.route("/v1/<token>/update/V0", methods=["POST"])
def update_v0(token):
    if token != AUTH_TOKEN:
        return jsonify({"error": "invalid auth token"}), 401

    payload = request.get_json(force=True)
    value = payload.get("value")

    try:
        resp = requests.post(DEVICE_URL, json={"value": bool(value)}, timeout=5)
        return jsonify({"forwarded": True, "device_response": resp.json()})
    except requests.exceptions.ConnectionError:
        return jsonify({"forwarded": False, "error": "device unreachable"}), 502


@app.route("/v1/<token>/get/V0", methods=["GET"])
def get_v0(token):
    if token != AUTH_TOKEN:
        return jsonify({"error": "invalid auth token"}), 401
    try:
        resp = requests.get("http://localhost:5011/status", timeout=5)
        return jsonify(resp.json())
    except requests.exceptions.ConnectionError:
        return jsonify({"error": "device unreachable"}), 502


if __name__ == "__main__":
    print("Mock Blynk-like cloud server running on http://localhost:5010")
    app.run(port=5010, debug=False)
