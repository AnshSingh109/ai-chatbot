
import streamlit as st
from chatbot import get_response

# Page configuration
st.set_page_config(
    page_title="AI Assistant",
    page_icon="🤖",
    layout="centered"
)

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


# Display conversation
for message in st.session_state.messages:

    if message["role"] == "user":
        avatar = "🧑‍💻"
    else:
        avatar = "🤖"

    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

# Chat input
question = st.chat_input("Message your AI assistant...")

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
                history=previous_history
            )

        if answer:
            st.markdown(answer)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        else:
            st.error(error)

