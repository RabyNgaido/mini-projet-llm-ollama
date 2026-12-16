import os

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434").rstrip("/")
DEFAULT_MODEL = os.getenv("OLLAMA_MODEL", "mistral:latest")
REQUEST_TIMEOUT = int(os.getenv("OLLAMA_TIMEOUT", "120"))
