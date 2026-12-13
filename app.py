
import uuid
import json
from chat_storage import load_chats, save_chat, delete_chat, rename_chat, toggle_pin_chat
import streamlit as st
from chatbot import get_response
from voice_input import transcribe_audio
from voice_output import text_to_speech

# Page configuration
st.set_page_config(
    page_title="AI Assistant",
    page_icon="🤖",
    layout="centered"
)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = str(uuid.uuid4())

if "saved_chats" not in st.session_state:
    st.session_state.saved_chats = load_chats()


# Sidebar settings
with st.sidebar:
    st.title("⚙️ Settings")

    st.subheader("About Assistant")
    st.write(
        "Your AI-powered learning companion "
        "built using Google Gemini."
    )

    st.divider()

    
    st.subheader("Model Selection")

    MODEL_OPTIONS = {
        "Gemini 3.8 Flash": "gemini-3.8-flash",
        "Gemini 3.5 Flash-Lite": "gemini-3.5-flash-lite"
    }

    selected_model_name = st.selectbox(
        "Choose an AI model",
        options=list(MODEL_OPTIONS.keys()),
        index=0
    )

    selected_model = MODEL_OPTIONS[selected_model_name]

    st.caption(f"Selected model: {selected_model_name}")

    st.divider()

    st.subheader("Response Settings")

    temperature = st.slider(
        "Response Creativity",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1,
        help="Lower values produce more consistent responses. "
             "Higher values produce more varied responses."
    )

    st.caption(
        "Changes to creativity will apply to future responses."
    )

    st.divider()
    st.subheader("Chat Management")
    if st.button("Clear Chat", use_container_width=True):

        st.session_state.messages=[]
        st.session_state.conversation_id = str(uuid.uuid4())
        st.session_state.pop("Selected_prompt", None)

        st.rerun()

    st.divider()
    st.subheader("Previous Conversations")

    st.session_state.saved_chats = load_chats()

    saved_chats = st.session_state.saved_chats

    # Conversation Statistics

    total_conversations = len(saved_chats)

    total_pinned = sum(
        1
        for chat in saved_chats.values()
        if chat.get("pinned", False)
    )

    total_user_messages = sum(
        1
        for chat in saved_chats.values()
        for message in chat.get("messages", [])
        if message.get("role") == "user"
    )

    total_ai_responses = sum(
        1
        for chat in saved_chats.values()
        for message in chat.get("messages", [])
        if message.get("role") == "assistant"
    )
    
    if saved_chats:

        # Search previous conversations
        search_query = st.text_input(
            "🔍 Search conversations",
            placeholder="Search by conversation title..."
        )

        
        # Conversation Statistics
        with st.expander("📊 Conversation Statistics", expanded=False):

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Total Chats", total_conversations)
                st.metric("User Messages", total_user_messages)

            with col2:
                st.metric("Pinned Chats", total_pinned)
                st.metric("AI Responses", total_ai_responses)


        # Display pinned conversations
        pinned_chat_ids = [
            chat_id
            for chat_id, chat_data in saved_chats.items()
            if chat_data.get("pinned", False)
        ]

       
        if pinned_chat_ids:

            with st.expander(
                f"📌 Pinned Conversations ({len(pinned_chat_ids)})",
                expanded=True
            ):

                for chat_id in pinned_chat_ids:
                    st.caption(f"📌 {saved_chats[chat_id]['title']}")


        # Sort conversations
        sort_option = st.selectbox(
            "Sort conversations by",
            options=[
                "Recently Updated",
                "Oldest First",
                "Alphabetical (A-Z)",
                "Alphabetical (Z-A)"
            ]
        )

        # Filter conversations based on search
        filtered_chat_ids = [
            chat_id
            for chat_id, chat_data in saved_chats.items()
            if search_query.lower() in chat_data["title"].lower()
        ]

        # Apply sorting
        if sort_option == "Recently Updated":
            filtered_chat_ids.sort(
                key=lambda chat_id: saved_chats[chat_id].get("updated_at", ""),
                reverse=True
            )

        elif sort_option == "Oldest First":
            filtered_chat_ids.sort(
                key=lambda chat_id: saved_chats[chat_id].get("updated_at", "")
            )

        elif sort_option == "Alphabetical (A-Z)":
            filtered_chat_ids.sort(
                key=lambda chat_id: saved_chats[chat_id]["title"].lower()
            )

        elif sort_option == "Alphabetical (Z-A)":
            filtered_chat_ids.sort(
                key=lambda chat_id: saved_chats[chat_id]["title"].lower(),
                reverse=True
            )

        chat_ids = filtered_chat_ids

        
        # Initialize selected_chat
        selected_chat = ""

        if chat_ids:
            selected_chat = st.selectbox(
                "Select a conversation",
                options=[""] + chat_ids,
                format_func=lambda chat_id: (
                    "Choose a conversation"
                    if chat_id == ""
                    else saved_chats[chat_id]["title"]
                )
            )

            # Pin / Unpin selected conversation
            if selected_chat:

                is_pinned = saved_chats[selected_chat].get("pinned", False)

                button_label = (
                    "📌 Unpin Conversation"
                    if is_pinned
                    else "📌 Pin Conversation"
                )

                if st.button(
                    button_label,
                    use_container_width=True
                ):
                    toggle_pin_chat(selected_chat)
                    st.rerun()

            # Rename selected conversation
            if selected_chat:
                if st.button(
                    "✏️ Rename Selected Conversation",
                    use_container_width=True
                ):
                    st.session_state.rename_chat_id = selected_chat

            # Editable title field
            if st.session_state.get("rename_chat_id"):

                chat_to_rename = st.session_state.rename_chat_id

                if chat_to_rename in saved_chats:

                    st.markdown("#### ✏️ Rename Conversation")

                    new_title = st.text_input(
                        "Enter new conversation title",
                        value=saved_chats[chat_to_rename]["title"],
                        key="new_conversation_title"
                    )

                    col1, col2 = st.columns(2)

                    with col1:
                        if st.button("Save Name", use_container_width=True):

                            if new_title.strip():
                                rename_chat(chat_to_rename, new_title)

                                del st.session_state.rename_chat_id
                                del st.session_state.new_conversation_title

                                st.success("Conversation renamed successfully!")
                                st.rerun()

                            else:
                                st.warning("Title cannot be empty.")

                    with col2:
                        if st.button("Cancel Rename", use_container_width=True):
                            del st.session_state.rename_chat_id
                            del st.session_state.new_conversation_title
                            st.rerun()

            # Delete selected conversation
            if selected_chat:
                if st.button(
                    "🗑️ Delete Selected Conversation",
                    use_container_width=True
                ):
                    st.session_state.confirm_delete = selected_chat

        else:
            st.info("No matching conversations found!")

        # Confirm deletion
        if st.session_state.get("confirm_delete"):

            chat_to_delete = st.session_state.confirm_delete

            if chat_to_delete in saved_chats:

                st.warning(
                    f"Are you sure you want to delete "
                    f"'{saved_chats[chat_to_delete]['title']}'?"
                )

                col1, col2 = st.columns(2)

                with col1:
                    if st.button("Yes, Delete", use_container_width=True):
                        delete_chat(chat_to_delete)

                        if st.session_state.conversation_id == chat_to_delete:
                            st.session_state.messages = []
                            st.session_state.conversation_id = str(uuid.uuid4())

                        del st.session_state.confirm_delete

                        st.success("Conversation deleted successfully!")
                        st.rerun()

            else:
                del st.session_state.confirm_delete
                st.rerun()

            with col2:
                if st.button("Cancel", use_container_width=True):
                    del st.session_state.confirm_delete
                    st.rerun()


        if st.button(
            "📂 Load Conversation",
            use_container_width=True,
            disabled=not selected_chat
        ):
            st.session_state.messages = (
            saved_chats[selected_chat]["messages"]
        )

            st.session_state.conversation_id = selected_chat

            st.rerun()

    else:
        st.caption("No previous conversations yet.")

    
    st.divider()

    st.subheader("📥 Export Conversation")

    if st.session_state.messages:

        # Convert conversation into readable text
        chat_text = ""

        for message in st.session_state.messages:

            role = (
                "You"
                if message["role"] == "user"
                else "AI Assistant"
            )

            chat_text += f"{role}:\n{message['content']}\n\n"

        # Download as TXT
        st.download_button(
            label="📄 Download as TXT",
            data=chat_text,
            file_name="chat_conversation.txt",
            mime="text/plain",
            use_container_width=True
        )

        # Download as JSON
        chat_json = json.dumps(
            st.session_state.messages,
            indent=4,
            ensure_ascii=False
        )

        st.download_button(
            label="📋 Download as JSON",
            data=chat_json,
            file_name="chat_conversation.json",
            mime="application/json",
            use_container_width=True
        )

    else:
        st.caption("No conversation available to download.")



