import sys
import os
import threading
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import device as device_module


def run_server():
    device_module.app.run(port=5011, debug=False, use_reloader=False)


def test_relay_toggle_via_client():
    client = device_module.app.test_client()

    resp = client.post("/set", json={"value": True})
    assert resp.status_code == 200
    assert resp.get_json()["relay_on"] is True

    resp = client.get("/status")
    assert resp.get_json()["relay_on"] is True

    resp = client.post("/set", json={"value": False})
    assert resp.get_json()["relay_on"] is False


def test_initial_state_is_off():
    # Reset state for isolation
    device_module.state["relay_on"] = False
    client = device_module.app.test_client()
    resp = client.get("/status")
    assert resp.get_json()["relay_on"] is False
