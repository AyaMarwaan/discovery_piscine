#!/usr/bin/env python3
import openmeteo_requests
import requests


def get_coordinates(location_name: str) -> tuple[float, float, str] | None:
    """Convert a location name into (latitude, longitude, resolved_name)."""
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {"name": location_name, "count": 1, "language": "en", "format": "json"}

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        results = data.get("results")
        if not results:
            print(f"Error: Location '{location_name}' was not found.")
            return None

        best = results[0]
        resolved_name = best.get("name", location_name)
        return best["latitude"], best["longitude"], resolved_name
    except requests.exceptions.RequestException as e:
        print(f"Network error: Could not reach the geocoding API. ({e})")
        return None
    except (KeyError, ValueError) as e:
        print(f"Error: Unexpected response from geocoding service. ({e})")
        return None


def get_weather(latitude: float, longitude: float) -> dict | None:
    """Fetch current weather data from Open-Meteo API."""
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
    except requests.exceptions.RequestException as e:
        print(f"Network error: Could not reach the weather API. ({e})")
        return None
    except Exception as e:
        print(f"API error: Unable to retrieve weather data. ({e})")
        return None


def main():
    try:
        location = input("Location?: ").strip()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram exited.")
        return

    if not location:
        print("Error: Location cannot be empty.")
        return

    coords = get_coordinates(location)
    if coords is None:
        return

    latitude, longitude, resolved_name = coords
    weather = get_weather(latitude, longitude)
    if weather is None:
        return

    print(f"The current weather in {resolved_name} is:")
    print(f"temperature (C): {weather['temperature']}")
    print(f"humidity: {weather['humidity']}%")
    print(f"cloud: {weather['cloud']}%")
    print(f"wind: {weather['wind']}km/h")


if __name__ == "__main__":
    main()
