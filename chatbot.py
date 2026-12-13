
# ==========================================
# 1. IMPORTS
# ==========================================

import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types


# ==========================================
# 2. ENVIRONMENT CONFIGURATION
# ==========================================

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY not found. Check your .env file."
    )


# ==========================================
# 3. GEMINI CLIENT
# ==========================================

client = genai.Client(api_key=api_key)

MODEL_NAME = "gemini-3.8-flash"


# ==========================================
# 4. SYSTEM PROMPT
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

PROMPT_PATH = BASE_DIR / "prompts" / "system_prompt.txt"

with open(PROMPT_PATH, "r", encoding="utf-8") as file:
    SYSTEM_PROMPT = file.read()


# ==========================================
# 5. CHATBOT RESPONSE FUNCTION
# ==========================================

def get_response(question, history=None, temperature=0.7, model_name=None):

    try:
        contents = []

        if history:
            for message in history:

                role = (
                    "user"
                    if message["role"] == "user"
                    else "model"
                )

                contents.append(
                    types.Content(
                        role=role,
                        parts=[
                            types.Part.from_text(
                                text=message["content"]
                            )
                        ]
                    )
                )

        contents.append(
            types.Content(
                role="user",
                parts=[
                    types.Part.from_text(text=question)
                ]
            )
        )

        config = types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=temperature
        )

        selected_model=model_name or MODEL_NAME
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=contents,
            config=config
        )

        if not response.text:
            return None, "The AI returned an empty response. Please try again."

        return response.text, None

    except Exception as e:

        error_message = str(e)

        print(f"Gemini API Error: {error_message}")

        if "429" in error_message:
            return None, (
                "API quota exceeded. Please try again after your quota resets."
            )

        elif "503" in error_message:
            return None, (
                "Gemini is currently experiencing high demand. "
                "Please try again later."
            )

        elif "504" in error_message:
            return None, (
                "The request timed out. Please try again."
            )

        else:
            return None, (
                "Unable to generate a response. Please try again later."
            )
