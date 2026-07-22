import streamlit as st
import joblib
import numpy as np

# Load the trained model and label encoder
model = joblib.load("crop_model.pkl")
label_encoder = joblib.load("label_encoder.pkl")

# App Title
st.title("🌱 Crop Recommendation System")

st.write("Enter the soil and weather details below to predict the recommended crop.")

# User Inputs
N = st.number_input("Nitrogen (N)", min_value=0, value=90)
P = st.number_input("Phosphorus (P)", min_value=0, value=42)
K = st.number_input("Potassium (K)", min_value=0, value=43)

temperature = st.number_input("Temperature (°C)", value=20.0)
humidity = st.number_input("Humidity (%)", value=82.0)
ph = st.number_input("Soil pH", value=6.5)
rainfall = st.number_input("Rainfall (mm)", value=202.0)

# Predict Button
if st.button("Predict Crop"):

    # Create input array
    input_data = np.array([[N, P, K, temperature, humidity, ph, rainfall]])

    # Predict
    prediction = model.predict(input_data)

    # Convert numeric prediction back to crop name
    crop = label_encoder.inverse_transform(prediction)

    # Display result
    st.success(f"🌾 Recommended Crop: {crop[0]}")

# Limitation Notice
st.markdown("---")
st.warning(
    "This application is intended as a decision-support tool. "
    "Recommendations are based on the training dataset and should be verified with local agricultural experts before making farming decisions."
)