import json
from typing import Iterable

import requests

from config import OLLAMA_HOST, REQUEST_TIMEOUT


class OllamaError(Exception):
    pass


def list_models() -> list[str]:
    try:
        response = requests.get(
            f"{OLLAMA_HOST}/api/tags",
            timeout=REQUEST_TIMEOUT,
        )
        response.raise_for_status()
        return [model["name"] for model in response.json().get("models", [])]
    except requests.RequestException as exc:
        raise OllamaError(
            "Impossible de contacter Ollama. Assurez-vous que Ollama est démarré."
        ) from exc


def chat(
    model: str,
    messages: list[dict[str, str]],
    temperature: float = 0.7,
    stream: bool = False,
) -> Iterable[str] | str:
    payload = {
        "model": model,
        "messages": messages,
        "stream": stream,
        "options": {"temperature": temperature},
    }

    try:
        if not stream:
            response = requests.post(
                f"{OLLAMA_HOST}/api/chat",
                json=payload,
                timeout=REQUEST_TIMEOUT,
            )
            response.raise_for_status()
            data = response.json()
            return data.get("message", {}).get("content", "")

        response = requests.post(
            f"{OLLAMA_HOST}/api/chat",
            json=payload,
            timeout=REQUEST_TIMEOUT,
            stream=True,
        )
        response.raise_for_status()
        return _stream_content(response)
    except requests.RequestException as exc:
        raise OllamaError(
            "La communication avec Ollama a échoué. "
            "Vérifiez le serveur et le modèle sélectionné."
        ) from exc


def _stream_content(response: requests.Response) -> Iterable[str]:
    try:
        for line in response.iter_lines(decode_unicode=True):
            if not line:
                continue
            try:
                chunk = json.loads(line)
            except json.JSONDecodeError:
                continue
            content = chunk.get("message", {}).get("content")
            if content:
                yield content
            if chunk.get("done"):
                break
    except requests.RequestException as exc:
        raise OllamaError("La réponse de Ollama a été interrompue.") from exc
