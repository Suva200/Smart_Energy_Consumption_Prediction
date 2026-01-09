import streamlit as st
import pandas as pd
import joblib

# -----------------------------
# Load trained model
# -----------------------------
model = joblib.load("best_energy_model.pkl")

# -----------------------------
# Mapping function for Time of Day
# -----------------------------
def map_time_of_day_to_hour(time_of_day):
    if time_of_day.startswith("Morning"):
        return 8       # midpoint of 5-11
    elif time_of_day.startswith("Afternoon"):
        return 13      # midpoint of 12-14
    elif time_of_day.startswith("Evening"):
        return 16      # midpoint of 15-18
    elif time_of_day.startswith("Night"):
        return 20      # midpoint of 19-22
    elif time_of_day.startswith("Midnight"):
        return 0       # 23-0
    elif time_of_day.startswith("Early Morning"):
        return 3       # 1-4

# -----------------------------
# App Title
# -----------------------------
st.set_page_config(page_title="Energy Consumption Predictor", layout="centered")
st.title("🏠 Smart Energy Consumption Predictor")
st.write("Predict appliance energy consumption using a trained Random Forest model.")

# -----------------------------
# User Inputs
# -----------------------------
st.subheader("Enter Appliance & Household Details")

appliance_type = st.selectbox(
    "Appliance Type",
    [
        "Fridge",
        "Oven",
        "Dishwasher",
        "Heater",
        "Microwave",
        "Air Conditioning",
        "Computer"
    ]
)

season = st.selectbox(
    "Season",
    ["Spring", "Summer", "Fall", "Winter"]
)

time_of_day = st.selectbox(
    "Time of Day",
    [
        "Early Morning (1 am - 4 am)",
        "Morning (5 am - 11 am)",
        "Afternoon (12 pm - 2 pm)",
        "Evening (3 pm - 6 pm)",
        "Night (7 pm - 10 pm)",
        "Midnight (11 pm - 12 am)"
    ]
)

outdoor_temp = st.number_input(
    "Outdoor Temperature (°C)",
    min_value=-20.0,
    max_value=50.0,
    value=20.0
)

household_size = st.slider("Household Size", 1, 10, 3)

# -----------------------------
# Map Time of Day to Hour
# -----------------------------
hour = map_time_of_day_to_hour(time_of_day)

# -----------------------------
# Create Input DataFrame
# -----------------------------
input_data = pd.DataFrame({
    "Appliance Type": [appliance_type],
    "Season": [season],
    "Hour": [hour],  # numeric value for model
    "Outdoor Temperature (°C)": [outdoor_temp],
    "Household Size": [household_size]
})

# -----------------------------
# Prediction
# -----------------------------
if st.button("🔮 Predict Energy Consumption"):
    prediction = model.predict(input_data)[0]
    st.success(f"⚡ Predicted Energy Consumption: **{prediction:.2f} kWh**")

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.caption("Model: Tuned Random Forest | Built with Streamlit")
