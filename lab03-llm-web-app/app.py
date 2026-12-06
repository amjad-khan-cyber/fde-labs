# app.py
# Lab 03: a small web app that talks to one or more local LLM servers.
# After you start this file, open http://127.0.0.1:5000 in your browser.

import json
from pathlib import Path

import requests
from flask import Flask, jsonify, render_template, request

# Path(__file__).parent is the folder that contains this file.
ROOT = Path(__file__).parent
SERVERS_FILE = ROOT / "servers.json"

# Flask is the web framework. It serves the HTML page and the API routes.
app = Flask(__name__)


def load_servers():
    # json.load turns the JSON file into a Python list of dicts.
    with SERVERS_FILE.open(encoding="utf-8") as file:
        return json.load(file)


def find_server(name):
    # Look up one server by the name shown in the dropdown.
    for server in load_servers():
        if server["name"] == name:
            return server
    return None


def friendly_error(error):
    # ConnectionError means the app could not reach that server at all.
    if isinstance(error, requests.exceptions.ConnectionError):
        return "I couldn't reach that server. Is Ollama running? Try: ollama serve"
    return f"Something went wrong talking to the server: {error}"


@app.get("/")
def home():
    # render_template looks in the templates folder for index.html.
    return render_template("index.html")


@app.get("/api/servers")
def api_servers():
    return jsonify(load_servers())


@app.get("/api/models")
def api_models():
    # The browser sends the chosen server name as ?server=This laptop
    server = find_server(request.args.get("server", ""))
    if not server:
        return jsonify({"error": "I don't recognize that server name."}), 404
    try:
        response = requests.get(f"{server['url']}/api/tags", timeout=15)
        response.raise_for_status()
        # Ollama returns a list of models. We only need each model's name.
        names = [model["name"] for model in response.json().get("models", [])]
        return jsonify({"server": server["name"], "models": names})
    except requests.exceptions.RequestException as error:
        return jsonify({"error": friendly_error(error)}), 502


@app.post("/api/chat")
def api_chat():
    # The browser sends JSON with the server, model, and full chat history.
    data = request.get_json(silent=True) or {}
    server = find_server(data.get("server", ""))
    model = data.get("model", "")
    messages = data.get("messages", [])
    if not server:
        return jsonify({"error": "I don't recognize that server name."}), 404
    if not model:
        return jsonify({"error": "Please choose a model first."}), 400
    if not messages:
        return jsonify({"error": "Please type a message first."}), 400
    image = data.get("image", "")
    if image:
        # Ollama reads pictures from an "images" list on the newest user message.
        messages[-1] = {**messages[-1], "images": [image]}
    system = data.get("system", "").strip()
    if system:
        # A system message tells the model how to behave for this chat.
        messages = [{"role": "system", "content": system}] + messages
    try:
        response = requests.post(
            f"{server['url']}/api/chat",
            json={"model": model, "messages": messages, "stream": False},
            timeout=600,
        )
        response.raise_for_status()
        reply = response.json().get("message", {}).get("content", "")
        return jsonify({
            "reply": reply,
            "server": server["name"],
            "model": model,
        })
    except requests.exceptions.RequestException as error:
        return jsonify({"error": friendly_error(error)}), 502


if __name__ == "__main__":
    # 127.0.0.1 means only this laptop can open the app, not other devices.
    app.run(host="127.0.0.1", port=5000, debug=False)
