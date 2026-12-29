import requests
import json
import html
import re
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveJsonSplitter

def clean_text(text):
    # 1. Decode HTML entities (&nbsp; -> \u00a0, &#39; -> ')
    text = html.unescape(text)

    
    # 2. Replace \u00a0 with a normal space
    text = text.replace("\u00a0", " ")
    
    
    # 3. Strip HTML tags (<p>, <span>, etc.) and collapse extra spaces
    text = re.sub(r"<[^>]+>", " ", text)
    return " ".join(text.split())



URL = "https://api.sunbeaminfo.in/api/v1/courses"
response = requests.get(URL)

courses_list = response.json()["data"]

selected_fields = [
    {
        "id": course.get("_id"),
        "course_name": course.get("name"),
        "category_name": course.get("category", {}).get("name"),

        "course_desc": clean_text(course.get("shortDescription")),
        "course_details": clean_text(course.get("description")),

        "course_duration_hrs": course.get("duration", {}).get("value"),
        "course_prerequisites": course.get("prerequisites"),
        "course_outcomes": course.get("learningOutcomes"),
        "course_active": course.get("isActive"),
        "course_featured": course.get("featured")
    }
    for course in courses_list
]

#print(json.dumps(selected_fields[1], indent=4, ensure_ascii=False))

# 2. Initialize RecursiveJsonSplitter
splitter = RecursiveJsonSplitter(max_chunk_size=1200)


# Get chunks directly as LangChain Documents (ready for vector DBs)
docs = splitter.create_documents(texts=[selected_fields], convert_lists=True)

for doc in docs : 
    print(f"\n\n\n--- Chunk {doc} \n {"---"* 10}\n")
    print(doc.page_content)

