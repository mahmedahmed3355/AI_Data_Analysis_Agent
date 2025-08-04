
import streamlit as st

def init_chat_history():
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

def add_to_history(image_name, response_text):
    st.session_state.chat_history.append({"role": "user", "message": f"Analyzed: {image_name}"})
    st.session_state.chat_history.append({"role": "assistant", "message": response_text})

def display_chat_history():
    if st.session_state.chat_history:
        for msg in st.session_state.chat_history:
            if msg["role"] == "user":
                st.markdown(f"🧑 **You**: {msg['message']}")
            else:
                st.markdown(f"🤖 **Agent**:\n\n{msg['message']}", unsafe_allow_html=True)

def reset_history():
    st.session_state.chat_history = []
