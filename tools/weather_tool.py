import requests


def get_weather(latitude: float, longitude: float) -> list:
    """
    Get daily maximum temperature forecast from Open-Meteo API.
    """
    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}&longitude={longitude}"
        "&daily=temperature_2m_max&timezone=auto"
    )

    response = requests.get(url, timeout=10)
    response.raise_for_status()

    data = response.json()
    return data["daily"]["temperature_2m_max"]
