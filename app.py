
import asyncio
import os
import tempfile
from pathlib import Path

import edge_tts
import streamlit as st


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Voice Studio",
    page_icon="🎙️",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ==========================================
# LANGUAGE AND VOICE SETTINGS
# ==========================================

VOICE_OPTIONS = {
    "English": {
        "Male": (
            "en-US-GuyNeural",
            "Guy - US English"
        ),
        "Female": (
            "en-US-JennyNeural",
            "Jenny - US English"
        ),
    },

    "Urdu": {
        "Male": (
            "ur-PK-AsadNeural",
            "Asad - Urdu Pakistan"
        ),
        "Female": (
            "ur-PK-UzmaNeural",
            "Uzma - Urdu Pakistan"
        ),
    },

    "Arabic": {
        "Male": (
            "ar-SA-HamedNeural",
            "Hamed - Arabic Saudi Arabia"
        ),
        "Female": (
            "ar-SA-ZariyahNeural",
            "Zariyah - Arabic Saudi Arabia"
        ),
    },
}


LANGUAGE_HINTS = {
    "English": "Enter or paste English text here...",
    "Urdu": "یہاں اردو متن لکھیں یا پیسٹ کریں...",
    "Arabic": "اكتب النص العربي هنا أو الصقه...",
}


# ==========================================
# CUSTOM DESIGN
# ==========================================

