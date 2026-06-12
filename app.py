import streamlit as st
from deep_translator import GoogleTranslator

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Language Translator",
    page_icon="🌍",
    layout="centered"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

.main {
    background-color: #0E1117;
}

h1 {
    text-align: center;
    color: white;
    font-size: 50px !important;
}

.stTextArea textarea {
    background-color: #262730;
    color: white;
    border-radius: 10px;
}

.stSelectbox div[data-baseweb="select"] {
    background-color: #262730;
    border-radius: 10px;
}

div.stButton > button {
    width: 100%;
    border-radius: 10px;
    height: 3em;
    font-size: 18px;
    background: linear-gradient(to right, #4facfe, #00f2fe);
    color: white;
    border: none;
}

div.stButton > button:hover {
    background: linear-gradient(to right, #43e97b, #38f9d7);
    color: black;
}

.footer {
    text-align: center;
    margin-top: 50px;
    color: gray;
    font-size: 14px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("🌍 Translator App")
st.sidebar.write("AI Powered Language Translator")

st.sidebar.markdown("---")

st.sidebar.info("""
### Features
✅ Multi-language Translation  
✅ Fast & Accurate   
""")

# ---------------- TITLE ----------------
st.title("🌍 AI Language Translator")

st.write(
    "Translate text into multiple languages instantly using AI."
)

# ---------------- LANGUAGES ----------------
languages = {
    "English": "en",
    "Hindi": "hi",
    "Gujarati": "gu",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja",
    "Chinese": "zh-CN"
}

# ---------------- INPUT ----------------
text = st.text_area(
    "📝 Enter Text",
    placeholder="Type something here..."
)

# ---------------- COLUMNS ----------------
col1, col2 = st.columns(2)

with col1:
    source_lang = st.selectbox(
        "🌐 Source Language",
        list(languages.keys())
    )

with col2:
    target_lang = st.selectbox(
        "🎯 Target Language",
        list(languages.keys())
    )

# ---------------- TRANSLATE BUTTON ----------------
if st.button("🚀 Translate Now"):

    if text:

        translated = GoogleTranslator(
            source=languages[source_lang],
            target=languages[target_lang]
        ).translate(text)

        st.success("✅ Translation Completed!")

        st.markdown("## 📄 Translated Text")

        st.code(translated, language=None)

        # Copy Button Trick
        st.caption("💡 Copy the translated text above.")

    else:
        st.warning("⚠ Please enter some text.")

# ---------------- FOOTER ----------------
st.markdown("""
<div class="footer">
Made with ❤️ by Riddhi Sadhu
</div>
""", unsafe_allow_html=True)