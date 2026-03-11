<div align="center">

# 🤖 Local Llama Chatbot

**A privacy-first AI chatbot running entirely on your machine.**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.45-FF4B4B?logo=streamlit&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-Llama_3.2-black?logo=meta&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

<p>
  <a href="#features">Features</a> •
  <a href="#demo">Demo</a> •
  <a href="#installation">Installation</a> •
  <a href="#usage">Usage</a> •
  <a href="#architecture">Architecture</a> •
  <a href="#contributing">Contributing</a>
</p>

</div>

---

## 🧐 Why This Project?

Cloud-based LLMs send every prompt to external servers. For sensitive
documents, personal notes, or proprietary code, that is a dealbreaker.

This chatbot runs **100% locally** using [Ollama](https://ollama.com) and
Meta's Llama 3.2 model. **No data ever leaves your machine.**

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔒 **Full Privacy** | Zero network calls — your data stays on your PC |
| 💬 **Streaming Responses** | Real-time token-by-token output like ChatGPT |
| 🧠 **Conversation Memory** | Multi-turn context via session state |
| ⚙️ **Configurable** | Change model, temperature, system prompt from one file |
| 🎨 **Clean UI** | Streamlit chat interface with dark-mode support |

---

## 🎥 Demo

<!-- Replace with your own screenshot or GIF -->
![Demo Screenshot](assets/screenshot.png)

---

## 📋 Prerequisites

| Tool | Version | Install Guide |
|---|---|---|
| Python | ≥ 3.10 | [python.org](https://www.python.org/downloads/) |
| Ollama | latest | [ollama.com/download](https://ollama.com/download) |

After installing Ollama, pull the model:

```bash
ollama pull llama3.2
```
---

## Installation:

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/local-llama-chatbot.git
cd local-llama-chatbot

# 2. Create a virtual environment
python -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. (Optional) Copy environment config
cp .env.example .env
```
Or use the one-liner:

```bash
make setup   # creates venv + installs deps
```
---

## Usage


