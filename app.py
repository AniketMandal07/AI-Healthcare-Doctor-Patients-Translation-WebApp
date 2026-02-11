import streamlit as st
import requests
import uuid
import io

BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Healthcare Translator", layout="wide")

st.title("🏥 Doctor–Patient Translator")

# Session setup
if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = str(uuid.uuid4())

if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar controls
st.sidebar.header("Session Settings")

role = st.sidebar.selectbox("Your Role", ["doctor", "patient"])
language = st.sidebar.selectbox("Translate To", ["English", "Hindi", "Spanish"])

st.sidebar.write(f"Conversation ID: {st.session_state.conversation_id}")

st.divider()

# Chat display
for msg in st.session_state.messages:
    if msg["sender"] == "doctor":
        st.chat_message("assistant").write(
            f"🧑‍⚕️ Doctor: {msg['original']} \n\n 🌍 Translation: {msg['translated']}"
        )
    else:
        st.chat_message("user").write(
            f"🧑 Patient: {msg['original']} \n\n 🌍 Translation: {msg['translated']}"
        )

# Message input
# Message input
user_input = st.chat_input("Type your message...")

if user_input:
    payload = {
        "conversation_id": st.session_state.conversation_id,
        "sender": role,
        "original_text": user_input,
        "target_language": language
    }

    # Make API request to your backend
    response = requests.post("http://127.0.0.1:8000", json=payload).json()
    print(response)
    print(type(response))

    # Safe extraction
    # 1️⃣ If response is a dict from your API
    original_text = response.get("content") or response.get("original_text") or "No text returned"
    translated_text = response.get("translated_text", "")

    # 2️⃣ Append to session state messages
    st.session_state.messages.append({
        "sender": role,
        "original": original_text,
        "translated": translated_text
    })

    st.rerun()
