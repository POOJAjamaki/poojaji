import html
import pykakasi
import streamlit as st

# Initialize Japanese converter
kks = pykakasi.kakasi()

# Page configuration
st.set_page_config(
    page_title="Japanese Kanji to Hiragana & Ruby Translator",
    page_icon="🇯🇵",
    layout="centered",
)

# Application title
st.title("🇯🇵 Japanese Kanji to Hiragana & Ruby Translator")

st.write(
    "Convert Japanese text into Ruby (Furigana) text and space-separated"
    " Hiragana."
)

st.divider()

# Input section
st.subheader("Enter Japanese Text")

text = st.text_area(
    "Japanese word or sentence",
    placeholder="Example: 今日は学校に行きます",
    height=150,
)


# Helper function to check if text contains Kanji
def contains_kanji(word):
    return any("\u4e00" <= char <= "\u9fff" for char in word)


# Translation function
def convert_japanese(japanese_text):
    result = kks.convert(japanese_text)

    # 1. スペース区切りのひらがな（改行は維持）
    spaced_hira_parts = []
    for item in result:
        hira = item["hira"]
        if hira == "\n":
            spaced_hira_parts.append("\n")
        elif hira.strip():
            spaced_hira_parts.append(hira)

    # 改行前後の不要なスペースを整えつつ結合
    spaced_hiragana = " ".join(spaced_hira_parts).replace(" \n ", "\n")

    # 2. ルビ付きHTMLの生成（漢字を含む単語にのみふりがなを付与）
    ruby_html_parts = []
    for item in result:
        orig = item["orig"]
        hira = item["hira"]

        if orig == "\n":
            ruby_html_parts.append("<br>")
        elif contains_kanji(orig) and orig != hira:
            safe_orig = html.escape(orig)
            safe_hira = html.escape(hira)
            ruby_html_parts.append(
                f"<ruby>{safe_orig}<rt>{safe_hira}</rt></ruby>"
            )
        else:
            ruby_html_parts.append(html.escape(orig))

    ruby_html = "".join(ruby_html_parts)

    return spaced_hiragana, ruby_html


# Convert button
if st.button("Convert Text", type="primary"):

    if not text.strip():
        st.warning("Please enter a Japanese word or sentence.")

    else:
        try:
            spaced_hiragana, ruby_html = convert_japanese(text.strip())

            st.success("Conversion completed successfully!")

            # 1. ルビ付き表示 (Ruby / Furigana)
            st.subheader("With Ruby (Furigana)")
            st.markdown(
                f"""
                <div style="font-size: 1.5rem; line-height: 2.5; padding: 15px; border: 1px solid #ddd; border-radius: 8px; background-color: #fafafa; color: #111;">
                    {ruby_html}
                </div>
                """,
                unsafe_allow_html=True,
            )

            # 2. スペース区切りひらがな (Space-separated Hiragana)
            st.subheader("Space-Separated Hiragana")
            st.code(spaced_hiragana, language=None)

            # Download buttons
            col1, col2 = st.columns(2)
            with col1:
                st.download_button(
                    label="Download Hiragana (.txt)",
                    data=spaced_hiragana,
                    file_name="hiragana_spaced.txt",
                    mime="text/plain",
                )
            with col2:
                st.download_button(
                    label="Download Ruby HTML (.html)",
                    data=ruby_html,
                    file_name="ruby_text.html",
                    mime="text/html",
                )

        except Exception as error:
            st.error(f"An error occurred: {error}")

st.divider()

st.caption(
    "Japanese Kanji to Hiragana & Ruby Translator | "
    "Built with Python, Streamlit and pykakasi"
)
