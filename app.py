import streamlit as st
import numpy as np
import pickle

# Load model
model = pickle.load(open("model.pkl", "rb"))

st.title("🌍 Air Quality Prediction App")

st.write("Enter pollutant values")

pm25 = st.number_input("PM2.5", 0.0)
pm10 = st.number_input("PM10", 0.0)
no = st.number_input("NO", 0.0)
no2 = st.number_input("NO2", 0.0)
co = st.number_input("CO", 0.0)
so2 = st.number_input("SO2", 0.0)
o3 = st.number_input("O3", 0.0)

if st.button("Predict"):
    data = np.array([[pm25, pm10, no, no2, co, so2, o3]])
    result = model.predict(data)
    st.success(f"Predicted AQI: {result[0]}")
