import streamlit as st
import sklearn

st.title("Debug")

st.write("Scikit-Learn Version:")
st.write(sklearn.__version__)