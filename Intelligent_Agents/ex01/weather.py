#!/usr/bin/env python3
import openmeteo_requests
import requests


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
        lat_input = input("Latitude?: ").strip()
        lon_input = input("Longitude?: ").strip()

        latitude = float(lat_input)
        longitude = float(lon_input)
    except ValueError:
        print("Error: Invalid input. Latitude and longitude must be valid numbers.")
        return
    except (KeyboardInterrupt, EOFError):
        print("\nProgram exited.")
        return

    if not (-90 <= latitude <= 90):
        print("Error: Latitude must be between -90 and 90.")
        return
    if not (-180 <= longitude <= 180):
        print("Error: Longitude must be between -180 and 180.")
        return

    weather = get_weather(latitude, longitude)
    if weather is None:
        return

    print("The current weather for this location is:")
    print(f"temperature (C): {weather['temperature']}")
    print(f"humidity: {weather['humidity']}%")
    print(f"cloud: {weather['cloud']}%")
    print(f"wind: {weather['wind']}km/h")


if __name__ == "__main__":
    main()
