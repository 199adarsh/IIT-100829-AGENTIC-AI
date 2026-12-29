# Day 02 - Assignment 02: Weather Forecast App
# Takes a city name from the user and displays the weather forecast using OpenWeatherMap API.

import os
import requests
from dotenv import load_dotenv


def get_weather_forecast(city, api_key):
    """Fetch 5-day / 3-hour weather forecast for a given city."""
    forecast_url = "https://api.openweathermap.org/data/2.5/forecast"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric",
    }
    response = requests.get(forecast_url, params=params, timeout=15)
    response.raise_for_status()
    return response.json()


def main():
    # Load environment variables from .env file if present
    load_dotenv()

    # Support variable names from class demos and local .env
    api_key = (
        os.getenv("OPENWEATHER_API_KEY")
        or os.getenv("OPENWEATHER_KEY")
        or os.getenv("WEATHER_API")
    )
    if not api_key:
        print("ERROR: OPENWEATHER_API_KEY not found in environment or .env file.")
        return

    city = input("Enter city name: ").strip()
    if not city:
        print("City name cannot be empty.")
        return

    try:
        data = get_weather_forecast(city, api_key)
        city_info = data.get("city", {})
        print(f"\n=== Weather Forecast for {city_info.get('name', city)}, {city_info.get('country', '')} ===")

        # Display first 8 forecast slots (next 24 hours, 3-hour intervals)
        for entry in data.get("list", [])[:8]:
            dt_txt = entry.get("dt_txt", "")
            temp = entry.get("main", {}).get("temp", "N/A")
            humidity = entry.get("main", {}).get("humidity", "N/A")
            desc = entry.get("weather", [{}])[0].get("description", "N/A")
            print(f"{dt_txt} | Temp: {temp}°C | Humidity: {humidity}% | {desc}")
    except requests.exceptions.RequestException as err:
        print("ERROR fetching forecast:", err)


if __name__ == "__main__":
    main()
