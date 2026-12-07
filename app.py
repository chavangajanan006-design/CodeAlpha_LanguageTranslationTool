
import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(
    page_title="Language Translator",
    page_icon="🌐"
)

st.title("🌐 Language Translation Tool")
st.write("Translate text into different languages easily.")

languages = {
    "English": "en",
    "Hindi": "hi",
    "Marathi": "mr",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja",
    "Arabic": "ar",
    "Chinese": "zh-CN"
}

source = st.selectbox(
    "Source Language", list(languages.keys())
)

target = st.selectbox(
    "Target Language", list(languages.keys())
)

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

            if result:
                st.subheader("Translated Text")
                st.text_area(
                    "Result",
                    value=result,
                    height=120
                )
                st.success("Translation successful!")

            else:
                st.error("No translation was returned.")

        except Exception as e:
            st.error("Translation failed.")
            st.write("Error details:", str(e))

st.caption("Developed for CodeAlpha AI Internship")
