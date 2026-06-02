import streamlit as st

import google.genai as genai

google_api_key = st.secrets["google"]["api_key"]

client = genai.Client(api_key = google_api_key)

st.title("Hello Streamlit!")
st.text("A simple interactive app to collect your basic preference")

st.text("________________________________________________________________________________________")

st.text("User Details")

# Text input
name = st.text_input("Enter your name")
 
# Button interaction
if st.button("Greet me"):
    st.write(f"Hello, {name}!")
st.text("________________________________________________________________________________________")
# Choose a color
color = st.selectbox("Pick a color", ["Red", "Green", "Blue", "Purple"])
st.write(f"You chose: {color}")
 
# Simple slider
value = st.slider("Pick a number", 0, 100)
st.write(f"Number selected: {value}")

st.text("________________________________________________________________________________________")

st.text("Summary")
