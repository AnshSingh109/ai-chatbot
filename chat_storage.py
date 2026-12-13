
import json
from pathlib import Path
from datetime import datetime


# Location where conversations will be stored
BASE_DIR = Path(__file__).resolve().parent
HISTORY_FILE = BASE_DIR / "chat_history.json"


# Load all saved conversations
def load_chats():
    if not HISTORY_FILE.exists():
        return {}

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return {}



# Save a conversation
def save_chat(chat_id, messages):

    if not messages:
        return

    chats = load_chats()

    # Preserve existing title and pin status
    existing_chat = chats.get(chat_id, {})

    first_message = next(
        (
            message["content"]
            for message in messages
            if message["role"] == "user"
        ),
        "New Conversation"
    )

    chats[chat_id] = {
        "title": existing_chat.get("title", first_message[:40]),
        "messages": messages,
        "updated_at": datetime.now().isoformat(),
        "pinned": existing_chat.get("pinned", False)
    }

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(chats, file, indent=4, ensure_ascii=False)




def delete_chat(chat_id):
    """
    Delete a specific conversation from chat history.
    """

    chats = load_chats()

    if chat_id in chats:
        del chats[chat_id]

        with open(HISTORY_FILE, "w", encoding="utf-8") as file:
            json.dump(chats, file, indent=4, ensure_ascii=False)

        return True

    return False



def rename_chat(chat_id, new_title):
    """
    Rename an existing saved conversation.
    """

    chats = load_chats()

    if chat_id in chats and new_title.strip():
        chats[chat_id]["title"] = new_title.strip()

        with open(HISTORY_FILE, "w", encoding="utf-8") as file:
            json.dump(chats, file, indent=4, ensure_ascii=False)

        return True

    return False



def toggle_pin_chat(chat_id):
    """
    Toggle the pinned status of a conversation.
    """

    chats = load_chats()

    if chat_id in chats:

        current_status = chats[chat_id].get("pinned", False)

        chats[chat_id]["pinned"] = not current_status

        with open(HISTORY_FILE, "w", encoding="utf-8") as file:
            json.dump(chats, file, indent=4, ensure_ascii=False)

        return chats[chat_id]["pinned"]

    return None
