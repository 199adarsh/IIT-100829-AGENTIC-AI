# Day 06 - Assignment 02: Natural Language to SQL on CSV with LLM Explanation
# Upload a CSV, view schema, convert English questions to SQL, run via pandasql, and explain results.

import os
import pandas as pd
import pandasql as ps
import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

st.title("Natural Language CSV SQL Assistant")

uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("CSV Schema (Column Types)")
    schema_df = pd.DataFrame({
        "Column": df.columns,
        "Data Type": [str(dtype) for dtype in df.dtypes],
    })
    st.dataframe(schema_df)

    with st.expander("Preview Data"):
        st.dataframe(df.head(20))

    question = st.text_input("Ask a question about this CSV data:")
    if st.button("Analyze") and question.strip():
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            st.error("GROQ_API_KEY is not set in environment or .env file.")
        else:
            try:
                llm = init_chat_model("groq:openai/gpt-oss-20b", api_key=api_key, temperature=0.0)

                sql_prompt = f"""
You are a SQLite Database expert.
Write a valid SQLite SQL query to answer the user question.
Table name: data
Schema:
{df.dtypes}

User Question: {question}

Instructions:
- Output ONLY the plain SQL query without markdown backticks or explanation.
- If a SQL query cannot be formed, output ERROR only.
"""
                sql_resp = llm.invoke(sql_prompt).content.strip()
                # Clean markdown fences if the model included any
                sql_query = sql_resp.replace("```sql", "").replace("```", "").strip()

                if sql_query.upper() == "ERROR":
                    st.warning("Could not generate a SQL query for this question.")
                else:
                    st.subheader("Generated SQL Query")
                    st.code(sql_query, language="sql")

                    result_df = ps.sqldf(sql_query, {"data": df})
                    st.subheader("Query Result")
                    st.dataframe(result_df)

                    explain_prompt = f"""
Explain the following SQL query result in simple, beginner-friendly English.

User Question: {question}
SQL Query: {sql_query}
Result Table:
{result_df.to_string(index=False)}
"""
                    explanation = llm.invoke(explain_prompt).content
                    st.subheader("Simple English Explanation")
                    st.write(explanation)
            except Exception as err:
                st.error(f"Error: {err}")
