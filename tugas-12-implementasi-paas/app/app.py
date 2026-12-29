"""
Tugas 12 - Aplikasi Flask sederhana untuk dideploy ke platform PaaS.
"""

import os
import datetime
from flask import Flask, jsonify

app = Flask(__name__)

NAMA_KELOMPOK = "Kelompok 7"


@app.route("/")
def index():
    return f"{NAMA_KELOMPOK} - Waktu server: {datetime.datetime.now()}"
    return f"TODO: tampilkan info kelompok - {NAMA_KELOMPOK}"


@app.route("/health")
def health():
    return jsonify({"status": "ok", "timestamp": datetime.datetime.now().isoformat()})
    return jsonify({"status": "TODO"})


if __name__ == "__main__":
    # Platform PaaS umumnya menyediakan PORT lewat environment variable.
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
