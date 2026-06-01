"""Streamlit chat UI for interacting with Anthropic Claude."""

from __future__ import annotations

from pydantic import ValidationError
import streamlit as st

from datasense.config import get_settings
from datasense.llm import stream_chat


def render_chat_page() -> None:
    """Render the Streamlit chat page and stream model responses."""
    st.set_page_config(page_title="DataSense Agent", page_icon="📊", layout="centered")
    st.title("DataSense Agent")
    st.caption("Agentic AI assistant for data analysis and alerting")

    try:
        get_settings()
    except ValidationError:
        st.error("Missing required ANTHROPIC_API_KEY. Set it in your environment or .env file.")
        st.stop()

    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Hi! Ask me anything about your data and I will help analyze it.",
            }
        ]

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Ask a question about your data"):
        user_message = {"role": "user", "content": prompt}
        st.session_state.messages.append(user_message)

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            response = st.write_stream(stream_chat(st.session_state.messages))

        st.session_state.messages.append({"role": "assistant", "content": response})
