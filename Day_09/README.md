# Day 09 Assignment

## Question
**AI Enabled Resume Shortlisting Application for HR Teams** (from `resume-rag-assign.pdf`)

Build a Generative AI & RAG-powered Streamlit application that helps HR teams:
1. **Upload New Resumes (PDF)**: Extract PDF text (`PyPDFLoader`), split into chunks, generate embeddings, and store in Chroma Vector Store.
2. **Update Existing Resume**: Replace an existing resume PDF, delete its old embeddings, and generate/store new embeddings.
3. **List All Resumes**: Display stored resumes with file name and upload date.
4. **Delete Selected Resume**: Remove resume metadata and vector embeddings from Chroma.
5. **Shortlist Resumes for a Job Description**: Accept a job description and number of resumes `N`, perform similarity search in Chroma, and use an LLM to rank and justify shortlisted resumes.

## Solution
- `Assignment_01.py` — Complete Streamlit RAG Resume Shortlisting application (run with `streamlit run Assignment_01.py`)
