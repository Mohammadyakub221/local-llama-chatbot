"""
Local Llama Chatbot — Streamlit Entry Point
============================================
A privacy-first chatbot powered by Ollama + Llama 3.2.
Run with:  streamlit run app.py
"""

import streamlit as st

from src.config import INPUT_PLACEHOLDER, CURSOR_CHAR
from src.chat_engine import stream_response
from src.ui_components import (
    configure_page,
    render_header,
    init_session_state,
    display_chat_history,
    append_message,
)

# ──────────────── Page Setup ────────────────────
configure_page()
render_header()
init_session_state()
display_chat_history()

# ──────────────── Chat Loop ─────────────────────
if prompt := st.chat_input(INPUT_PLACEHOLDER):

    # 1 ▸ Show & save the user message
    st.chat_message("user").write(prompt)
    append_message("user", prompt)

    # 2 ▸ Stream the assistant response
    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_response = ""

        for token in stream_response(
            history=st.session_state["messages"][:-1],  # exclude current
            user_input=prompt,
        ):
            full_response += token
            placeholder.markdown(full_response + CURSOR_CHAR)

        placeholder.markdown(full_response)

    # 3 ▸ Save assistant reply
    append_message("assistant", full_response)
