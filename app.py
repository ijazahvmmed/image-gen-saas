from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

API_KEY = "infip-a2cf8547"
URL = "https://api.infip.pro/v1/images/generations"

# Available models
MODELS = [
    {"id": "img3", "name": "Imagen 3"},
    {"id": "img4", "name": "Imagen 4"},
    {"id": "qwen", "name": "Qwen"},
    {"id": "uncen", "name": "Uncensored"}
]

@app.route("/")
def index():
    return render_template("index.html", models=MODELS)

@app.route("/generate", methods=["POST"])
def generate():
    data = request.json
    model = data.get("model")
    prompt = data.get("prompt")

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": model,
        "prompt": prompt,
        "n": 1,
        "size": "1024x1024"
    }

    response = requests.post(URL, headers=headers, json=payload)

    if response.status_code == 200:
        return jsonify(response.json())
    else:
        return jsonify({"error": response.text}), response.status_code

if __name__ == "__main__":
    app.run(debug=True)
