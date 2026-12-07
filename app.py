
import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(page_title="Language Translator", page_icon="🌐")

st.title("🌐 Language Translation Tool")
st.write("Translate text into different languages easily.")

languages = {
    "English": "english",
    "Hindi": "hindi",
    "Marathi": "marathi",
    "French": "french",
    "German": "german",
    "Spanish": "spanish",
    "Japanese": "japanese",
    "Arabic": "arabic",
    "Chinese": "chinese (simplified)"
}

source = st.selectbox("Source Language", list(languages.keys()))
target = st.selectbox("Target Language", list(languages.keys()))

text = st.text_area("Enter your text here")

if st.button("Translate"):
    if not text.strip():
        st.warning("Please enter some text.")
    elif source == target:
        st.warning("Choose different languages.")
    else:
        try:
            translator = GoogleTranslator(
                source=languages[source],
                target=languages[target]
            )
            result = translator.translate(text)

            st.subheader("Translated Text")
            st.text_area("Result", value=result)

        except Exception:
            st.error("Translation failed. Please check your internet connection.")

st.caption("Developed for CodeAlpha AI Internship")
