"""
Unit tests for the chat engine module.
Run:  python -m pytest tests/ -v
"""

from src.chat_engine import build_messages
from src.config import SYSTEM_PROMPT


def test_build_messages_includes_system_prompt():
    """System prompt must always be the first message."""
    history = []
    result = build_messages(history, "Hello")
    assert result[0]["role"] == "system"
    assert result[0]["content"] == SYSTEM_PROMPT


def test_build_messages_appends_user_input():
    """The latest user input must be the last message."""
    history = [{"role": "assistant", "content": "Hi"}]
    result = build_messages(history, "Tell me a joke")
    assert result[-1]["role"] == "user"
    assert result[-1]["content"] == "Tell me a joke"


def test_build_messages_preserves_history_order():
    """History messages should appear between system and new user msg."""
    history = [
        {"role": "user", "content": "What is AI?"},
        {"role": "assistant", "content": "AI is ..."},
    ]
    result = build_messages(history, "Go on")
    assert len(result) == 4  # system + 2 history + new user
    assert result[1]["content"] == "What is AI?"
    assert result[2]["content"] == "AI is ..."
