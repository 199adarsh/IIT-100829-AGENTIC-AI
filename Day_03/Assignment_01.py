# Day 03 - Assignment 01: Streamlit CSV SQL Explorer
# Upload a CSV file, enter a SQL query (table name: data), and display the result.

import streamlit as st
import pandas as pd
import pandasql as ps

st.title("CSV Data Explorer using SQL")
st.subheader("Upload a CSV file and query it using SQL (table name: data)")

uploaded_file = st.file_uploader("Upload any CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write("Preview of uploaded CSV:")
    st.dataframe(df)

    st.info("Use table name `data` in your SQL query (e.g., SELECT * FROM data LIMIT 5)")
    sql_query = st.chat_input("Enter SQL query")

    if sql_query:
        try:
            result = ps.sqldf(sql_query, {"data": df})
            st.write("Query Result:")
            st.dataframe(result)
        except Exception as err:
            st.error(f"SQL Error: {err}")
