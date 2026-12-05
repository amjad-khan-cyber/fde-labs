# chat.py
# A tiny command-line chat app that talks to a local LLM running in Ollama.
# This is Lab 01 for your forward deployed engineering path.

# import brings in a library. requests lets us send HTTP requests from Python.
import requests

# A variable stores a value you can reuse. Change this to try a different model later.
MODEL = "qwen2.5:7b"

# This is the address of Ollama's local chat API on your laptop.
URL = "http://localhost:11434/api/chat"

# A list is an ordered collection. We store every message here so the model
# remembers earlier questions in this session.
# A dict (dictionary) is a set of key-value pairs, like a labeled box.
messages = [
    {"role": "system", "content": "You are an IAM helpdesk assistant."}
]


# A function is a reusable block of code. This one sends our message list to Ollama.
def ask_model(history):
    # JSON is a text format APIs use. requests turns our Python dict into JSON.
    response = requests.post(
        URL,
        json={"model": MODEL, "messages": history, "stream": False},
        timeout=600,
    )
    response.raise_for_status()  # Raise an error if the server returned a failure.
    # .json() turns the JSON reply back into a Python dict we can read.
    return response.json()["message"]["content"]


print(f"Chat with {MODEL}. Type 'quit' to exit.\n")

# A loop repeats until we say stop. This one keeps asking you for the next question.
while True:
    user_text = input("You: ").strip()
    if user_text.lower() == "quit":
        print("Goodbye!")
        break
    if not user_text:
        continue

    # Add your question to the history list, then send the whole list to the model.
    messages.append({"role": "user", "content": user_text})
    try:
        reply = ask_model(messages)
    except requests.exceptions.ConnectionError:
        print("I couldn't reach Ollama. Is it running? Open a terminal and try: ollama serve")
        messages.pop()  # Remove the unanswered question from history.
        continue
    except requests.exceptions.RequestException as error:
        print(f"Something went wrong talking to Ollama: {error}")
        messages.pop()
        continue

    # Save the model's reply in history so follow-up questions make sense.
    messages.append({"role": "assistant", "content": reply})
    print(f"Assistant: {reply}\n")
