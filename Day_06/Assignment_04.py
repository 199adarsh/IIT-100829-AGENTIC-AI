# Day 06 - Assignment 04: Text File Q&A (Context-Grounded LLM)
# Reads a text file (< 4 KB) and answers user questions strictly from the file context.

import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

MAX_FILE_BYTES = 4096


def load_small_text_file(filepath):
    """Read a text file after verifying it exists and is below 4 KB."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")

    size = os.path.getsize(filepath)
    if size >= MAX_FILE_BYTES:
        raise ValueError(f"File size ({size} bytes) must be below 4 KB ({MAX_FILE_BYTES} bytes).")

    with open(filepath, "r", encoding="utf-8") as file:
        return file.read()


def main():
    default_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample_context.txt")
    user_path = input(f"Enter text file path (press Enter for default '{os.path.basename(default_path)}'): ").strip()
    filepath = user_path if user_path else default_path

    try:
        context = load_small_text_file(filepath)
    except Exception as err:
        print("Error loading file:", err)
        return

    print(f"\nLoaded context ({len(context.encode('utf-8'))} bytes).")

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("ERROR: GROQ_API_KEY not found in environment or .env file.")
        return

    llm = init_chat_model("groq:openai/gpt-oss-20b", api_key=api_key, temperature=0.0)

    while True:
        question = input("\nAsk a question (or 'exit' to quit): ").strip()
        if question.lower() == "exit":
            break
        if not question:
            continue

        prompt = f"""
You are a strict question-answering assistant.
Answer the user's question using ONLY the context provided below.
If the answer is not explicitly present in the context, reply: "I don't know based on the provided text."

Context:
{context}

Question: {question}
Answer:
"""
        response = llm.invoke(prompt)
        print("Answer:", response.content)


if __name__ == "__main__":
    main()
