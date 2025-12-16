import json


def get_places(city: str) -> list:
    """
    Fetch top places to visit in a city.
    """
    with open("data/places.json", "r", encoding="utf-8") as file:
        places = json.load(file)

    return [
        place for place in places
        if place["city"].lower() == city.lower()
    ]
