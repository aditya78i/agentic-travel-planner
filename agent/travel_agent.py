from tools.flight_tool import search_flights
from tools.hotel_tool import recommend_hotel
from tools.places_tool import get_places
from tools.weather_tool import get_weather
from tools.budget_tool import estimate_budget


def generate_travel_plan(
    source: str,
    destination: str,
    days: int,
    latitude: float,
    longitude: float
) -> dict:
    """
    Agentic travel planner that creates an optimized itinerary.
    """

    # Step 1: Flight decision
    flight = search_flights(source, destination)
    if "error" in flight:
        return {"error": "Unable to find flights"}

    # Step 2: Hotel decision
    hotel = recommend_hotel(destination)
    if "error" in hotel:
        return {"error": "Unable to find hotels"}

    # Step 3: Discover places
    places = get_places(destination)
    if not places:
        return {"error": "No places found"}

    # Step 4: Weather forecast
    weather_forecast = get_weather(latitude, longitude)

    # Step 5: Budget estimation (SAFE)
    flight_price = flight.get("price", flight.get("cost", 0))
    hotel_price = hotel.get("price", hotel.get("cost", 0))

    budget = estimate_budget(
        flight_price=flight_price,
        hotel_price=hotel_price,
        days=days
    )

    # Step 6: Build day-wise itinerary (FIXED INDENTATION)
    itinerary = {}

    for day in range(days):
        itinerary[f"Day {day + 1}"] = {
            "place": places[day % len(places)].get("name", "Sightseeing"),
            "expected_weather": f"{weather_forecast[day]}°C"
        }

    # Final structured output
    return {
        "trip_summary": f"{days}-Day Trip from {source} to {destination}",
        "flight_selected": flight,
        "hotel_selected": hotel,
        "itinerary": itinerary,
        "budget_breakdown": budget
    }
