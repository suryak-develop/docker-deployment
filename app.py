from flask import Flask, jsonify, render_template_string
import os
import socket
from datetime import datetime

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
  <title>Dockerized App</title>
  <style>
    body { font-family: Arial, sans-serif; background: #0f1117; color: #eee; display: flex;
           justify-content: center; align-items: center; height: 100vh; margin: 0; }
    .card { background: #1a1a2e; padding: 40px 60px; border-radius: 12px;
            border-left: 5px solid #1a56a0; text-align: center; }
    h1 { color: #1a56a0; margin-bottom: 10px; }
    .badge { background: #1a56a0; color: white; padding: 4px 14px;
             border-radius: 20px; font-size: 13px; display: inline-block; margin: 6px; }
    .info { color: #aaa; font-size: 14px; margin-top: 20px; }
  </style>
</head>
<body>
  <div class="card">
    <h1>🐳 Dockerized App</h1>
    <p>Running inside a Docker container on AWS EC2</p>
    <div>
      <span class="badge">Docker</span>
      <span class="badge">Flask</span>
      <span class="badge">AWS EC2</span>
    </div>
    <div class="info">
      <p>Container Host: {{ hostname }}</p>
      <p>Time: {{ time }}</p>
      <p>Developer: Surya K</p>
    </div>
  </div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML,
        hostname=socket.gethostname(),
        time=datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")
    )

@app.route("/api/status")
def status():
    return jsonify({
        "status": "running",
        "container_id": socket.gethostname(),
        "environment": os.environ.get("APP_ENV", "production"),
        "timestamp": datetime.utcnow().isoformat()
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
