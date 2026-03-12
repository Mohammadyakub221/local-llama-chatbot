<div align="center">

# 🤖 Local llama Chatbot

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
![Demo Screenshot](assets/demo.gif)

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

## ⚙️ Installation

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

## 🚀 Usage
```bash
# Make sure Ollama is running
ollama serve                    # in a separate terminal

# Launch the app
streamlit run app.py
```
The app opens at http://localhost:8501.

---

## Architecture

### System Flow


```mermaid
flowchart TD

    subgraph UI Layer
        A[User]
        B[Streamlit Frontend]
    end

    subgraph Application Layer
        C[Chat Engine]
        D[Session State Memory]
        E[Config & UI Components]
    end

    subgraph Model Layer
        F[Ollama Local Server]
        G[Llama 3.2 Model]
    end

    A --> B
    B --> C
    C --> F
    F --> G
    G --> F
    F --> C
    C --> B
    B --> D
    C --> E
```

---
## Configuration

Edit `src/config.py` to change behaviour without touching app logic:
```python
MODEL_NAME      = "llama3.2"
TEMPERATURE     = 0.7
SYSTEM_PROMPT   = "You are a helpful assistant."
```
---

## Running Tests
```bash
make test
# or
python -m pytest tests/ -v
```
---
## 📁 Project Structure
```text
.
├── app.py                  # Streamlit entry point
├── src/
│   ├── config.py           # Centralised settings
│   ├── chat_engine.py      # LLM interaction logic
│   └── ui_components.py    # UI helper functions
├── tests/                  # Unit tests
├── .streamlit/             # Streamlit theme config
├── assets/                 # Screenshots & media
├── Makefile                # Dev shortcuts
├── requirements.txt        # Python dependencies
└── README.md               # You are here
```
---
## 🤝 Contributing

Contributions are welcome! Please open an issue first to discuss what you would like to change.

### Contribution Workflow

1. Fork the repository
2. Create your feature branch

```bash
git checkout -b feature/amazing-feature
```

3. Commit your changes

```bash
git commit -m "Add amazing feature"
```

4. Push to your branch

```bash
git push origin feature/amazing-feature
```

5. Open a Pull Request

---

Thank you for helping improve this project 🚀

## 👤 Author

**Mohammad Yakub**  
GitHub: [@Mohammadyakub221](https://github.com/Mohammadyakub221)  

Built to explore **local LLM deployment** and **privacy-preserving AI applications**.

---

## 📄 License

This project is licensed under the **MIT License**.  
See the [LICENSE](LICENSE) file for details.
<div align="center">
  <sub>⭐ Star this repo if you found it useful!</sub>
</div>
