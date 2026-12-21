# Day 06 - Assignment 03: Weather Assistant with LLM Explanation
# Fetches current weather for a city using OpenWeatherMap API and explains it in simple English.

import os
import requests
import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

st.title("AI Weather Explainer")


def get_current_weather(city, api_key):
    """Fetch current weather JSON from OpenWeatherMap API."""
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q": city, "appid": api_key, "units": "metric"}
    resp = requests.get(url, params=params, timeout=15)
    resp.raise_for_status()
    return resp.json()


city = st.text_input("Enter City Name:")
if st.button("Get Weather & Explain"):
    weather_key = (
        os.getenv("OPENWEATHER_API_KEY")
        or os.getenv("OPENWEATHER_KEY")
        or os.getenv("WEATHER_API")
    )
    groq_key = os.getenv("GROQ_API_KEY")

    if not city.strip():
        st.warning("Please enter a city name.")
    elif not weather_key:
        st.error("OPENWEATHER_API_KEY is not set in environment or .env file.")
    elif not groq_key:
        st.error("GROQ_API_KEY is not set in environment or .env file.")
    else:
        try:
            weather_data = get_current_weather(city.strip(), weather_key)
            with st.expander("Raw Weather Data"):
                st.json(weather_data)

            llm = init_chat_model("groq:openai/gpt-oss-20b", api_key=groq_key, temperature=0.3)
            prompt = f"""
You are a helpful weather assistant.
Explain the current weather conditions for {city} in simple, easy-to-understand English,
including temperature, humidity, wind, and practical advice (like carrying an umbrella or wearing light clothes).

Weather JSON:
{weather_data}
"""
            explanation = llm.invoke(prompt).content
            st.subheader(f"Weather Summary for {city.title()}")
            st.write(explanation)
        except Exception as err:
            st.error(f"Error: {err}")
