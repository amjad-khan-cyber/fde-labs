# Lab 03: Local LLM Web App

This lab is a small website on your laptop. You pick a server, pick a model, and chat in the browser. Right now it talks to Ollama on this laptop. Later you can add more servers (for example a home or office machine over Tailscale) by editing `servers.json`.

## How to run it

```powershell
cd C:\Users\Amjad\fde-labs\lab03-llm-web-app
.\.venv\Scripts\python.exe app.py
```

Then open http://127.0.0.1:5000 in your browser. Ollama must already be running. When you are done, press Ctrl+C in the PowerShell window to stop the app.

## What each file does

- `app.py` — the Python program that serves the web page and talks to Ollama.
- `templates/index.html` — the page you see in the browser, including the chat box.
- `servers.json` — the list of servers the app can use. To add another later, add an object such as `{"name": "Home lab", "url": "http://100.x.x.x:11434", "engine": "ollama"}` (use the other computer's Tailscale IP or hostname).
- `.venv` — a private Python setup just for this lab, with Flask and requests.
