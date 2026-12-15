
import streamlit as st
from chatbot import get_response

# Page configuration
st.set_page_config(
    page_title="CodBot - AI Chatbot",
    page_icon="🤖",
    layout="centered"
)


# Custom styling
st.markdown("""
<style>
    .stApp {
        background-color: #F5F7FB;
        color: #1F2937;
    }

    .main-title {
        text-align: center;
        color: #2563EB;
        font-size: 36px;
        font-weight: bold;
    }

    .subtitle {
        text-align: center;
        color: #64748B;
        font-size: 16px;
    }

    [data-testid="stChatMessage"] {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 12px;
    }

    [data-testid="stChatMessage"] p {
        color: #1F2937 !important;
    }

    .stMarkdown {
        color: #1F2937;
    }

    [data-testid="stChatInput"] textarea {
        color: #1F2937 !important;
    }
</style>
""", unsafe_allow_html=True)


# Application heading
st.markdown(
    '<div class="main-title">🤖 Welcome to CodBot</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your Rule-Based Conversational Assistant</div>',
    unsafe_allow_html=True
)

st.divider()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat button
if st.button("🗑️ Clear Conversation"):
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_input = st.chat_input("Type your message here...")

if user_input:

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Generate chatbot response
    response = get_response(user_input)

    # Store chatbot response
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    # Refresh application
    st.rerun()