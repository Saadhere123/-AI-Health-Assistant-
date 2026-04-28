import streamlit as st
import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

URL = "https://openrouter.ai/api/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}


st.set_page_config(
    page_title="AI Health Assistant",
    page_icon="🏥",
    layout="centered"
)


st.markdown("""
<style>

body {
    background-color: #0f172a;
    color: white;
}

.title {
    text-align: center;
    font-size: 30px;
    font-weight: bold;
    color: #38bdf8;
    margin-bottom: 20px;
}

/* User bubble */
.user-bubble {
    background-color: #2563eb;
    color: white;
    padding: 12px;
    border-radius: 12px;
    margin: 8px 0;
    text-align: right;
}

/* Bot bubble */
.bot-bubble {
    background-color: #1e293b;
    color: white;
    padding: 12px;
    border-radius: 12px;
    margin: 8px 0;
    text-align: left;
}

/* Input styling */
.stTextInput > div > div > input {
    background-color: #1e293b;
    color: white;
    border-radius: 10px;
    border: 1px solid #334155;
}

</style>
""", unsafe_allow_html=True)

st.markdown("<div class='title'>🏥 AI Health Assistant</div>", unsafe_allow_html=True)

if "chat" not in st.session_state:
    st.session_state.chat = []


def get_response(question):

    payload = {
        "model": "meta-llama/llama-3.1-8b-instruct",
        "messages": [
            {"role": "system", "content": "You are a helpful medical assistant. Give simple, safe answers."},
            {"role": "user", "content": question}
        ]
    }

    response = requests.post(URL, headers=headers, json=payload)
    data = response.json()

    if response.status_code != 200:
        return f"API Error: {data}"

    return data["choices"][0]["message"]["content"]


for role, msg in st.session_state.chat:

    if role == "user":
        st.markdown(f"<div class='user-bubble'>🧑 {msg}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='bot-bubble'>🤖 {msg}</div>", unsafe_allow_html=True)


user_input = st.text_input("Type your message...")

if st.button("Send"):

    if user_input:

      
        st.session_state.chat.append(("user", user_input))

     
        reply = get_response(user_input)

    
        st.session_state.chat.append(("bot", reply))

        st.rerun()