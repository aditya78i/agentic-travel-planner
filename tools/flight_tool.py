import json


def normalize(text: str) -> str:
    return text.strip().lower()


def search_flights(source: str, destination: str) -> dict:
    """
    Search for the cheapest flight between source and destination.
    Falls back to cheapest available flight if exact route not found.
    """
    with open("data/flights.json", "r", encoding="utf-8") as file:
        flights = json.load(file)

    matching_flights = []

    for flight in flights:
        src = (
            flight.get("source")
            or flight.get("from")
            or flight.get("from_city")
            or flight.get("origin")
            or ""
        )

        dst = (
            flight.get("destination")
            or flight.get("to")
            or flight.get("to_city")
            or ""
        )

        if normalize(src) == normalize(source) and normalize(dst) == normalize(destination):
            matching_flights.append(flight)

    # ✅ Properly indented block
    if not matching_flights:
        cheapest_overall = min(
            flights,
            key=lambda x: x.get("price", x.get("cost", float("inf")))
        )
        cheapest_overall["note"] = "Exact route not found, showing best alternative"
        return cheapest_overall

    cheapest_flight = min(
        matching_flights,
        key=lambda x: x.get("price", x.get("cost", float("inf")))
    )
    return cheapest_flight
