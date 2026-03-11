"""
Chat engine — wraps Ollama's Python SDK to provide
streaming responses from the local LLM.
"""

from typing import Generator
import ollama

from src.config import MODEL_NAME, TEMPERATURE, SYSTEM_PROMPT


def build_messages(
    history: list[dict[str, str]],
    user_input: str,
) -> list[dict[str, str]]:
    """
    Construct the full message list sent to the model.

    Parameters
    ----------
    history : list[dict]
        Previous conversation turns stored in session state.
    user_input : str
        The latest message from the user.

    Returns
    -------
    list[dict]
        Messages list including system prompt + history + new input.
    """
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages.extend(history)
    messages.append({"role": "user", "content": user_input})
    return messages


def stream_response(
    history: list[dict[str, str]],
    user_input: str,
) -> Generator[str, None, None]:
    """
    Stream tokens from the local Ollama model.

    Yields one content-chunk string at a time so the UI can
    display a real-time typing effect.

    Parameters
    ----------
    history : list[dict]
        Conversation history (without the current user message).
    user_input : str
        The current user prompt.

    Yields
    ------
    str
        A chunk of the assistant's response.
    """
    messages = build_messages(history, user_input)

    stream = ollama.chat(
        model=MODEL_NAME,
        messages=messages,
        stream=True,
        options={"temperature": TEMPERATURE},
    )

    for chunk in stream:
        token = chunk.get("message", {}).get("content", "")
        if token:
            yield token
