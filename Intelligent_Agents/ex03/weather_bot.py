#!/usr/bin/env python3
import re
import openmeteo_requests
import requests

WEATHER_KEYWORDS = {
    "weather",
    "temperature",
    "temp",
    "hot",
    "cold",
    "rain",
    "wind",
    "windy",
    "cloud",
    "clouds",
    "cloudy",
    "humidity",
    "humid",
    "forecast",
    "sky",
    "climate",
    "degrees",
}


def is_weather_question(question: str) -> bool:
    """Check if the user question contains weather-related keywords."""
    words = set(re.findall(r"[a-zA-Z]+", question.lower()))
    return bool(words & WEATHER_KEYWORDS)


def extract_location(question: str) -> str | None:
    """Extract location name from common English phrasing."""
    cleaned = question.strip().rstrip("?!.")

    patterns = [
        r"\b(?:in|at|for|around)\s+([A-Za-z][A-Za-z\s\-']*?)(?:\s+(?:today|now|currently|right now|tomorrow))?$",
        r"\b(?:in|at|for|around)\s+([A-Za-z][A-Za-z\s\-']*)$",
    ]

    for pattern in patterns:
        match = re.search(pattern, cleaned, flags=re.IGNORECASE)
        if match:
            location = match.group(1).strip()
            if location:
                return location
    return None


def describe_clouds(cloud_pct: int) -> str:
    """Turn cloud percentage into a natural English phrase."""
    if cloud_pct <= 10:
        return "there are no clouds in the sky"
    if cloud_pct <= 35:
        return "there are a few clouds in the sky"
    if cloud_pct <= 70:
        return "there are some clouds in the sky"
    return "there are a lot of clouds in the sky"


def get_coordinates(location_name: str) -> tuple[float, float, str] | None:
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {"name": location_name, "count": 1, "language": "en", "format": "json"}

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        results = response.json().get("results")
        if not results:
            return None
        best = results[0]
        return best["latitude"], best["longitude"], best.get("name", location_name)
    except Exception:
        return None


def get_weather(latitude: float, longitude: float) -> dict | None:
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "cloud_cover",
            "wind_speed_10m",
        ],
    }

    try:
        client = openmeteo_requests.Client()
        responses = client.weather_api(url, params=params)
        if not responses:
            return None
        current = responses[0].Current()
        return {
            "temperature": round(current.Variables(0).Value()),
            "humidity": round(current.Variables(1).Value()),
            "cloud": round(current.Variables(2).Value()),
            "wind": round(current.Variables(3).Value()),
        }
    except Exception:
        return None


def main():
    while True:
        try:
            question = input("Ask?: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break

        if not question:
            print("Please enter a weather-related question.")
            continue

        if question.lower() in {"exit", "quit", "bye"}:
            print("Goodbye!")
            break

        if not is_weather_question(question):
            print("Sorry, I can only answer questions about the weather.")
            continue

        location = extract_location(question)
        if not location:
            print("Sorry, I could not identify the location. Try: 'What is the weather in Paris?'")
            continue

        coords = get_coordinates(location)
        if coords is None:
            print(f"Sorry, I could not find the location '{location}'.")
            continue

        latitude, longitude, resolved_name = coords
        weather = get_weather(latitude, longitude)
        if weather is None:
            print(f"Sorry, I could not retrieve weather data for {resolved_name} right now.")
            continue

        clouds_text = describe_clouds(weather["cloud"])
        print(
            f"The current weather in {resolved_name} is a temperature of "
            f"{weather['temperature']} degrees (C), a humidity of {weather['humidity']}%, "
            f"{clouds_text} and a wind of {weather['wind']}km/h."
        )


if __name__ == "__main__":
    main()
