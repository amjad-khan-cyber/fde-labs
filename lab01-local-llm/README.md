# Lab 01: Chat with a Local LLM

This lab is a small Python program that talks to a language model running on your laptop through Ollama. Nothing leaves your machine. The app keeps a conversation history, so you can ask follow-up questions.

The default model is `qwen2.5:3b` because it answers quickly on this laptop. `inkling-2-mini` also works, but it is much slower.

## How to run it

1. Open PowerShell.
2. Go to this folder:

```powershell
cd C:\Users\Amjad\fde-labs\lab01-local-llm
```

3. Turn on the virtual environment (a private Python setup just for this lab):

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks that command because of the execution policy, skip activation and run the script with the venv's Python instead:

```powershell
.\.venv\Scripts\python.exe chat.py
```

4. If activation worked, start the chat with:

```powershell
python chat.py
```

5. Type a question, press Enter, and read the reply. Type `quit` when you are done.

Ollama must already be running. If you see a friendly error about not reaching Ollama, open another PowerShell window and run `ollama serve`, then try again.

## Next exercises

Try these on your own. They are small changes in `chat.py`.

1. **Change the personality.** Find the system prompt (`You are a helpful IT assistant`) and change it to something like `You are a friendly IAM helpdesk assistant who explains Active Directory and Entra ID in plain English.` Run the chat again and notice how the answers change.

2. **Swap the model.** At the top of `chat.py`, change `MODEL = "qwen2.5:3b"` to `MODEL = "qwen2.5:7b"` or `MODEL = "inkling-2-mini"`. The 7B model is a bit smarter and slower. Inkling is much slower on this laptop.

3. **Time the reply, then save the chat.** Use Python's `time` module to print how many seconds the model took. Then, when you type `quit`, write the `messages` list to a text file such as `chat-log.txt` so you can review the conversation later.
