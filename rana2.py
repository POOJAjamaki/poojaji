
import streamlit as st
import pykakasi

# Initialize Japanese converter
kks = pykakasi.kakasi()

# Page configuration
st.set_page_config(
    page_title="Japanese Kanji to Hiragana Translator",
    page_icon="🇯🇵",
    layout="centered"
)

# Application title
st.title("🇯🇵 Japanese Kanji to Hiragana Translator")

st.write(
    "Convert Japanese Kanji, Katakana, and sentences "
    "into Hiragana easily."
)

st.divider()

# Input section
st.subheader("Enter Japanese Text")

text = st.text_area(
    "Japanese word or sentence",
    placeholder="Example: 今日は学校に行きます",
    height=150
)

# Translation function
def translate_to_hiragana(japanese_text):
    result = kks.convert(japanese_text)

    hiragana = "".join(
        item["hira"] for item in result
    )

    return hiragana


# Convert button
if st.button("Convert to Hiragana", type="primary"):

    if not text.strip():
        st.warning("Please enter a Japanese word or sentence.")

    else:
        try:
            hiragana = translate_to_hiragana(text.strip())

            st.success("Translation completed successfully!")

            # Original Japanese
            st.subheader("Original Japanese")
            st.text(text)

            # Hiragana result
            st.subheader("Hiragana Translation")
            st.code(hiragana, language=None)

            # Download result
            st.download_button(
                label="Download Translation",
                data=hiragana,
                file_name="hiragana_translation.txt",
                mime="text/plain"
            )

        except Exception as error:
            st.error(f"An error occurred: {error}")


st.divider()

st.caption(
    "Japanese Kanji to Hiragana Translator | "
    "Built with Python, Streamlit and pykakasi"
)