# Custom CSS
st.markdown("""
<style>
    .main-title {
        text-align: center;
        font-size: 36px;
        font-weight: bold;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        color: gray;
        font-size: 16px;
        margin-bottom: 30px;
    }

    .welcome-box {
        text-align: center;
        padding: 25px;
        border-radius: 12px;
        background-color: rgba(128, 128, 128, 0.08);
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    '<div class="main-title">🤖 AI Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your intelligent AI-powered learning companion</div>',
    unsafe_allow_html=True
)

st.divider()

# Initialize conversation
if "messages" not in st.session_state:
    st.session_state.messages = []

# Welcome screen
if not st.session_state.messages:
    st.markdown("""
    <div class="welcome-box">
        <h3>👋 Welcome!</h3>
        <p>I'm your AI assistant. Ask me anything and let's learn together.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 💡 Try asking:")

    example_prompts = [
        "Explain Python in simple words",
        "What is Machine Learning?",
        "Explain OOP concepts in Python",
        "What is Generative AI?"
    ]

    for prompt in example_prompts:
        if st.button(prompt, use_container_width=True):
            st.session_state.selected_prompt = prompt
            st.rerun()


# Display existing chat messages
for index, message in enumerate(st.session_state.messages):

    is_user = message["role"] == "user"

    avatar = "🧑‍💻" if is_user else "🤖"

    with st.chat_message(message["role"], avatar=avatar):

        # Display message content
        st.markdown(
            message["content"],
            unsafe_allow_html=False
        )

        # Voice output for AI responses
        if not is_user:

            st.divider()

            if st.button(
                "🔊 Listen to response",
                key=f"listen_message_{index}",
                use_container_width=False
            ):

                with st.spinner("Generating speech..."):

                    try:
                        audio_bytes = text_to_speech(
                            message["content"]
                        )

                        if audio_bytes:
                            st.audio(
                                audio_bytes,
                                format="audio/wav"
                            )
                        else:
                            st.warning("Could not generate audio.")

                    except Exception as e:
                        st.error(f"Voice output failed: {e}")



# Text input
question = st.chat_input("Message your AI assistant...")

# Voice Input Section
with st.expander("🎤 Voice Input - Record your question", expanded=False):

    st.caption("Record your question and convert it into text.")

    audio_file = st.audio_input("Record your voice")

    if audio_file is not None:
        if st.button("Convert Voice to Text"):
            with st.spinner("Transcribing your voice..."):
                try:
                    transcribed_text = transcribe_audio(audio_file)

                    if transcribed_text:
                        st.session_state.voice_question = transcribed_text
                        st.success("Transcription completed!")
                    else:
                        st.warning("No speech detected. Please try again.")

                except Exception as e:
                    st.error(f"Transcription failed: {e}")

    # Display editable transcription
    if "voice_question" in st.session_state:

        edited_voice_question = st.text_area(
            "Review or edit your transcription",
            value=st.session_state.voice_question,
            key="edited_voice_question"
        )

        if st.button("📨 Send to AI"):
            if edited_voice_question.strip():
                question = edited_voice_question.strip()
                del st.session_state.voice_question
                del st.session_state.edited_voice_question
            else:
                st.warning("Please enter a question.")



# Use selected example prompt
if "selected_prompt" in st.session_state:
    question = st.session_state.pop("selected_prompt")

# Process question
if question:
    if not question.strip():
        st.warning("Please enter a question.")
        st.stop()

    previous_history = st.session_state.messages.copy()

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(question)

    
    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("AI is thinking..."):
            answer, error = get_response(
                question,
                history=previous_history,
                temperature=temperature,
                model_name=selected_model
            )

        if answer:
            st.markdown(answer)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

            # Listen button for the new response
            if st.button(
                "🔊 Listen",
                key=f"listen_new_{len(st.session_state.messages)}"
            ):
                with st.spinner("Generating speech..."):
                    try:
                        audio_bytes = text_to_speech(answer)

                        if audio_bytes:
                            st.audio(audio_bytes, format="audio/wav")
                        else:
                            st.warning("Could not generate audio.")

                    except Exception as e:
                        st.error(f"Voice output failed: {e}")

        else:
            st.error(error)

        # Save conversation
        save_chat(
            st.session_state.conversation_id,
            st.session_state.messages
        )

