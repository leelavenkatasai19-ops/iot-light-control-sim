"""
web_remote.py
--------------
A single-page browser "mobile app" that mimics the Blynk app's Switch
widget. Clicking the switch POSTs to the mock Blynk-like server, which
forwards the command to the simulated device.
"""

from flask import Flask, render_template_string

app = Flask(__name__)

AUTH_TOKEN = "DEMO_BLYNK_AUTH_TOKEN"

PAGE = f"""
<!DOCTYPE html>
<html>
<head>
  <title>Light Control Remote</title>
  <style>
    body {{ font-family: system-ui, sans-serif; background:#0f172a; color:#e2e8f0;
           display:flex; flex-direction:column; align-items:center; margin-top:80px; }}
    .switch {{ width:120px; height:60px; border-radius:30px; background:#334155;
              position:relative; cursor:pointer; transition:background .2s; }}
    .switch.on {{ background:#22c55e; }}
    .knob {{ width:52px; height:52px; border-radius:50%; background:white;
            position:absolute; top:4px; left:4px; transition:left .2s; }}
    .switch.on .knob {{ left:64px; }}
    #status {{ margin-top:20px; font-size:14px; color:#94a3b8; }}
  </style>
</head>
<body>
  <h2>Living Room Light</h2>
  <div class="switch" id="sw" onclick="toggle()"><div class="knob"></div></div>
  <div id="status">Loading state...</div>

  <script>
    const TOKEN = "{AUTH_TOKEN}";
    let isOn = false;

    async function refresh() {{
      const res = await fetch(`http://localhost:5010/v1/${{TOKEN}}/get/V0`);
      const data = await res.json();
      isOn = !!data.relay_on;
      render();
    }}

    async function toggle() {{
      isOn = !isOn;
      render();
      await fetch(`http://localhost:5010/v1/${{TOKEN}}/update/V0`, {{
        method: 'POST',
        headers: {{'Content-Type': 'application/json'}},
        body: JSON.stringify({{value: isOn}})
      }});
    }}

    function render() {{
      document.getElementById('sw').className = 'switch' + (isOn ? ' on' : '');
      document.getElementById('status').innerText = isOn ? 'Light is ON' : 'Light is OFF';
    }}

    refresh();
    setInterval(refresh, 4000);
  </script>
</body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(PAGE)


if __name__ == "__main__":
    print("Web remote (mock mobile app) running on http://localhost:5060")
    app.run(port=5060, debug=False)
