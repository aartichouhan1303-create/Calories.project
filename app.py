import streamlit as st
import pandas as pd
import joblib

# Load Model
model = joblib.load("calories_model.pkl")

st.set_page_config(page_title="Calories Burn Prediction", layout="centered")

st.title("🔥 Calories Burn Prediction App")

st.write("Enter the details below to predict calories burned.")

# Inputs
gender = st.selectbox("Gender", ["male", "female"])
age = st.number_input("Age", min_value=1, max_value=100, value=25)
height = st.number_input("Height (cm)", min_value=100.0, max_value=250.0, value=170.0)
weight = st.number_input("Weight (kg)", min_value=20.0, max_value=200.0, value=70.0)
duration = st.number_input("Duration (minutes)", min_value=1.0, max_value=300.0, value=30.0)
heart_rate = st.number_input("Heart Rate", min_value=40.0, max_value=220.0, value=90.0)
body_temp = st.number_input("Body Temperature (°C)", min_value=35.0, max_value=45.0, value=37.5)

# Encode Gender
gender = 0 if gender == "male" else 1

if st.button("Predict Calories"):
    
    input_data = pd.DataFrame({
        "Gender": [gender],
        "Age": [age],
        "Height": [height],
        "Weight": [weight],
        "Duration": [duration],
        "Heart_Rate": [heart_rate],
        "Body_Temp": [body_temp]
    })

    prediction = model.predict(input_data)

    st.success(f"🔥 Estimated Calories Burned: {prediction[0]:.2f}")