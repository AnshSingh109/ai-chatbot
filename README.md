# AI Chatbot

A beginner-friendly AI chatbot built with **Python**, **Streamlit**, and
the **Google Gemini API**. The application provides a chat interface,
keeps conversation context during the current Streamlit session, and
uses a customizable system prompt to guide the assistant’s responses.

## Features

### Beginner version

- Chat with an AI assistant through a Streamlit web interface.
- Generate responses using the Google Gemini API.
- Maintain conversation context during the current session.
- Customize assistant behaviour through a system prompt.
- Display example prompts on the welcome screen.
- Show user-friendly messages for common API errors.
- Use a simple chat interface.

> Conversation memory is currently session-based. It is not permanent
> storage; the conversation may be lost when the Streamlit session
> resets.

### Intermediate Version – New Features

- Adjustable AI Settings: Customize response creativity using a temperature slider.
- Multiple Gemini Models: Switch between available Gemini models through the sidebar.
- Persistent Chat History: Automatically save conversations locally using JSON storage.
- Conversation Management: Rename, delete, load, pin, and unpin saved conversations.
- Conversation Search: Search previously saved conversations by title.
- Conversation Sorting: Sort saved conversations by recent, oldest, A–Z, and Z–A.
- Conversation Statistics: View total conversations, pinned conversations, user messages, and AI responses.
- Export Conversations: Download conversations in TXT and JSON formats.
- Voice Input: Record questions and convert speech into text using OpenAI Whisper.
- Editable Transcriptions: Review and edit transcribed text before sending it to the chatbot.
- Voice Output: Listen to AI-generated responses using pyttsx3 text-to-speech.
- Improved Chat Interface: Collapsible voice input, welcome screen, example prompts, and improved chat presentation.
- Clear Chat: Clear the current conversation while retaining saved conversation history.

## Tech stack

- Python
- Streamlit
- Google GenAI Python SDK (`google-genai`)
- python-dotenv
- openai-whisper
- pyttsx3

## Project structure

```text
P4-ai-chatbot/
│
├── notebooks/
│   └── image1.png
│
├── prompts/
│   └── system_prompt.txt
│
├── app.py
├── chatbot.py
├── chat_storage.py
├── voice_input.py
├── voice_output.py
│
├── test_api.py
├── test_voice.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup and installation

### 1. Clone the repository

```powershell
git clone https://github.com/AnshSingh109/ai-chatbot.git
cd ai-chatbot
```

### 2. Create and activate a virtual environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

On macOS or Linux, activate with:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure your Gemini API key

Create a file named `.env` in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Get an API key from [Google AI Studio](https://aistudio.google.com/).

**Security:** Never commit your `.env` file, publish your API key, or
paste it into screenshots or public issues. The `.gitignore` file
excludes `.env`.

### 5. Run the application

```powershell
streamlit run app.py
```

Streamlit will print a local URL that you can open in your browser.

## API usage and free-tier limits

The application uses the Gemini API. Availability, model access, rate
limits, and free-tier quotas are controlled by Google and can change. A
`429 RESOURCE_EXHAUSTED` response generally indicates that a quota or
rate limit has been reached; a `503 UNAVAILABLE` response can indicate
temporary service demand or availability issues.

Do not assume the API is unlimited. Check current limits in [Google AI
Studio](https://aistudio.google.com/) and avoid adding billing details
unless you independently decide to do so.

## Customizing the assistant

Edit `prompts/system_prompt.txt` to change the assistant’s role, tone,
response style, and instructions. The application loads this file when
`chatbot.py` is imported; restart the Streamlit app after changing the
prompt.

## Current Project Status

- The Beginner and Intermediate versions of the AI Chatbot have been successfully implemented.

- The project includes Gemini API integration, session-based conversation memory, customizable system prompts, persistent chat history, multiple Gemini model selection, conversation management, search and sorting, conversation statistics, TXT and JSON export, voice input using OpenAI Whisper, and voice output using pyttsx3.

- All major functionalities have been tested successfully, including both Gemini models, conversation context retention, and voice features.

- The project is ready for its next phase of development: Advanced feature implementation.

## Troubleshooting

- **`GEMINI_API_KEY not found`:** Check that `.env` is in the project
  root and that the variable is named `GEMINI_API_KEY`.
- **`429 RESOURCE_EXHAUSTED`:** Check the project’s Gemini API quota and
  wait until the applicable quota resets.
- **`503 UNAVAILABLE`:** The selected model or service may be
  temporarily unavailable; try again later.
- **Module not found:** Activate the project’s virtual environment and
  run `pip install -r requirements.txt`.

## Learning project

This repository is part of a hands-on AI project series focused on
learning Python, AI/ML concepts, API integration, and application
development.
