from agent.travel_agent import generate_travel_plan

result = generate_travel_plan(
    source="Delhi",
    destination="Goa",
    days=3,
    latitude=15.2993,
    longitude=74.1240
)

print(result)
