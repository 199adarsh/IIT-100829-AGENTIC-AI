# Day 04 - Assignment 01: Compare Groq and Ollama REST APIs
# Sends the same prompt to Groq and local Ollama via REST API, then compares output and speed.

import json
import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-20b"

OLLAMA_URL = "http://127.0.0.1:11434/v1/chat/completions"
OLLAMA_MODEL = "deepseek-r1:1.5b"


def ask_llm(url, api_key, model, prompt):
    """Send a chat completion POST request and return (answer, elapsed_seconds, error)."""
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
    }
    body = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
    }

    start_time = time.time()
    try:
        response = requests.post(url, data=json.dumps(body), headers=headers, timeout=60)
        response.raise_for_status()
        elapsed = time.time() - start_time
        data = response.json()
        answer = data["choices"][0]["message"]["content"]
        return answer, elapsed, None
    except Exception as err:
        elapsed = time.time() - start_time
        return None, elapsed, str(err)


def main():
    prompt = input("Enter a prompt to test on Groq and Ollama: ").strip()
    if not prompt:
        print("Prompt cannot be empty.")
        return

    groq_key = os.getenv("GROQ_API_KEY")

    print("\n--- Querying Groq ---")
    if not groq_key:
        groq_ans, groq_time, groq_err = None, 0.0, "GROQ_API_KEY not set in environment or .env"
    else:
        groq_ans, groq_time, groq_err = ask_llm(GROQ_URL, groq_key, GROQ_MODEL, prompt)

    if groq_err:
        print("Groq Error:", groq_err)
    else:
        print(f"Groq Time: {groq_time:.2f}s")
        print("Groq Response:\n", groq_ans)

    print("\n--- Querying Ollama (Local) ---")
    ollama_ans, ollama_time, ollama_err = ask_llm(OLLAMA_URL, "dummy-key", OLLAMA_MODEL, prompt)

    if ollama_err:
        print("Ollama Error:", ollama_err)
    else:
        print(f"Ollama Time: {ollama_time:.2f}s")
        print("Ollama Response:\n", ollama_ans)

    print("\n=== Speed Comparison ===")
    if not groq_err and not ollama_err:
        faster = "Groq" if groq_time < ollama_time else "Ollama"
        print(f"Groq: {groq_time:.2f}s | Ollama: {ollama_time:.2f}s | Faster: {faster}")
    else:
        print("Could not complete side-by-side speed comparison due to error(s) above.")


if __name__ == "__main__":
    main()
