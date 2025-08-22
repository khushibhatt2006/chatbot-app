import streamlit as st
from streamlit_chat import message
import requests
from utils.speech_to_text import record_audio
from utils.extensions import handle_file_upload, mood_response

# 🔑 Load Groq API key
API_KEY = st.secrets["groq"]["api_key"]
API_URL = "https://api.groq.com/openai/v1/chat/completions"

st.set_page_config(page_title=" Chatbot", page_icon="🤖", layout="wide")

# 🎨 Dark mode + chat styling
st.markdown("""
    <style>
        .stApp { background-color: black; color: white; }
        .stChatMessage {
            background-color: black !important;
            color: white !important;
            border: none !important;
        }
        .stChatMessage[data-testid="user"] {
            background-color: black !important;
            color: white !important;
            text-align: right;
        }
        .stChatMessage[data-testid="assistant"] {
            background-color: black !important;
            color: white !important;
            text-align: left;
        }
        input, textarea {
            background-color: #111 !important;
            color: white !important;
            border: 1px solid #444 !important;
        }
    </style>
""", unsafe_allow_html=True)

st.title("hey!")

# Sidebar
st.sidebar.header("Extensions")
mood = st.sidebar.selectbox("Select Mood", ["None", "Happy", "Sad", "Angry"])
uploaded_file = st.sidebar.file_uploader("Upload a text file", type=["txt"])

if uploaded_file:
    st.sidebar.text(handle_file_upload(uploaded_file))

if mood != "None":
    st.sidebar.text(mood_response(mood))

# Init session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Chat history
chat_placeholder = st.empty()
with chat_placeholder.container():
    for i, msg in enumerate(st.session_state.messages):
        if msg["role"] == "user":
            message(msg["content"], is_user=True, key=f"user_{i}")
        else:
            message(msg["content"], key=f"bot_{i}")

# Input box (Enter to send)
user_input = st.text_input(
    "Type your message here:",
    key="input_field",
    label_visibility="collapsed"
)

# Process when Enter is pressed
if user_input.strip():
    st.session_state.messages.append({"role": "user", "content": user_input})

    payload = {"model": "llama-3.3-70b-versatile", "messages": st.session_state.messages}
    headers = {"Authorization": f"Bearer {API_KEY}"}
    response = requests.post(API_URL, json=payload, headers=headers).json()

    bot_reply = response.get("choices", [{}])[0].get("message", {}).get("content", "Sorry, no response.")
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})

    # ✅ Clear input safely
    del st.session_state["input_field"]

    st.rerun()

# Auto-scroll
st.markdown("""
    <script>
        var chatBox = window.parent.document.querySelector('.stChatMessage:last-of-type');
        if (chatBox) { chatBox.scrollIntoView({behavior: 'smooth', block: 'end'}); }
    </script>
""", unsafe_allow_html=True)
