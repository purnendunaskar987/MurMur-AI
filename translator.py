import os

import streamlit as st
from google import genai

api_key = os.getenv("GOOGLE_API_KEY")
client = genai.Client(api_key=api_key) if api_key else None

st.title("MurMur AI")
st.write("Welcome to MurMur AI, your personal AI assistant for translating text between languages. Please enter the text you would like to translate and select the target language.")
text = st.text_area("Enter text to translate", height=150)
language = st.selectbox("Select target language", ["English", "Spanish", "French", "German", "Chinese"])
if st.button("Translate"):
    if not api_key:
        st.error("Google API key is missing. Set the GOOGLE_API_KEY environment variable.")
    elif text.strip() == "":
        st.error("Please enter some text to translate.")
    else:
        with st.spinner("Translating..."):
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=f"Translate the following text to {language}: {text}",
            )
        st.subheader("Translated Text")
        st.write(response.text)