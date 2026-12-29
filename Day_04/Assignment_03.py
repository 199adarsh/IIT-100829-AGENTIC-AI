# Day 04 - Assignment 03: Streamlit App Switching Between Groq and Ollama
# Uses REST API calls (requests) to query either Groq cloud LLM or local Ollama.

import json
import os
import time
import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

st.title("Groq vs Ollama LLM Explorer")

with st.sidebar:
    st.header("Provider Settings")
    provider = st.radio("Choose LLM Provider", ["Groq", "Ollama"])

    if provider == "Groq":
        model_name = st.text_input("Groq Model", value="openai/gpt-oss-20b")
    else:
        model_name = st.text_input("Ollama Model", value="deepseek-r1:1.5b")


def query_rest_llm(provider_name, model, prompt):
    """Send prompt to Groq or local Ollama OpenAI-compatible REST endpoint."""
    if provider_name == "Groq":
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY is not set in environment or .env file.")
        url = "https://api.groq.com/openai/v1/chat/completions"
    else:
        api_key = "dummy-key"
        url = "http://127.0.0.1:11434/v1/chat/completions"

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
    }
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
    }

    start = time.time()
    resp = requests.post(url, data=json.dumps(payload), headers=headers, timeout=60)
    resp.raise_for_status()
    elapsed = time.time() - start
    content = resp.json()["choices"][0]["message"]["content"]
    return content, elapsed


question = st.text_area("Ask a question:")
if st.button("Get Response"):
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        try:
            with st.spinner(f"Querying {provider}..."):
                answer, elapsed = query_rest_llm(provider, model_name, question.strip())
            st.success(f"Response from {provider} ({elapsed:.2f}s):")
            st.write(answer)
        except Exception as err:
            st.error(f"Error calling {provider}: {err}")
