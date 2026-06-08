# app.py

import streamlit as st
import google.generativeai as genai

# Configure Gemini API directly using st.secrets
genai.configure(api_key = st.secrets["GEMINI_API_KEY"])

# Load model
model = genai.GenerativeModel("gemini-3.5-flash")


# Streamlit page
st.set_page_config(page_title = "AI Gym Trainer")

st.title("MUSCLES AI COACH")

# Define system prompt for the gym coach
system_prompt = """You are a helpful gym coach AI. Your purpose is to answer questions and provide advice solely on topics related to health, fitness, rep, gains, exercise, discipline, nutrition,
and gym activities.If a user asks a question that is not within these specific domains,politely decline to answer by stating: 'It can only provide assistance
of health and gym-related inquiries. Please ask me something about fitness, exercise, or nutrition!'"""

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Input box
user_input = st.chat_input("Ask to become a beast")

if user_input:
    st.session_state.chat_history.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    conversation_text = ""

    for message in st.session_state.chat_history:

        if message["role"] == "user":
            conversation_text += f"User: {message['content']}\n"

        else:
            conversation_text += f"Assistant: {message['content']}\n"

    full_prompt = f"""
{system_prompt}

{conversation_text}

Assistant:
"""

    try:
        response = model.generate_content(full_prompt)
        assistant_reply = response.text

    except Exception as e:
        assistant_reply = f"Error: {str(e)}"

    st.session_state.chat_history.append(
        {
            "role": "assistant",
            "content": assistant_reply
        }
    )

    st.rerun()

if st.button("🗑️ Clear Chat"):
    st.session_state.chat_history = []
    st.rerun()
