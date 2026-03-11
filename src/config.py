"""
Centralised configuration for the Local Llama Chatbot.
All tuneable parameters live here so nothing is hard-coded
in the application logic.
"""

import os
from dotenv import load_dotenv

load_dotenv()

# ──────────────── Model Settings ────────────────
MODEL_NAME: str = os.getenv("MODEL_NAME", "llama3.2")
TEMPERATURE: float = float(os.getenv("TEMPERATURE", 0.7))
OLLAMA_HOST: str = os.getenv("OLLAMA_HOST", "http://localhost:11434")

# ──────────────── UI Settings ───────────────────
PAGE_TITLE: str = "My Local AI"
PAGE_ICON: str = "🤖"
APP_TITLE: str = "🤖 Local llama Chatbot"
APP_CAPTION: str = "Running locally with llama 3.2 — No data leaves this PC!"

# ──────────────── System Prompt ─────────────────
SYSTEM_PROMPT: str = (
    "You are a helpful, concise, and friendly AI assistant. "
    "Answer clearly and stay on topic."
)

# ──────────────── Chat Defaults ─────────────────
WELCOME_MESSAGE: str = "How can I help you today?"
INPUT_PLACEHOLDER: str = "What is on your mind?"
CURSOR_CHAR: str = "▌"
