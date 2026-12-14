import streamlit as st
import joblib

st.title("Model Test")

model = joblib.load("personality_model.pkl")

st.success("✅ Model loaded successfully!")