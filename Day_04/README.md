# Day 04 Assignments

## Questions

### Q1
Connect to Groq and Ollama using REST API. Send same prompt and compare results. Also compare the speed.

### Q2
Use Ollama on your laptop. Explore its UI and following commands:
- `ollama --version` : Check Ollama version
- `ollama serve` : Start Ollama server (default port 11434)
- `ollama list` : List downloaded models
- `ollama pull model-name` : Download a model
- `ollama run model-name` : Run a model (auto download if not present)
- `ollama show model-name` : Show model information
- `ollama ps` : Show currently running models
- `ollama stop model-name` : Stop a running model
- `ollama rm model-name` : Delete a model

### Q3
Design a Streamlit-based application with a sidebar to switch between Groq and Ollama. The app should accept a user question and display responses using Groq’s cloud LLM and a locally running Ollama model.

## Solutions
- `Assignment_01.py` — Q1
- `Assignment_02.py` — Q2 (reference + local Ollama status checker)
- `Assignment_03.py` — Q3 (run with `streamlit run Assignment_03.py`)
