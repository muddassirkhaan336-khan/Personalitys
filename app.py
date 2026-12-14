import streamlit as st
import joblib

st.title("Model Test")

try:
    model = joblib.load("personality_model.pkl")
    st.success("Model loaded successfully")
except Exception as e:
    st.error(str(e))