
import whisper
import tempfile
import os
import streamlit as st

@st.cache_resource
def load_whisper_model():
    return whisper.load_model("base")

def transcribe_audio(audio_file):

    model = load_whisper_model()

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".wav"
        ) as temp_audio:

            temp_audio.write(audio_file.getvalue())
            temp_path = temp_audio.name

        result = model.transcribe(temp_path)

        return result["text"].strip()

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)