
import pyttsx3
import tempfile
import os


def text_to_speech(text):
    """
    Convert text into speech and return audio bytes.
    Uses local text-to-speech without an external API.
    """

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".wav"
        ) as temp_audio:
            temp_path = temp_audio.name

        engine = pyttsx3.init()
        engine.setProperty("rate", 170)

        engine.save_to_file(text, temp_path)
        engine.runAndWait()
        engine.stop()

        with open(temp_path, "rb") as audio_file:
            audio_bytes = audio_file.read()

        return audio_bytes

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
