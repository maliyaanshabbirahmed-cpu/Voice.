
import os
import tempfile
import streamlit as st
from libra_tts import LibraTTS

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Voice Studio",
    page_icon="🎙️",
    layout="wide"
)

# ---------------- DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background: #080808;
    color: #F5F5F5;
}

.block-container {
    max-width: 1050px;
    padding-top: 3rem;
}

.hero {
    text-align: center;
    padding: 45px 20px 35px;
}

.eyebrow {
    color: #D6AD55;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 3px;
    text-transform: uppercase;
}

.hero h1 {
    color: #E8C36A;
    font-size: 48px;
    font-weight: 800;
    margin: 12px 0;
}

.hero p {
    color: #B8B8B8;
    font-size: 17px;
    max-width: 650px;
    margin: auto;
    line-height: 1.7;
}

.panel {
    background: #141414;
    border: 1px solid #383024;
    border-radius: 15px;
    padding: 25px;
    margin-bottom: 20px;
}

.stButton > button {
    background: linear-gradient(90deg, #B88A32, #E8C36A);
    color: #080808;
    border: none;
    border-radius: 10px;
    font-weight: 800;
    height: 48px;
    width: 100%;
}

.stButton > button:hover {
    background: #F1D58A;
    color: #000000;
    border: none;
}

label, .stMarkdown, p {
    color: #EEEEEE;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <div class="eyebrow">
        Multilingual Text-to-Speech
    </div>

    <h1>AI Voice Studio</h1>

    <p>
        Turn written text into natural-sounding spoken audio.
        Choose English, Urdu, or Arabic, select a voice profile,
        adjust the speaking style and download your audio.
    </p>
</div>
""", unsafe_allow_html=True)

# ---------------- MODEL ----------------

@st.cache_resource(show_spinner="Loading Hugging Face voice model...")
def load_model():
    return LibraTTS()

# ---------------- VOICES ----------------

VOICES = {
    "Nina": "nina",
    "Sofia": "sofia",
    "Aliya": "aliya",
    "Maya": "maya",
    "Omar": "omar",
    "Jon": "jon",
    "Bob": "bob",
    "Sam": "sam",
}

STYLES = [
    "warm",
    "calm",
    "cheerful",
    "serious",
    "tender",
    "documentary",
    "whispering",
    "dramatic",
]

LANGUAGES = {
    "English": "en",
    "Urdu (Pakistan)": "ur",
    "Arabic": "ar",
}

# ---------------- MAIN UI ----------------

st.markdown('<div class="panel">', unsafe_allow_html=True)

st.subheader("Speech Settings")

col1, col2 = st.columns(2)

with col1:
    language = st.selectbox(
        "Select Language",
        list(LANGUAGES.keys())
    )

    voice_name = st.selectbox(
        "Select Voice Profile",
        list(VOICES.keys())
    )

with col2:
    style = st.selectbox(
        "Speaking Style",
        STYLES,
        index=0
    )

    speed = st.selectbox(
        "Speaking Speed",
        ["Slow", "Normal", "Fast"],
        index=1
    )

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- TEXT INPUT ----------------

st.markdown('<div class="panel">', unsafe_allow_html=True)

st.subheader("Your Text")

text_input = st.text_area(
    "Enter the text you want to convert into speech:",
    height=200,
    placeholder="Write your English, Urdu, or Arabic text here...",
    label_visibility="collapsed"
)

st.caption("Use the correct writing system for your selected language. Roman Urdu is not supported.")

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- GENERATE SPEECH ----------------

if st.button("Generate Voice", use_container_width=True):

    if not text_input.strip():
        st.warning("Please enter some text first.")

    elif len(text_input) > 5000:
        st.warning("Please keep your text under 5,000 characters.")

    else:
        try:
            with st.spinner("Generating natural speech..."):

                model = load_model()

                voice = VOICES[voice_name]
                language_code = LANGUAGES[language]

                # Libra TTS supports slow and fast pace.
                # Normal uses the model's default pace.
                if speed == "Normal":
                    audio = model.synthesize(
                        text_input,
                        voice=voice,
                        style=style,
                        lang=language_code
                    )
                else:
                    pace = speed.lower()

                    audio = model.synthesize(
                        text_input,
                        voice=voice,
                        style=style,
                        pace=pace,
                        lang=language_code
                    )

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".wav"
                ) as temp_file:
                    audio_path = temp_file.name

                model.save(audio_path, audio)

            st.success("Speech generated successfully.")

            with open(audio_path, "rb") as audio_file:
                audio_bytes = audio_file.read()

            st.subheader("Your Generated Voice")

            st.audio(audio_bytes, format="audio/wav")

            st.download_button(
                label="Download Audio",
                data=audio_bytes,
                file_name="ai_voice_studio.wav",
                mime="audio/wav",
                use_container_width=True
            )

            os.remove(audio_path)

        except Exception as error:
            st.error(f"Speech generation failed: {error}")
            st.info(
                "Check your installed dependencies and "
                "Streamlit Cloud logs."
            )

# ---------------- FOOTER ----------------

st.markdown("""
<div style="
    text-align:center;
    color:#777;
    padding:35px 0 15px;
    border-top:1px solid #29231A;
    margin-top:40px;
">
    AI Voice Studio · Powered by Hugging Face Libra-TTS
</div>
""", unsafe_allow_html=True)
