import os 
from dotenv import load_dotenv
from langchain_docling.loader import DoclingLoader
from langchain_docling.loader import ExportType
from langchain_ollama import OllamaEmbeddings
from langchain_ollama import ChatOllama
from pathlib import Path
import chromadb

folder_path = r"D:\PROJECTS\agentic_ai\Day_10\sunbeam_courses"
folder = Path(folder_path)
files = [str(file) for file in folder.glob("*.txt")]

loader = DoclingLoader(file_path=files, export_type=ExportType.MARKDOWN)
docs = loader.load()
# print(len(docs))

courses_text = [doc.page_content for doc in docs]
courses_metadata = [doc.metadata for doc in docs]
courses_id = [f"C{i}" for i in range(1, 32)]

#for c in range(31):print(f"{courses_id[c]} | {courses_metadata[c]}\n\n")

embedding_model = OllamaEmbeddings(model="qwen3-embedding:0.6b")
chat_model = ChatOllama( model="huihui_ai/qwen3.5-abliterated:4b", temperature=0, reasoning=False,)

document_vectors = embedding_model.embed_documents(courses_text)

VECTDB_PATH = r"D:\PROJECTS\agentic_ai\Day_10\sunbeam_courses"
db = chromadb.PersistentClient(VECTDB_PATH)

VECT_COLLECTION = "courses"

COURSE_DB = db.get_or_create_collection(VECT_COLLECTION)
COURSE_DB.add(ids=courses_id, metadatas=courses_metadata, embeddings=document_vectors ,  documents=courses_text)

while True:
    question = input("Ask a question : ")

    if question == "exit":
        break

    embedded_question = embedding_model.embed_query(question)
    retrived_results = COURSE_DB.query(embedded_question, n_results=5)

    """
    for i in range(len(retrived_results["ids"][0])):
        print(f"Rank: {i+1}")
        print("ID: ", retrived_results["ids"][0][i])
        print("Metadata: ", retrived_results["metadatas"][0][i])
        print("\nCourse: ", retrived_results["documents"][0][i])
    """

    prompt = f"""
        You are a precise Sunbeam Courses Assistant.

        Rules:
        - Answer ONLY the specific question asked.
        - Use ONLY the provided context.
        - Never invent or assume information.
        - Do not summarize the entire course.
        - Do not include related but unrequested information.
        - Extract only the requested value.
        - If the user asks for one field, return that field.
        - If the user asks for full details, return all available fields.
        - If the requested information is missing, say:
        "Requested information is not available."
        - If the course is not found, say:
        "No matching course found."

        Output rules:
        - Plain text only.
        - Keep answers as short as possible.
        - Do not use Markdown.
        - Do not use numbered lists unless required.
        - Do not add introductions or conclusions.
        - Do not repeat the question.

        Examples:

        Question: Who is the lecturer of Course A?
        Answer: Amit Kulkarni

        Question: What is the duration of Course A?
        Answer: 50 hours

        Question: What are the prerequisites for Course A?
        Answer: Basic Python knowledge.

        Question: What is the fee of Course A?
        Answer: Requested information is not available.

        Question: Is Course A active?
        Answer: Yes

        Question: Give full details of Course A.
        Answer: Return all available course fields.

        Context:
        {retrived_results}

        Question:
        {question}

        Answer:
    """

    print("\nAnswer: \n", end="")

    for chunk in chat_model.stream(prompt):
        print(chunk.content, end="", flush=True)

    print("\n","_"*20)