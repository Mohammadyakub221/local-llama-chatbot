# ──────────────────────────────────────────────────
# Local Llama Chatbot — Developer Commands
# ──────────────────────────────────────────────────

.PHONY: setup run test lint clean help

VENV   = venv
PYTHON = $(VENV)/bin/python
PIP    = $(VENV)/bin/pip

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-12s\033[0m %s\n", $$1, $$2}'

setup: ## Create venv and install dependencies
	python -m venv $(VENV)
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt
	@echo "\n✅  Setup complete. Activate with:  source $(VENV)/bin/activate"

run: ## Launch the Streamlit app
	$(PYTHON) -m streamlit run app.py

test: ## Run unit tests
	$(PYTHON) -m pytest tests/ -v

lint: ## Lint with ruff (install separately)
	$(PYTHON) -m ruff check src/ app.py tests/

clean: ## Remove caches and venv
	rm -rf $(VENV) __pycache__ src/__pycache__ tests/__pycache__ .pytest_cache
	@echo "🧹  Cleaned."
