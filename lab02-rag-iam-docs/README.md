# Lab 02: Ask Your IAM Docs (RAG)

RAG (retrieval-augmented generation) means the program first searches your local runbooks for the paragraphs that best match your question, then sends those paragraphs to the chat model so the answer comes from your docs instead of the model's memory.

## How to run it

```powershell
cd C:\Users\Amjad\fde-labs\lab02-rag-iam-docs
.\.venv\Scripts\python.exe rag_chat.py
```

Type `quit` when you are done. The first answer can take a few minutes while `qwen2.5:7b` loads. If Ollama is not running, start it with `ollama serve`.

If PowerShell lets you activate the virtual environment, you can run `.\.venv\Scripts\Activate.ps1` and then `python rag_chat.py` instead.

## Exercises

1. Add your own `.txt` file to the `docs` folder, run the app again, and ask a question that only your new file can answer.
2. Ask a question that is not in the docs (for example, about a VPN policy). The app should say it does not know, instead of making something up.
