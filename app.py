import streamlit as st
import google.generativeai as genai

genai.configure(api_key="AIzaSyAqhx1rfL1QcMZ-I1NG22OgdEZYFXz8PpM")

model = genai.GenerativeModel("gemini-pro")

st.title("My AI App")

prompt = st.text_input("Ask something:")

if st.button("Generate"):
    response = model.generate_content(prompt)
    st.write(response.text)