# Day 06 - Assignment 01: Multi-Provider Streamlit ChatBot with History
# Supports switching between Groq (Cloud) and local LM Studio / Ollama models using LangChain.

import os
import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_openai import ChatOpenAI

load_dotenv()

st.title("Day 06 ChatBot (Groq / LM Studio / Ollama)")

# Initialize chat history in session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

with st.sidebar:
    st.header("Model Settings")
    provider = st.radio(
        "Select Provider",
        ["Groq (Cloud)", "LM Studio (Local)", "Ollama (Local)"],
    )

    if provider == "Groq (Cloud)":
        model_name = st.text_input("Groq Model", value="openai/gpt-oss-20b")
    elif provider == "LM Studio (Local)":
        model_name = st.text_input("LM Studio Model", value="local-model")
        lm_url = st.text_input("LM Studio Base URL", value="http://localhost:1234/v1")
    else:
        model_name = st.text_input("Ollama Model", value="qwen3.5:4b")

    if st.button("Clear Chat History"):
        st.session_state.chat_history = []
        st.rerun()


def get_llm(selected_provider, model):
    """Create the LangChain chat model instance for the selected provider."""
    if selected_provider == "Groq (Cloud)":
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY is not set in environment or .env file.")
        return init_chat_model(f"groq:{model}", api_key=api_key)
    elif selected_provider == "LM Studio (Local)":
        return ChatOpenAI(base_url=lm_url, api_key="dummy-key", model=model)
    else:
        return init_chat_model(f"ollama:{model}")


# Display complete chat history
for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Accept user question
question = st.chat_input("Ask anything...")
if question:
    st.session_state.chat_history.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        try:
            llm = get_llm(provider, model_name)
            # Pass full conversation history so the model keeps context
            response = llm.invoke(st.session_state.chat_history)
            answer_text = response.content
            st.write(answer_text)
            st.session_state.chat_history.append({"role": "assistant", "content": answer_text})
        except Exception as err:
            error_msg = f"Error from {provider}: {err}"
            st.error(error_msg)
            st.session_state.chat_history.append({"role": "assistant", "content": error_msg})
