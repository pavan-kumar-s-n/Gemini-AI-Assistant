import os
import streamlit as st
from dotenv import load_dotenv
import google.generativeai as genai

# ----------------------------
# Load API Key
# ----------------------------
load_dotenv()

GEMINI_API = os.getenv("GEMINI_API")

genai.configure(api_key=GEMINI_API)

# ----------------------------
# Streamlit UI
# ----------------------------
st.set_page_config(
    page_title="Gemini ChatBot",
    page_icon="🤖"
)

st.title("🤖 Gemini AI ChatBot")

# ----------------------------
# Create Chat Session Once
# ----------------------------

if "chat" not in st.session_state:

    model = genai.GenerativeModel("gemini-2.5-flash")

    st.session_state.chat = model.start_chat(history=[])

# ----------------------------
# Store Chat History
# ----------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# ----------------------------
# Display Previous Messages
# ----------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ----------------------------
# Chat Input
# ----------------------------

prompt = st.chat_input("Ask me anything...")

if prompt:

    # Show User Message
    with st.chat_message("user"):
        st.markdown(prompt)

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    # Gemini Response
    response = st.session_state.chat.send_message(prompt)

    # Show Assistant Message
    with st.chat_message("assistant"):
        st.markdown(response.text)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response.text
        }
    )