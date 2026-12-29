# Day 03 - Assignment 03: Multi-Page Auth + CSV Explorer + Upload History
# Stores user accounts in users.csv and CSV upload history in userfiles.csv using pandas.

import os
from datetime import datetime
import pandas as pd
import pandasql as ps
import streamlit as st

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
USERS_CSV = os.path.join(BASE_DIR, "users.csv")
USERFILES_CSV = os.path.join(BASE_DIR, "userfiles.csv")


def load_users():
    """Load registered users from users.csv, creating the file if missing."""
    if not os.path.exists(USERS_CSV):
        df = pd.DataFrame(columns=["userid", "password"])
        df.to_csv(USERS_CSV, index=False)
        return df
    return pd.read_csv(USERS_CSV, dtype=str)


def save_user(userid, password):
    """Append a new user to users.csv."""
    df = load_users()
    new_row = pd.DataFrame([{"userid": userid, "password": password}])
    df = pd.concat([df, new_row], ignore_index=True)
    df.to_csv(USERS_CSV, index=False)


def load_history():
    """Load CSV upload history from userfiles.csv, creating the file if missing."""
    if not os.path.exists(USERFILES_CSV):
        df = pd.DataFrame(columns=["userid", "csv_file_name", "upload_datetime"])
        df.to_csv(USERFILES_CSV, index=False)
        return df
    return pd.read_csv(USERFILES_CSV, dtype=str)


def save_upload_history(userid, filename):
    """Record a CSV upload event in userfiles.csv."""
    df = load_history()
    new_row = pd.DataFrame([{
        "userid": userid,
        "csv_file_name": filename,
        "upload_datetime": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }])
    df = pd.concat([df, new_row], ignore_index=True)
    df.to_csv(USERFILES_CSV, index=False)


# Initialize session state
if "current_user" not in st.session_state:
    st.session_state.current_user = None
if "last_uploaded_key" not in st.session_state:
    st.session_state.last_uploaded_key = None


# Unauthenticated navigation
if st.session_state.current_user is None:
    choice = st.sidebar.radio("Menu", ["Home", "Login", "Register"])

    if choice == "Home":
        st.title("CSV Explorer Portal")
        st.write("Welcome! Please **Login** or **Register** from the sidebar to explore CSV files.")

    elif choice == "Login":
        st.title("Login")
        with st.form("login_form"):
            userid = st.text_input("User ID")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Login")

            if submitted:
                users_df = load_users()
                match = users_df[
                    (users_df["userid"] == userid.strip()) &
                    (users_df["password"] == password)
                ]
                if not match.empty:
                    st.session_state.current_user = userid.strip()
                    st.session_state.last_uploaded_key = None
                    st.rerun()
                else:
                    st.error("Invalid User ID or Password.")

    elif choice == "Register":
        st.title("Register")
        with st.form("register_form"):
            new_userid = st.text_input("Choose User ID")
            new_password = st.text_input("Choose Password", type="password")
            submitted = st.form_submit_button("Register")

            if submitted:
                cleaned_id = new_userid.strip()
                if not cleaned_id or not new_password:
                    st.error("User ID and Password cannot be empty.")
                else:
                    users_df = load_users()
                    if cleaned_id in users_df["userid"].values:
                        st.warning("User ID already exists. Please choose another.")
                    else:
                        save_user(cleaned_id, new_password)
                        st.success("Registration successful! Please go to Login.")

# Authenticated navigation
else:
    st.sidebar.write(f"Logged in as: **{st.session_state.current_user}**")
    choice = st.sidebar.radio("Menu", ["Explore CSV", "See History", "Logout"])

    if choice == "Explore CSV":
        st.title("Explore CSV")
        uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

        if uploaded_file is not None:
            # Record upload only once per newly uploaded file in this session
            upload_key = f"{uploaded_file.name}_{uploaded_file.size}"
            if st.session_state.last_uploaded_key != upload_key:
                save_upload_history(st.session_state.current_user, uploaded_file.name)
                st.session_state.last_uploaded_key = upload_key

            df = pd.read_csv(uploaded_file)
            st.dataframe(df)

            sql = st.text_input("Enter SQL Query (table name: data)", value="SELECT * FROM data LIMIT 5")
            if st.button("Run SQL"):
                try:
                    result = ps.sqldf(sql, {"data": df})
                    st.dataframe(result)
                except Exception as err:
                    st.error(f"SQL Error: {err}")

    elif choice == "See History":
        st.title("CSV Upload History")
        history_df = load_history()
        user_history = history_df[history_df["userid"] == st.session_state.current_user]
        if user_history.empty:
            st.info("No CSV upload history found yet.")
        else:
            st.dataframe(user_history)

    elif choice == "Logout":
        st.session_state.current_user = None
        st.session_state.last_uploaded_key = None
        st.rerun()
