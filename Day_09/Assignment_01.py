import os
from datetime import datetime
import chromadb
import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_community.document_loaders import PyPDFLoader
from sentence_transformers import SentenceTransformer

load_dotenv()

base_dir = os.path.dirname(os.path.abspath(__file__))
resumes_dir = os.path.join(base_dir, "resumes")
db_dir = os.path.join(base_dir, "knowledge_base")
os.makedirs(resumes_dir, exist_ok=True)

db = chromadb.PersistentClient(path=db_dir)
collection = db.get_or_create_collection("resumes")


@st.cache_resource
def load_embed_model():
    return SentenceTransformer("all-MiniLM-L6-v2")


def save_resume(pdf_file, filename):
    pdf_path = os.path.join(resumes_dir, filename)
    with open(pdf_path, "wb") as f:
        f.write(pdf_file.getbuffer())

    pages = PyPDFLoader(pdf_path).load()
    text = "\n".join(page.page_content for page in pages)

    vector = load_embed_model().encode(text).tolist()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # delete old entry if updating an existing resume
    collection.delete(ids=[filename])
    collection.add(
        ids=[filename],
        documents=[text],
        embeddings=[vector],
        metadatas=[{"filename": filename, "upload_date": now}],
    )


st.title("AI Resume Shortlisting")

menu = st.sidebar.radio(
    "Menu",
    ["Shortlist Resumes", "Upload Resumes", "Update Resume", "List Resumes", "Delete Resume"],
)

if menu == "Upload Resumes":
    st.subheader("Upload New Resumes")
    files = st.file_uploader("Choose PDF files", type=["pdf"], accept_multiple_files=True)
    if st.button("Upload") and files:
        for file in files:
            save_resume(file, file.name)
            st.success(f"Uploaded {file.name}")

elif menu == "Update Resume":
    st.subheader("Update Resume")
    stored = collection.get(include=["metadatas"])
    names = [m["filename"] for m in stored["metadatas"]]

    if not names:
        st.info("No resumes found.")
    else:
        old_name = st.selectbox("Select resume", names)
        new_file = st.file_uploader("Upload new PDF", type=["pdf"])
        if st.button("Update") and new_file is not None:
            save_resume(new_file, old_name)
            st.success(f"Updated {old_name}")

elif menu == "List Resumes":
    st.subheader("All Resumes")
    stored = collection.get(include=["metadatas"])
    if not stored["metadatas"]:
        st.info("No resumes stored yet.")
    else:
        st.dataframe(stored["metadatas"])

elif menu == "Delete Resume":
    st.subheader("Delete Resume")
    stored = collection.get(include=["metadatas"])
    names = [m["filename"] for m in stored["metadatas"]]

    if not names:
        st.info("No resumes to delete.")
    else:
        selected = st.selectbox("Select resume", names)
        if st.button("Delete"):
            collection.delete(ids=[selected])
            pdf_path = os.path.join(resumes_dir, selected)
            if os.path.exists(pdf_path):
                os.remove(pdf_path)
            st.success(f"Deleted {selected}")

elif menu == "Shortlist Resumes":
    st.subheader("Shortlist Resumes")
    jd = st.text_area("Job Description")
    top_n = st.number_input("How many resumes?", min_value=1, max_value=20, value=3)

    if st.button("Shortlist") and jd.strip():
        total = collection.count()
        if total == 0:
            st.info("No resumes in knowledge base yet.")
        else:
            jd_vector = load_embed_model().encode(jd).tolist()
            results = collection.query(query_embeddings=[jd_vector], n_results=min(int(top_n), total))

            ids = results["ids"][0]
            docs = results["documents"][0]

            context = ""
            st.write("**Top Matches:**")
            for i in range(len(ids)):
                st.write(f"{i + 1}. {ids[i]}")
                context += f"\nResume: {ids[i]}\n{docs[i]}\n"

            api_key = os.getenv("GROQ_API_KEY")
            if not api_key:
                st.warning("GROQ_API_KEY not set.")
            else:
                llm = init_chat_model("groq:openai/gpt-oss-20b", api_key=api_key, temperature=0.0)
                prompt = (
                    "Rank the shortlisted resumes for this job description.\n"
                    "Keep it very short (no tables). One line per candidate:\n"
                    "Rank. Filename (Candidate Name) - 1-sentence reason.\n\n"
                    f"Job Description: {jd}\n\nResumes:\n{context}"
                )
                answer = llm.invoke(prompt)
                st.subheader("Shortlisted Candidates")
                st.write(answer.content)
