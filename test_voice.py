
from voice_output import text_to_speech

text = "Hello! I am your AI assistant. How can I help you today?"

audio = text_to_speech(text)

if audio:
    with open("test_audio.wav", "wb") as file:
        file.write(audio)

    print("Speech generated successfully!")
else:
    print("Speech generation failed.")
