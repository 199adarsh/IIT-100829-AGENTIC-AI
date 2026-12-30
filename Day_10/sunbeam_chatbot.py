import os
from dotenv import load_dotenv
from langchain_docling.loader import DoclingLoader
from langchain_docling.loader import ExportType
from langchain_ollama import OllamaEmbeddings
from langchain_ollama import ChatOllama
from langchain.chat_models import init_chat_model
from pathlib import Path
from langchain.tools import tool
from datetime import datetime
from langchain.agents import create_agent
import chromadb
load_dotenv()

VECTDB_PATH = r"D:\PROJECTS\agentic_ai\Day_10\sunbeam_courses\chromadb"
db = chromadb.PersistentClient(VECTDB_PATH)

VECT_COLLECTION = "courses"

COURSE_DB = db.get_or_create_collection(VECT_COLLECTION)


@tool
def get_datetime() -> str:
    """Returns the current system date and time."""
    print("[DateTime Tool Called]")
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


tools = [get_datetime]


folder_path = r"D:\PROJECTS\agentic_ai\Day_10\sunbeam_courses"
folder = Path(folder_path)

files = [str(file) for file in folder.glob("*.txt")]

loader = DoclingLoader(
    file_path=files,
    export_type=ExportType.MARKDOWN
)

docs = loader.load()

courses_text = [doc.page_content for doc in docs]
courses_metadata = [doc.metadata for doc in docs]
courses_id = [f"C{i}" for i in range(1, 32)]


embedding_model = OllamaEmbeddings(
    model="qwen3-embedding:0.6b"
)

# chat_model = ChatOllama(
#     model="huihui_ai/qwen3.5-abliterated:9b",
#     temperature=0,
#     reasoning=False,
# )


chat_model = init_chat_model(
    model="groq:qwen/qwen3.8-27b",
    api_key =os.getenv("GROQ_API_KEY") 
)

if COURSE_DB.count() == 0:
    document_vectors = embedding_model.embed_documents(courses_text)

    COURSE_DB.add(
        ids=courses_id,
        metadatas=courses_metadata,
        embeddings=document_vectors,
        documents=courses_text
    )

    print("Documents embedded and stored.\n")

else:
    print("Documents already embedded.\n")


aiAgent = create_agent(
    model=chat_model,
    tools=tools,
    system_prompt="""
        You are Sunbeam, a course assistant.
        For questions about today, current time, or whether a course
        is running, call get_datetime before answering.
        Never guess the current date.
        Rules:
        - Call get_datetime for time-sensitive questions.
        - Never guess the current date or time.
        - Use tool results only as internal reference.
        - Never expose raw tool outputs.
        - Never mention tool names or internal operations.
        - Use only retrieved context for course details.
        - Return only the final answer.
        - Keep answers short.
        """
    )


while True:
    question = input("Ask a question : ")

    if question == "exit":
        break

    embedded_question = embedding_model.embed_query(question)

    retrived_results = COURSE_DB.query(
        embedded_question,
        n_results=3
    )

    prompt = f"""
        Answer the question using only the context below.

        Rules:
        - Return only the requested information.
        - Ignore unrelated courses.
        - Never mix details from different courses.
        - Never assume admissions are open without evidence.
        - Use get_datetime for time-sensitive questions.
        - If information is missing, say:
          "Requested information is not available."
        - Use plain text and short bullet points.
        - No Markdown, introductions, or conclusions.

        Output format:
        - Plain text only.
        - No Markdown, bold, tables, or emojis.
        - No greetings, introductions, or conclusions.
        - Use "- " for bullet points.
        - Maximum 80 characters per line.
        - Maximum 3 sentences per paragraph.
        - Separate paragraphs with one blank line.
        - Use "Label: Value" for course details.
        - Use DD-MMM-YYYY for dates.
        - Do not repeat the question.
        - Do not show reasoning or tool calls and internal tool call prints.
        - Return only the final answer.
        
        Tools : 
        {tools}

        Context:
        {retrived_results}

        Question:
        {question}

        Answer:
    """

    print("\nAnswer:\n")

    for chunk, metadata in aiAgent.stream(
        {"messages": [("user", prompt)]},
        stream_mode="messages"
    ):
        if metadata.get("langgraph_node") == "model" and chunk.content and not chunk.tool_call_chunks:
            print(chunk.content, end="", flush=True)

    print("\n" + "_" * 30, "\n")