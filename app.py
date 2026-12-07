"""
app.py
Smart College Helpdesk Chatbot (Streamlit + Gemini API)

Run with:  streamlit run app.py
"""

import os
import glob

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import (
    COLLEGE_NAME,
    CONTACT_EMAIL,
    CONTACT_PHONE,
    SAMPLE_QUESTIONS,
    build_system_prompt,
)

# Load the API key from the .env file
load_dotenv()

# AI model name. "gemini-flash-latest" always points to the current Flash model.
# If you get a "model not found" error, check Google AI Studio for a current
# model name and set GEMINI_MODEL in your .env file.
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-flash-latest")


def get_api_key():
    """Gets the API key from .env (local) or Streamlit secrets (deployed)."""
    key = os.getenv("GEMINI_API_KEY")
    if key:
        return key
    try:
        return st.secrets["GEMINI_API_KEY"]
    except Exception:
        return None


def load_college_data(folder="data"):
    """Reads every .md and .txt file in the data folder and joins them
    into one big text string."""
    parts = []
    files = sorted(glob.glob(os.path.join(folder, "*.md")) +
                   glob.glob(os.path.join(folder, "*.txt")))
    for path in files:
        with open(path, "r", encoding="utf-8") as f:
            parts.append(f"--- {os.path.basename(path)} ---\n{f.read()}")
    return "\n\n".join(parts)


def ask_gemini(client, system_prompt, history):
    """Sends the chat history to Gemini and returns the reply text.
    history is a list like [{"role": "user", "content": "..."}, ...]"""
    contents = []
    for msg in history:
        # Gemini calls the assistant role "model"
        role = "user" if msg["role"] == "user" else "model"
        contents.append(types.Content(role=role, parts=[types.Part(text=msg["content"])]))

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.2,  # low = more factual, less creative
        ),
    )
    return response.text


# ---------------- Page setup ----------------
st.set_page_config(page_title=f"{COLLEGE_NAME} Helpdesk", page_icon="🎓")
st.title(f"🎓 {COLLEGE_NAME} Helpdesk")
st.caption("Ask me about admissions, fees, courses, hostel and more.")

api_key = get_api_key()
if not api_key:
    st.error("GEMINI_API_KEY not found. Create a .env file (see .env.example).")
    st.stop()

client = genai.Client(api_key=api_key)
system_prompt = build_system_prompt(load_college_data())

# ---------------- Sidebar ----------------
st.sidebar.header(COLLEGE_NAME)
st.sidebar.write(f"📧 {CONTACT_EMAIL}")
st.sidebar.write(f"📞 {CONTACT_PHONE}")
st.sidebar.subheader("Try asking:")
for q in SAMPLE_QUESTIONS:
    if st.sidebar.button(q):
        st.session_state["pending_question"] = q
if st.sidebar.button("🗑️ Clear chat"):
    st.session_state["messages"] = []

# ---------------- Chat history ----------------
if "messages" not in st.session_state:
    st.session_state["messages"] = []

for msg in st.session_state["messages"]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---------------- Handle a new question ----------------
typed = st.chat_input("Type your question here...")
question = st.session_state.pop("pending_question", None) or typed

if question:
    st.session_state["messages"].append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                answer = ask_gemini(client, system_prompt, st.session_state["messages"])
            except Exception as e:
                answer = (f"Sorry, something went wrong. Please try again, or contact "
                          f"{CONTACT_EMAIL}.\n\n(Technical details: {e})")
        st.markdown(answer)

    st.session_state["messages"].append({"role": "assistant", "content": answer})
