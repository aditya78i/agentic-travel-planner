import streamlit as st
from agent.travel_agent import generate_travel_plan

st.set_page_config(page_title="Agentic AI Travel Planner", layout="centered")

st.title("✈️ Agentic AI Travel Planning Assistant")
st.write("Plan your trip using an AI-powered travel agent")

# User inputs
source = st.text_input("Source City", "Delhi")
destination = st.text_input("Destination City", "Goa")
days = st.slider("Number of Days", 1, 7, 3)

latitude = st.number_input("Destination Latitude", value=15.2993)
longitude = st.number_input("Destination Longitude", value=74.1240)

if st.button("Generate Travel Plan"):
    with st.spinner("Planning your trip..."):
        result = generate_travel_plan(
            source=source,
            destination=destination,
            days=days,
            latitude=latitude,
            longitude=longitude
        )

    if "error" in result:
        st.error(result["error"])
    else:
        st.success("Trip planned successfully 🎉")

        st.subheader("📌 Trip Summary")
        st.write(result["trip_summary"])

        st.subheader("✈️ Flight Selected")
        st.json(result["flight_selected"])

        st.subheader("🏨 Hotel Selected")
        st.json(result["hotel_selected"])

        st.subheader("🗓️ Day-wise Itinerary")
        st.json(result["itinerary"])

        st.subheader("💰 Budget Breakdown")
        st.json(result["budget_breakdown"])
