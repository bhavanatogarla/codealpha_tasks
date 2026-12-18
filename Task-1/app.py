import streamlit as st
from deep_translator import MyMemoryTranslator

st.set_page_config(
    page_title="AI Language Translation Tool",
    page_icon="🌍"
)

LANGUAGES = {
    "English": "en-GB",
    "Telugu": "te-IN",
    "Hindi": "hi-IN",
    "Tamil": "ta-IN",
    "Kannada": "kn-IN",
    "Malayalam": "ml-IN",
    "Spanish": "es-ES",
    "French": "fr-FR",
    "German": "de-DE",
    "Japanese": "ja-JP",
    "Chinese": "zh-CN",
    "Arabic": "ar-SA",
    "Portuguese": "pt-PT",
    "Russian": "ru-RU"
}

st.title("🌍 AI Language Translation Tool")
st.write("Translate text from one language to another.")

text = st.text_area("Enter your text:")

col1, col2 = st.columns(2)

with col1:
    source = st.selectbox("From", list(LANGUAGES.keys()))

with col2:
    target = st.selectbox(
        "To",
        list(LANGUAGES.keys()),
        index=1
    )

if st.button("Translate", type="primary"):

    if not text.strip():
        st.warning("Please enter some text.")

    elif source == target:
        st.warning("Select two different languages.")

    else:
        try:
            translator = MyMemoryTranslator(
                source=LANGUAGES[source],
                target=LANGUAGES[target]
            )

            result = translator.translate(text)

            if result:
                st.subheader("Translated Text")
                st.success(result)
            else:
                st.error("No translation was returned. Please try again.")

        except Exception as e:
            st.error("Translation failed. Please try again later.")
            st.write("Error details:", e)

st.caption("AI Language Translation Tool | CodeAlpha Internship")
