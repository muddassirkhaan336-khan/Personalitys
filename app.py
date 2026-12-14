import streamlit as st
import os

st.title("Debug App")

st.write("Files in Repository:")

st.write(os.listdir())