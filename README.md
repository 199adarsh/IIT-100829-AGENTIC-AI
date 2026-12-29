# Agentic AI Suite

A modular collection of Generative AI applications, tool-calling agents, and a Retrieval-Augmented Generation (RAG) resume-shortlisting platform built with Python, Streamlit, LangChain, and ChromaDB.

---

## Key Capabilities

- **HR Resume Shortlisting (RAG)** (`Day_09/Assignment_01.py`) — Upload, update, list, and delete PDF resumes indexed in a persistent ChromaDB vector store (`all-MiniLM-L6-v2` embeddings + `PyPDFLoader`), then semantically match and rank candidates against any job description with LLM-backed justification.
- **Autonomous Tool-Calling Agents** (`Day_07/`) — Domain-specific LangChain agents with custom `@tool` functions, execution logging middleware (`@wrap_model_call`), and full message-history tracing for Student, Banking, and Library workflows.
- **Natural Language Data & Weather Assistants** (`Day_06/`) — Ask plain-English questions over uploaded CSVs (auto-translated to SQLite queries via `pandasql` and summarized in English), inspect live weather briefings, and run context-grounded document Q&A.
- **Multi-Provider LLM Playground** (`Day_04/`, `Day_06/`) — Switch seamlessly between Groq cloud models, local Ollama models, and LM Studio endpoints with conversation history and latency comparison.
- **Interactive Data & Auth Portals** (`Day_03/`) — Streamlit apps with user registration/login (`users.csv`), CSV SQL exploration, and per-user upload audit logs (`userfiles.csv`).
- **Core API & Data Pipelines** (`Day_01/`, `Day_02/`) — REST API clients, weather forecasting, `pandasql` analytics, and reusable Python utility modules.

---

## Tech Stack

- **UI & Apps:** Streamlit
- **Orchestration & Agents:** LangChain (`init_chat_model`, `create_agent`, `@tool`, middleware)
- **LLM Providers:** Groq Cloud, Ollama, LM Studio, Google Gemini
- **RAG & Vector Search:** ChromaDB, SentenceTransformers (`all-MiniLM-L6-v2`), `PyPDFLoader`, `RecursiveCharacterTextSplitter`
- **Data & APIs:** Pandas, `pandasql`, Requests, `python-dotenv`

---

## Quick Start

1. **Activate a module environment**
   ```powershell
   cd Day_09
   .venv\Scripts\activate
   ```

2. **Configure environment variables** (create a `.env` file as needed)
   ```env
   GROQ_API_KEY=your_groq_key
   GEMINI_API_KEY=your_gemini_key
   OPENWEATHER_API_KEY=your_openweather_key
   ```

3. **Run an application**
   ```powershell
   streamlit run Assignment_01.py
   ```
   *(For CLI tools in `Day_01`, `Day_02`, `Day_04`, `Day_06`, and `Day_07`, run `python Assignment_XX.py`.)*

---

## Modules Overview

| Module | Focus | Entry Points |
| --- | --- | --- |
| `Day_09` | AI Resume Shortlisting (RAG + ChromaDB) | `Assignment_01.py` |
| `Day_07` | Tool-Calling Agents & Middleware | `Assignment_01.py` – `Assignment_03.py` |
| `Day_06` | LangChain ChatBot, NL-to-SQL & File Q&A | `Assignment_01.py` – `Assignment_04.py` |
| `Day_04` | Groq vs Ollama REST API & Switcher UI | `Assignment_01.py` – `Assignment_03.py` |
| `Day_03` | Auth, CSV SQL Explorer & Upload History | `Assignment_01.py` – `Assignment_03.py` |
| `Day_02` | REST Clients, Forecast & `pandasql` | `Assignment_01.py` – `Assignment_03.py` |
| `Day_01` | Python Core, CSV Analytics & `math_utils` | `Assignment_01.py` – `Assignment_05.py` |
