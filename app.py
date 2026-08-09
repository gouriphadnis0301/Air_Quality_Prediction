
import streamlit as st
import numpy as np
import pickle
import os

# Load model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model.pkl")

with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)

st.title("🌍 Air Quality Prediction App")

st.write("Enter pollutant values")

pm25 = st.number_input("PM2.5", min_value=0.0)
pm10 = st.number_input("PM10", min_value=0.0)
no = st.number_input("NO", min_value=0.0)
no2 = st.number_input("NO2", min_value=0.0)
co = st.number_input("CO", min_value=0.0)
so2 = st.number_input("SO2", min_value=0.0)
o3 = st.number_input("O3", min_value=0.0)

if st.button("Predict"):
    data = np.array([[pm25, pm10, no, no2, co, so2, o3]])
    result = model.predict(data)

    st.success(f"Predicted AQI: {result[0]:.2f}")
