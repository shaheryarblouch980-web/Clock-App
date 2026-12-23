import time

from flask import Flask, jsonify, render_template_string, request

app = Flask(__name__)

PAGE = """
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Live Digital Clock</title>
<style>
  * { box-sizing: border-box; }
  body { margin: 0; min-height: 100vh; display: flex; flex-direction: column;
         align-items: center; justify-content: center; padding: 16px;
         background: #1e3a8a; color: #fff; text-align: center;
         font-family: "Trebuchet MS", sans-serif; }
  #clock { font-size: clamp(2.5rem, 13vw, 7rem); font-weight: bold;
           font-variant-numeric: tabular-nums; background: #fff; color: #1e3a8a;
           padding: 16px 32px; border-radius: 16px; }
  #date { font-size: 1.3rem; }
  button { padding: 12px 24px; font-size: 1rem; cursor: pointer; color: #fff;
           background: transparent; border: 2px solid #fff; border-radius: 8px; }
  footer { margin-top: 32px; color: #bfdbfe; }
</style>
</head>
<body>
<h1>Live Digital Clock</h1>
<div id="clock">--:--:--</div>
<p id="date"></p>
<button id="format">Switch 12 / 24 hour</button>
<footer>Made by M.Shaheryar</footer>
<script>
let use12 = false;

async function update() {
  try {
    const res = await fetch("/time?twelve=" + (use12 ? 1 : 0));
    const data = await res.json();
    document.getElementById("clock").textContent = data.time;
    document.getElementById("date").textContent = data.date;
  } catch (error) {
    document.getElementById("date").textContent =
      "Clock stopped. Run clock_app.py again.";
  }
}

document.getElementById("format").onclick = () => {
  use12 = !use12;
  update();
};

update();
setInterval(update, 1000);
</script>
</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(PAGE)


@app.route("/time")
def current_time():
    twelve = request.args.get("twelve") == "1"
    pattern = "%I:%M:%S %p" if twelve else "%H:%M:%S"
    return jsonify(time=time.strftime(pattern),
                   date=time.strftime("%A, %d %B %Y"))


if __name__ == "__main__":
    app.run(debug=True)