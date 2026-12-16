import streamlit as st

from config import DEFAULT_MODEL
from llm import OllamaError, chat, list_models
from utils.history import ConversationHistory


st.set_page_config(
    page_title="Assistant conversationnel Ollama",
    page_icon="🤖",
    layout="wide",
)


def initialize_session() -> None:
    if "history" not in st.session_state:
        st.session_state.history = ConversationHistory()


initialize_session()

st.title("Assistant conversationnel intelligent")
st.caption("Interface Python avec Ollama et Streamlit")

with st.sidebar:
    st.header("Configuration")

    try:
        models = list_models()
    except OllamaError as exc:
        models = []
        st.error(str(exc))

    if models:
        default_index = (
            models.index(DEFAULT_MODEL) if DEFAULT_MODEL in models else 0
        )
        selected_model = st.selectbox(
            "Modèle Ollama",
            models,
            index=default_index,
        )
    else:
        selected_model = st.text_input("Modèle Ollama", value=DEFAULT_MODEL)

    system_prompt = st.text_area(
        "Prompt système",
        value=st.session_state.history.system_prompt,
        height=140,
    )
    st.session_state.history.system_prompt = system_prompt.strip() or (
        "Tu es un assistant utile, précis et convivial."
    )

    temperature = st.slider("Température", 0.0, 1.5, 0.7, 0.1)
    streaming = st.toggle("Réponse progressive", value=True)

    if st.button("Nouvelle conversation", use_container_width=True):
        st.session_state.history.clear()
        st.rerun()

    if st.session_state.history.messages:
        st.download_button(
            "Exporter la conversation",
            data=st.session_state.history.export_text(),
            file_name="conversation.txt",
            mime="text/plain",
            use_container_width=True,
        )

for message in st.session_state.history.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Posez votre question...")

if prompt:
    st.session_state.history.add("user", prompt)
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        placeholder = st.empty()
        try:
            response = chat(
                model=selected_model,
                messages=st.session_state.history.as_messages(),
                temperature=temperature,
                stream=streaming,
            )

            if streaming:
                full_response = ""
                for part in response:
                    full_response += part
                    placeholder.markdown(full_response + "▌")
                placeholder.markdown(full_response)
            else:
                full_response = str(response)
                placeholder.markdown(full_response)

            st.session_state.history.add("assistant", full_response)
        except OllamaError as exc:
            placeholder.error(str(exc))
