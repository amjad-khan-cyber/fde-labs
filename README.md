# Local LLM Labs — Forward Deployed Engineering Journey

I work in IAM, Active Directory, and Entra ID, and I am teaching myself to build and deploy local AI tools on the path toward forward deployed engineering (FDE). These labs run entirely on my laptop with [Ollama](https://ollama.com). Prompts and documents stay on the machine; nothing is sent to a cloud API.

## Labs

| Lab | What it does |
| --- | --- |
| [01 — CLI chat](lab01-local-llm) | A small Python command-line chat against a local Ollama model, with a system prompt and conversation history so follow-up questions work. |
| [02 — RAG over IAM runbooks](lab02-rag-iam-docs) | Retrieval-augmented generation over short, fictional Northbridge Labs IAM runbooks. Documents are embedded with `nomic-embed-text`, ranked with cosine similarity written in plain Python (no vector database), and the answer cites the source files. |
| [03 — Local LLM web app](lab03-llm-web-app) | A Flask page that can talk to more than one server and model (configured in `servers.json`). It includes a system prompt box, a screenshot attach control (file picker or Ctrl+V paste, with an "Image attached" note), and replies that keep line breaks. |

Screenshot questions work end to end: paste or attach an image, pick the vision model `qwen2.5vl:3b`, and `app.py` passes the picture to Ollama. Tested Dec 5, 2026: given a cat photo with no description, the model answered that it was a kitten. Text-only models (`qwen2.5:3b` and `qwen2.5:7b`) cannot read images.

The Lab 02 runbooks are sample data for the lab, not real company policy.

## Tech stack

- Python 3 (developed on 3.14) and `requests`
- Flask for the Lab 03 web UI (plain HTML, CSS, and JavaScript; no frontend build step)
- Ollama as the local model server (`http://localhost:11434`)

## Hardware

The labs run on a laptop with an Intel Xeon W-10855M, 48 GB of RAM, and an NVIDIA Quadro T2000 (4 GB VRAM). The 3B and 7B Qwen models fit; larger models are slow or impractical on this GPU.

## Models used

| Model | Role |
| --- | --- |
| `qwen2.5:3b` | Faster everyday chat |
| `qwen2.5:7b` | Default chat model in Lab 01 and Lab 02 (better quality, slower first load) |
| `nomic-embed-text` | Embeddings for Lab 02 retrieval |
| `qwen2.5vl:3b` | Vision model that answers screenshot questions in Lab 03 |

## What I learned

- How to call a local LLM over HTTP, keep chat history, and change behavior with a system prompt.
- How RAG works in practice: embed the docs, embed the question, score with cosine similarity, and ground the answer in retrieved paragraphs with source citations.
- Small models will confidently invent acronyms. When I asked what FDE means, `qwen2.5:3b` guessed "Field Data Entry" and `qwen2.5:7b` guessed "Field Development Engineer." A clear system prompt (defining Forward Deployed Engineer) fixed it. That is why Lab 03 has a system prompt box.
- A first reply can take several minutes while a model loads into memory; later turns are faster.
- Building a thin UI over more than one server and model is the start of a useful local toolkit, not a finished product.

## Quick start

1. Install [Ollama](https://ollama.com) and make sure it is running (`ollama serve` if needed).
2. Pull the models you want to try:

```powershell
ollama pull qwen2.5:3b
ollama pull qwen2.5:7b
ollama pull nomic-embed-text
ollama pull qwen2.5vl:3b
```

3. Create a virtual environment in the lab folder and install its dependencies. Example for Lab 03:

```powershell
cd lab03-llm-web-app
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Then open http://127.0.0.1:5000 (the app listens on localhost only).

Lab 01: `cd lab01-local-llm` and run `.\.venv\Scripts\python.exe chat.py` after installing from that folder's `requirements.txt`.

Lab 02: `cd lab02-rag-iam-docs` and run `.\.venv\Scripts\python.exe rag_chat.py`. The first answer can be slow while `qwen2.5:7b` loads.

## Roadmap

- Streaming replies instead of waiting for the full response
- A remote GPU server (for example over Tailscale) so this UI can use a stronger machine
- A second engine option, such as llama.cpp, alongside Ollama
- A comparison with Copilot in an enterprise setting: what stays local, what does not, and when each is a better fit
