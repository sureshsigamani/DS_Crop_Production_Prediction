import streamlit as st
import pandas as pd
import joblib

model = joblib.load("model.pkl")
df = pd.read_csv("cleaned.csv")

st.title("🌾 DS Crop Production Prediction")

year = st.selectbox("Year", sorted(df["Year"].unique()))
area_h = st.number_input("Area Harvested")
yield_val = st.number_input("Yield")

if st.button("Predict Production"):
    pred = model.predict([[area_h, yield_val, year]])[0]
    st.success(f"Predicted Production: {round(pred,2)} tons")