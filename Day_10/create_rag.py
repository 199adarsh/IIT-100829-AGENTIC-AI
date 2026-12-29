import os 
from dotenv import load_dotenv
from langchain.embeddings import init_embeddings
from langchain.chat_models import init_chat_model
import chromadb

load_dotenv()

#Define which llm model we are using 
aiModel = init_chat_model(model ="groq:qwen/qwen3.8-27b", api_key = os.getenv("GROQ_API_KEY"))

# Define which embedding model we are using
embeddingModel= init_embeddings(model="qwen3-embedding:0.6b", provider="ollama")



VECTDB_PATH = r"D:\PROJECTS\agentic_ai\Day_10\fake-resumes\knowlegebase"
db = chromadb.PersistentClient(VECTDB_PATH)

VECDB_COLLECTION = "resumes"
collection = db.get_or_create_collection(VECDB_COLLECTION)


while True : 
    question = input("Ask a question : ")
    if question == "exit" : break

    questionEmbedding = embeddingModel.embed_query(question)
    results = collection.query(questionEmbedding, n_results=4)

    prompt = f"""
        You are an expert IT recruiter.

        Find the single best candidate for the given job description.

        Rules:
        - Prioritize mandatory skills over optional skills.
        - Select only candidates who meet the core requirements.
        - Use only information from the resumes.
        - Do not invent skills or experience.
        - Ignore unrelated candidates.
        - If no suitable candidate exists, say "No suitable candidate found."

        Output:
        - Candidate Name and Resume ID/Metadata:
        - Matching Skills:
        - Missing Skills:
        - Reason for Selection:

        Format : 
        - Use plain text only.
        - Use clear headings, lines, and bullet points.
        - Keep the response concise.
        - Do not use Markdown formatting or tables.

        Job Description: {question}

        Available Resumes:
        {results["documents"][0]}
        """

    aiResponse = aiModel.invoke(prompt)

    print(aiResponse.content,"\n")
