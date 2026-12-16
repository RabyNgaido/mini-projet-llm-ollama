# Assistant conversationnel avec Ollama

Application web de chat développée en Python avec Streamlit et Ollama.

## Fonctionnalités

- Conversation locale avec un LLM
- Historique des échanges
- Choix du modèle Ollama
- Prompt système configurable
- Réponse progressive avec streaming
- Nouvelle conversation
- Export de la conversation en TXT
- Gestion des erreurs de communication

## Prérequis

- Python 3.10 ou supérieur
- Ollama installé
- Au moins un modèle Ollama téléchargé

## Installation

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
ollama pull mistral
```

## Lancement

Démarrez Ollama, puis exécutez :

```bash
streamlit run app.py
```

L'application est disponible sur `http://localhost:8501`.

## Modèle utilisé

Le modèle par défaut est `mistral:latest`. Il peut être remplacé depuis la barre latérale ou avec une variable d'environnement :

```bash
set OLLAMA_MODEL=qwen2.5:3b
```

Les paramètres `OLLAMA_HOST` et `OLLAMA_TIMEOUT` permettent également de configurer respectivement l'adresse Ollama et le délai d'attente.
