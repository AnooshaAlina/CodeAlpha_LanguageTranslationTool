import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import io

st.set_page_config(page_title="🌐 Language Translator", layout="centered")
st.title("🌐 Language Translator")

# Supported languages
languages = {
    "English": "en", "Urdu": "ur", "French": "fr",
    "Spanish": "es", "German": "de", "Arabic": "ar",
    "Turkish": "tr", "Finnish": "fi"
}

# Initialize session state
if "input_text" not in st.session_state: st.session_state.input_text = ""
if "output_text" not in st.session_state: st.session_state.output_text = ""
if "source_lang_name" not in st.session_state: st.session_state.source_lang_name = "Detect"
if "target_lang_name" not in st.session_state: st.session_state.target_lang_name = "English"

# --- UI Layout ---
col1, col2, col3 = st.columns([4, 1, 4])
with col1:
    source_options = ["Detect"] + list(languages.keys())
    st.session_state.source_lang_name = st.selectbox("From:", source_options, 
        index=source_options.index(st.session_state.source_lang_name))
with col2:
    st.write("##")
    if st.button("🔄") and st.session_state.source_lang_name != "Detect":
        st.session_state.source_lang_name, st.session_state.target_lang_name = st.session_state.target_lang_name, st.session_state.source_lang_name
        st.session_state.input_text, st.session_state.output_text = st.session_state.output_text, st.session_state.input_text
        st.rerun()
with col3:
    st.session_state.target_lang_name = st.selectbox("To:", list(languages.keys()), 
        index=list(languages.keys()).index(st.session_state.target_lang_name))

st.session_state.input_text = st.text_area("Enter text:", value=st.session_state.input_text, height=150)

if st.button("Translate", type="primary"):
    if st.session_state.input_text.strip():
        with st.spinner("Translating..."):
            src_code = 'auto' if st.session_state.source_lang_name == "Detect" else languages[st.session_state.source_lang_name]
            res = GoogleTranslator(source=src_code, target=languages[st.session_state.target_lang_name]).translate(st.session_state.input_text)
            st.session_state.output_text = res
            st.rerun()

# --- Display Output & TTS ---
if st.session_state.output_text:
    st.subheader("Translation:")
    st.info(st.session_state.output_text)
    
    # Text-to-Speech Feature (Optional Requirement)
    try:
        tts = gTTS(text=st.session_state.output_text, lang=languages[st.session_state.target_lang_name])
        fp = io.BytesIO()
        tts.write_to_fp(fp)
        st.audio(fp, format='audio/mp3')
    except Exception as e:
        st.error("Audio generation not supported for this language.")