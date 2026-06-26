from flask import Flask, request, jsonify
from db import log
from ai import real_ai

app = Flask(__name__)

@app.route("/")
def home():
    return "PRO+ AI Edition Running 🚀"

@app.route("/api/generate", methods=["POST"])
def generate():
    data = request.json
    prompt = data.get("prompt", "")

    result = real_ai(prompt)
    return jsonify({"result": result})

@app.route("/api/logs")
def logs():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)