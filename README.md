# AI Voice Studio

A Streamlit text-to-speech app for English, Urdu (Pakistan), and Arabic (Saudi Arabia), with male and female voices.

## Features

- English, Urdu, and Arabic
- Male and female neural voices
- Adjustable speaking speed
- In-browser MP3 playback
- MP3 download
- No API key required

## Run locally

1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (recommended).
4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the app:

   ```bash
   streamlit run app.py
   ```

6. Open the local URL printed by Streamlit, usually http://localhost:8501.

## Deploy on Streamlit Community Cloud

1. Create a new GitHub repository.
2. Upload `app.py`, `requirements.txt`, and this `README.md` to the repository root.
3. Open https://share.streamlit.io/ and sign in with GitHub.
4. Select **Create app**, choose the repository and branch, and set the main file path to `app.py`.
5. Deploy. No secrets or API key are required.

## Important service notes

This app uses the Edge TTS online speech service through the `edge-tts` Python package. It does not run a speech model locally. An internet connection is required for each new generation. The service is free to use through this package but is not a guaranteed SLA-backed API; availability, voice IDs, rate limits, and terms can change. If generation fails, retry later.

For best pronunciation, select the language matching the text. The selected voices are:
- English: `en-US-GuyNeural`, `en-US-JennyNeural`
- Urdu: `ur-PK-AsadNeural`, `ur-PK-UzmaNeural`
- Arabic: `ar-SA-HamedNeural`, `ar-SA-ZariyahNeural`

## Limits

- Maximum input: 5,000 characters per conversion.
- Output format: MP3.
- This is text-to-speech, not a conversational voice assistant: it does not listen to microphone input or answer spoken questions.