st.markdown(
    """
    <style>

    @import url(
    'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap'
    );

    :root {
        --gold: #D6AD60;
        --gold-light: #F2D69A;
        --bg: #090A0D;
        --panel: #12141A;
        --muted: #A6A8B0;
    }

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background:
          radial-gradient(
            circle at 12% 0%,
            rgba(214,173,96,.12),
            transparent 28%
          ),
          radial-gradient(
            circle at 90% 12%,
            rgba(214,173,96,.07),
            transparent 25%
          ),
          var(--bg);

        color: #F5F2EA;
    }

    .block-container {
        max-width: 1050px;
        padding-top: 2.2rem;
        padding-bottom: 3rem;
    }

    .hero {
        border: 1px solid rgba(214,173,96,.28);

        background: linear-gradient(
            135deg,
            rgba(214,173,96,.12),
            rgba(18,20,26,.96) 52%
        );

        border-radius: 24px;
        padding: 30px 32px;
        margin-bottom: 24px;

        box-shadow: 0 18px 55px rgba(0,0,0,.24);
    }

    .eyebrow {
        color: var(--gold-light);
        text-transform: uppercase;
        letter-spacing: .22em;
        font-size: .72rem;
        font-weight: 700;
    }

    .hero h1 {
        color: #FFF9EC;
        font-size: clamp(2.1rem, 5vw, 3.35rem);
        line-height: 1.08;
        margin: 12px 0 10px 0;
        font-weight: 800;
    }

    .hero p {
        color: #C5C2BA;
        font-size: 1rem;
        max-width: 650px;
        margin-bottom: 0;
    }

    .section-card {
        border: 1px solid rgba(214,173,96,.18);
        background: rgba(18,20,26,.82);
        border-radius: 18px;
        padding: 20px 22px 8px 22px;
        margin-bottom: 16px;
    }

    .section-title {
        color: var(--gold-light);
        font-weight: 700;
        font-size: 1.05rem;
        margin-bottom: 12px;
    }

    .small-note {
        color: #A6A8B0;
        font-size: .82rem;
    }

    div[data-testid="stTextArea"] textarea {
        background: #0D0F14 !important;
        color: #F5F2EA !important;
        border: 1px solid rgba(214,173,96,.28) !important;
        border-radius: 13px !important;
        line-height: 1.65;
    }

    div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
        background: #0D0F14;
        border-color: rgba(214,173,96,.30);
        border-radius: 11px;
    }

    .stButton > button,
    .stDownloadButton > button {

        background: linear-gradient(
            135deg,
            #E6C27B,
            #B98B3E
        );

        color: #17130B;
        border: 0;
        border-radius: 12px;
        font-weight: 800;
        min-height: 2.9rem;
        width: 100%;
        transition: .2s ease;
    }

    .stButton > button:hover,
    .stDownloadButton > button:hover {

        background: linear-gradient(
            135deg,
            #F3D99E,
            #D2A553
        );

        color: #100D07;
        border: 0;
        transform: translateY(-1px);
    }

    .stSlider [data-baseweb="slider"] div[role="slider"] {
        background: var(--gold);
    }

    div[data-testid="stAlert"] {
        border-radius: 12px;
    }

    footer {
        visibility: hidden;
    }

    #MainMenu {
        visibility: hidden;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ==========================================
# TEXT TO SPEECH ENGINE
# ==========================================

def generate_speech(
    text: str,
    voice_id: str,
    rate_percent: int
) -> bytes:

    """
    Generate MP3 audio using Microsoft Edge Neural TTS.
    """

    async def _generate(output_path):

        communicate = edge_tts.Communicate(
            text=text,
            voice=voice_id,
            rate=f"{rate_percent:+d}%"
        )

        await communicate.save(output_path)

    temp_path = None

    try:

        with tempfile.NamedTemporaryFile(
            suffix=".mp3",
            delete=False
        ) as tmp:

            temp_path = tmp.name

        asyncio.run(_generate(temp_path))

        return Path(temp_path).read_bytes()

    finally:

        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


# ==========================================
# HEADER
# ==========================================

st.markdown(
    """
    <div class="hero">

        <div class="eyebrow">
            Multilingual Text-to-Speech
        </div>

        <h1>AI Voice Studio</h1>

        <p>
            Turn written text into natural-sounding spoken audio.
            Choose English, Urdu, or Arabic, select a male or
            female neural voice, adjust the speaking pace,
            and download your MP3.
        </p>

    </div>
    """,
    unsafe_allow_html=True,
)


# ==========================================
# MAIN INTERFACE
# ==========================================

left, right = st.columns(
    [1.55, 1],
    gap="large"
)


# ==========================================
# TEXT SECTION
# ==========================================

with left:

    st.markdown(
        '<div class="section-card">'
        '<div class="section-title">'
        '01 · Your text'
        '</div>',
        unsafe_allow_html=True
    )

    language = st.selectbox(
        "Select language",
        list(VOICE_OPTIONS.keys()),
        index=0
    )

    text_input = st.text_area(
        "Text to convert",
        height=245,
        max_chars=5000,
        placeholder=LANGUAGE_HINTS[language],

        help=(
            "For best results, enter text written in "
            "your selected language. Maximum 5,000 characters."
        )
    )

    char_count = len(text_input)

    st.markdown(
        f"""
        <div class="small-note">
            {char_count:,} / 5,000 characters
        </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# VOICE SETTINGS
# ==========================================

with right:

    st.markdown(
        '<div class="section-card">'
        '<div class="section-title">'
        '02 · Voice settings'
        '</div>',
        unsafe_allow_html=True
    )

    gender = st.radio(
        "Voice type",
        ["Female", "Male"],
        horizontal=True
    )

    voice_id, voice_label = VOICE_OPTIONS[language][gender]

    st.text_input(
        "Selected neural voice",
        value=voice_label,
        disabled=True
    )

    rate = st.slider(
        "Speaking speed",
        min_value=-30,
        max_value=30,
        value=0,
        step=5,
        format="%d%%",

        help=(
            "Negative values slow down the speech. "
            "Positive values speed it up."
        )
    )

    st.markdown(
        """
        <p class="small-note">
            Neural voices are designed to sound more natural
            than basic robotic text-to-speech voices.
            Voice pronunciation depends on the selected language.
        </p>
        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# GENERATE AUDIO
# ==========================================

st.markdown(
    '<div class="section-card">'
    '<div class="section-title">'
    '03 · Generate audio'
    '</div>',
    unsafe_allow_html=True
)

generate_clicked = st.button(
    "Generate Voice",
    type="primary",
    use_container_width=True
)

st.markdown(
    """
    <p class="small-note">
        An internet connection is required.
        Edge TTS does not require an API key, but the
        online service may occasionally be unavailable
        or rate-limited.
    </p>
    </div>
    """,
    unsafe_allow_html=True
)


# ==========================================
# AUDIO GENERATION PROCESS
# ==========================================

if generate_clicked:

    if not text_input.strip():

        st.warning(
            "Please enter some text before generating audio."
        )

    elif len(text_input.strip()) > 5000:

        st.error(
            "Text is too long. Maximum limit is 5,000 characters."
        )

    else:

        try:

            with st.spinner(
                "Generating your natural-sounding voice..."
            ):

                audio_bytes = generate_speech(
                    text_input.strip(),
                    voice_id,
                    rate
                )

            if not audio_bytes:

                st.error(
                    "The speech service returned an empty audio file."
                )

            else:

                st.session_state["generated_audio"] = audio_bytes

                st.session_state["generated_language"] = language

                st.session_state["generated_voice"] = voice_label

                st.session_state["generated_rate"] = rate

                st.success(
                    "Audio generated successfully!"
                )

        except Exception as exc:

            st.error(
                "Audio generation failed. Check your internet "
                "connection and try again."
            )

            with st.expander(
                "Technical error details"
            ):

                st.code(str(exc))


# ==========================================
# AUDIO PLAYER AND DOWNLOAD
# ==========================================

if st.session_state.get("generated_audio"):

    st.markdown(
        "### Your Generated Voice"
    )

    st.caption(
        f'{st.session_state.get("generated_language", "")} · '
        f'{st.session_state.get("generated_voice", "")} · '
        f'Speed {st.session_state.get("generated_rate", 0):+d}%'
    )

    audio = st.session_state["generated_audio"]

    st.audio(
        audio,
        format="audio/mp3"
    )

    st.download_button(
        "Download MP3",

        data=audio,

        file_name=(
            f"ai_voice_"
            f"{st.session_state.get('generated_language', 'audio').lower()}"
            f".mp3"
        ),

        mime="audio/mpeg",

        use_container_width=True
    )


# ==========================================
# FOOTER
# ==========================================

st.markdown(
    """
    <div style="
        text-align:center;
        margin-top:34px;
        color:#77746D;
        font-size:.78rem;
    ">
        AI VOICE STUDIO · Built with Python and Streamlit
    </div>
    """,
    unsafe_allow_html=True
)
