# rag_chat.py
# Lab 02: ask questions about local IAM runbooks using RAG.
#
# RAG means Retrieval-Augmented Generation. First we find the most relevant
# paragraphs in our docs. Then we send those paragraphs to the chat model
# so it can answer from your files instead of guessing.

import math
from pathlib import Path
import requests  # requests lets us send HTTP requests from Python

# Variables at the top are easy to change later.
CHAT_MODEL = "qwen2.5:7b"
EMBED_MODEL = "nomic-embed-text"
OLLAMA = "http://localhost:11434"
DOCS_DIR = Path(__file__).parent / "docs"

# An embedding is a list of numbers that represents the meaning of a text.
# Similar texts get similar lists of numbers.
def embed(text):
    response = requests.post(
        f"{OLLAMA}/api/embed",
        json={"model": EMBED_MODEL, "input": text},
        timeout=120,
    )
    response.raise_for_status()
    return response.json()["embeddings"][0]

# Cosine similarity scores how alike two embeddings are.
# 1.0 means almost the same meaning. 0.0 means not alike.
def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    length_a = math.sqrt(sum(x * x for x in a))
    length_b = math.sqrt(sum(y * y for y in b))
    if length_a == 0 or length_b == 0:
        return 0.0
    return dot / (length_a * length_b)

# Load every .txt file and split it into paragraphs (chunks).
def load_chunks():
    chunks = []  # A list will hold each chunk and its source file name.
    for path in sorted(DOCS_DIR.glob("*.txt")):
        text = path.read_text(encoding="utf-8")
        for paragraph in text.split("\n\n"):
            paragraph = paragraph.strip()
            if paragraph:
                chunks.append({"source": path.name, "text": paragraph})
    return chunks

print("Loading and embedding the IAM runbooks...")
chunks = load_chunks()
for chunk in chunks:
    chunk["embedding"] = embed(chunk["text"])
print(f"Ready. Loaded {len(chunks)} chunks. Type 'quit' to exit.\n")

# This loop keeps asking for the next question until you type quit.
while True:
    question = input("You: ").strip()
    if question.lower() == "quit":
        print("Goodbye!")
        break
    if not question:
        continue

    try:
        question_embedding = embed(question)
        # Score every chunk, then keep the top 3 most similar ones.
        ranked = sorted(
            chunks,
            key=lambda chunk: cosine_similarity(question_embedding, chunk["embedding"]),
            reverse=True,
        )
        top = ranked[:3]
        context = "\n\n".join(f"From {c['source']}:\n{c['text']}" for c in top)

        # Send the question plus the retrieved paragraphs to the chat model.
        response = requests.post(
            f"{OLLAMA}/api/chat",
            json={
                "model": CHAT_MODEL,
                "stream": False,
                "messages": [
                    {
                        "role": "system",
                        "content": (
                            "You are an IAM helpdesk assistant. "
                            "Answer using only the context below. "
                            "If the answer is not in the context, say you do not know.\n\n"
                            + context
                        ),
                    },
                    {"role": "user", "content": question},
                ],
            },
            timeout=600,
        )
        response.raise_for_status()
        answer = response.json()["message"]["content"]
    except requests.exceptions.ConnectionError:
        print("I couldn't reach Ollama. Is it running? Try: ollama serve")
        continue
    except requests.exceptions.RequestException as error:
        print(f"Something went wrong talking to Ollama: {error}")
        continue

    sources = ", ".join(sorted({chunk["source"] for chunk in top}))
    print(f"Assistant: {answer}\nSources: {sources}\n")
