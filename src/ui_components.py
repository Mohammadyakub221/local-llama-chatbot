"""
Reusable Streamlit UI helper functions.
Keeps app.py slim and readable.
"""

import streamlit as st

from src.config import (
    PAGE_TITLE,
    PAGE_ICON,
    APP_TITLE,
    APP_CAPTION,
    WELCOME_MESSAGE,
)


def configure_page() -> None:
    """Set Streamlit page metadata (must be the first st call)."""
    st.set_page_config(page_title=PAGE_TITLE, page_icon=PAGE_ICON)


def render_header() -> None:
    """Display the app title and subtitle."""
    st.title(APP_TITLE)
    st.caption(APP_CAPTION)


def init_session_state() -> None:
    """Initialise chat history in session state if absent."""
    if "messages" not in st.session_state:
        st.session_state["messages"] = [
            {"role": "assistant", "content": WELCOME_MESSAGE}
        ]


def display_chat_history() -> None:
    """Render all previous messages in the chat UI."""
    for msg in st.session_state["messages"]:
        st.chat_message(msg["role"]).write(msg["content"])


def append_message(role: str, content: str) -> None:
    """Add a message to session state history."""
    st.session_state["messages"].append(
        {"role": role, "content": content}
    )
