# Day 03 - Assignment 02: Login + Weather App + Logout
# Fake auth: login succeeds if username and password are the same (and non-empty).

import os
import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "logged_out" not in st.session_state:
    st.session_state.logged_out = False
if "username" not in st.session_state:
    st.session_state.username = ""


def fetch_current_weather(city, api_key):
    """Call OpenWeatherMap current weather API for the given city."""
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric",
    }
    resp = requests.get(url, params=params, timeout=15)
    resp.raise_for_status()
    return resp.json()


# Screen 3: Thank-you message after logout
if st.session_state.logged_out:
    st.title("Logged Out")
    st.success(f"Thanks for using the Weather App, {st.session_state.username}!")
    if st.button("Back to Login"):
        st.session_state.logged_out = False
        st.session_state.username = ""
        st.rerun()

# Screen 1: Login form
elif not st.session_state.logged_in:
    st.title("Login")
    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login")

        if submitted:
            if username.strip() and username == password:
                st.session_state.logged_in = True
                st.session_state.logged_out = False
                st.session_state.username = username.strip()
                st.rerun()
            else:
                st.error("Invalid credentials. Username and password must match and be non-empty.")

# Screen 2: Weather page
else:
    col1, col2 = st.columns([4, 1])
    with col1:
        st.title("Current Weather App")
    with col2:
        if st.button("Logout"):
            st.session_state.logged_in = False
            st.session_state.logged_out = True
            st.rerun()

    st.write(f"Welcome, **{st.session_state.username}**!")
    city = st.text_input("Enter City Name")

    if st.button("Get Weather"):
        api_key = (
            os.getenv("OPENWEATHER_API_KEY")
            or os.getenv("OPENWEATHER_KEY")
            or os.getenv("WEATHER_API")
        )
        if not api_key:
            st.error("OPENWEATHER_API_KEY is not set in environment or .env file.")
        elif not city.strip():
            st.warning("Please enter a city name.")
        else:
            try:
                weather_data = fetch_current_weather(city.strip(), api_key)
                main_info = weather_data.get("main", {})
                weather_desc = weather_data.get("weather", [{}])[0].get("description", "N/A")

                st.subheader(f"Weather in {weather_data.get('name', city)}")
                st.write(f"**Condition:** {weather_desc.title()}")
                st.write(f"**Temperature:** {main_info.get('temp', 'N/A')} °C")
                st.write(f"**Feels Like:** {main_info.get('feels_like', 'N/A')} °C")
                st.write(f"**Humidity:** {main_info.get('humidity', 'N/A')}%")
                with st.expander("View Raw JSON"):
                    st.json(weather_data)
            except Exception as err:
                st.error(f"Error fetching weather: {err}")
