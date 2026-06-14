import streamlit as st
from deep_translator import GoogleTranslator

st.title("🌍 Language Translation Tool")

text = st.text_area("Enter Text")

languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Tamil": "ta",
    "Japanese": "ja"
}

source = st.selectbox("Source Language", languages.keys())
target = st.selectbox("Target Language", languages.keys())

if st.button("Translate"):

    if text.strip() != "":

        translated = GoogleTranslator(
            source=languages[source],
            target=languages[target]
        ).translate(text)

        st.subheader("Translated Text")
        st.success(translated)

        st.success(translated)

        st.download_button(
             "Copy Translation",
             translated,
             file_name="translation.txt"
        )

    else:
        st.warning("Please enter text")