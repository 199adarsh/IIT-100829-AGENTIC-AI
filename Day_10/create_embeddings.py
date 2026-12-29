import os 
from pathlib import Path
from langchain_docling.loader import DoclingLoader
from langchain_docling.loader import ExportType
from langchain.embeddings import init_embeddings
import chromadb


folderPath = r"D:\PROJECTS\agentic_ai\Day_10\fake-resumes"

folder = Path(folderPath)
pdf_paths = [str (path) for path in folder.glob("*.pdf")]
# print(pdf_paths) -> prints all pdf path


loader = DoclingLoader(pdf_paths, export_type=ExportType.MARKDOWN)
docs = loader.load()


resumeText = [doc.page_content for doc in docs]
resumeMetadata = [doc.metadata for doc in docs]
resumeId = [Path(path).name for path in pdf_paths]


embeddingModel= init_embeddings(model="qwen3-embedding:0.6b", provider="ollama")

vectors = embeddingModel.embed_documents(resumeText)


VECTDB_PATH = r"D:\PROJECTS\agentic_ai\Day_10\fake-resumes\knowlegebase"
db = chromadb.PersistentClient(VECTDB_PATH)

VECTDB_COLLECTION = "resumes"
collection = db.get_or_create_collection(VECTDB_COLLECTION)
collection.add(ids=resumeId, embeddings=vectors, metadatas= resumeMetadata, documents=resumeText)

print("Done :)")