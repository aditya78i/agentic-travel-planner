def estimate_budget(flight_price: int, hotel_price: int, days: int) -> dict:
    """
    Estimate total trip budget.
    """
    food_and_transport = 800 * days

    return {
        "flight_cost": flight_price,
        "hotel_cost": hotel_price * days,
        "food_and_transport": food_and_transport,
        "total_cost": flight_price + (hotel_price * days) + food_and_transport
    }
