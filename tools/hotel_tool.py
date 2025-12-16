import json


def recommend_hotel(city: str) -> dict:
    """
    Recommend the best available hotel in a given city.
    Uses rating if available, otherwise falls back to cheapest hotel.
    """
    with open("data/hotels.json", "r", encoding="utf-8") as file:
        hotels = json.load(file)

    city_hotels = [
        hotel for hotel in hotels
        if (
            hotel.get("city")
            or hotel.get("location")
            or hotel.get("place")
            or ""
        ).lower() == city.lower()
    ]

    if not city_hotels:
        return {"error": "No hotels found"}

    # Prefer hotels with rating
    rated_hotels = [h for h in city_hotels if "rating" in h]

    if rated_hotels:
        best_hotel = max(rated_hotels, key=lambda x: x.get("rating", 0))
        return best_hotel

    # Fallback: cheapest hotel
    cheapest_hotel = min(city_hotels, key=lambda x: x.get("price", float("inf")))
    cheapest_hotel["note"] = "Rating not available, selected cheapest option"
    return cheapest_hotel
