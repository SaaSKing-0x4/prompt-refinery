"""
Prompt Refinery - An interactive prompt-engineering coach.

A Streamlit app that transforms raw, underspecified prompts into elite-level,
production-ready prompts through rigorous Socratic clarification. The agent
NEVER optimizes a prompt until it has first asked exhaustive clarifying questions
grounded in canonical prompt-engineering research.

Supported LLMs: Anthropic Claude, OpenAI (GPT/o-series), Groq (for Grok-3).
Users supply their own API keys via .env or the sidebar.

Usage:
    streamlit run app.py
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import streamlit as st
from dotenv import load_dotenv

# ---------------------------------------------------------------------------
# Configuration & constants
# ---------------------------------------------------------------------------

APP_TITLE = "Prompt Refinery"
APP_ICON = "\U0001f52c"  # microscope emoji
SYSTEM_PROMPT_PATH = Path(__file__).parent / "system_prompt.txt"

PROVIDERS: dict[str, dict[str, Any]] = {
    "Anthropic (Claude)": {
        "env_key": "ANTHROPIC_API_KEY",
        "models": [
            "claude-opus-4-6",
            "claude-sonnet-4-5-20250929",
            "claude-haiku-4-5-20251001",
        ],
        "default_model": "claude-sonnet-4-5-20250929",
    },
    "OpenAI": {
        "env_key": "OPENAI_API_KEY",
        "models": [
            "o3-mini",
            "o3",
            "gpt-4.1",
            "gpt-4.1-mini",
            "gpt-4.1-nano",
        ],
        "default_model": "gpt-4.1",
    },
    "Groq (Grok-3)": {
        "env_key": "GROQ_API_KEY",
        "models": [
            "llama-3.3-70b-versatile",
            "llama-3.1-8b-instant",
            "mixtral-8x7b-32768",
        ],
        "default_model": "llama-3.3-70b-versatile",
    },
}

# ---------------------------------------------------------------------------
# Load environment variables from .env (if present)
# ---------------------------------------------------------------------------

load_dotenv()


def load_system_prompt() -> str:
    """Read the system prompt from the companion text file."""
    try:
        return SYSTEM_PROMPT_PATH.read_text(encoding="utf-8")
    except FileNotFoundError:
        st.error(
            f"System prompt file not found at `{SYSTEM_PROMPT_PATH}`. "
            "Make sure `system_prompt.txt` is in the same directory as `app.py`."
        )
        st.stop()


# ---------------------------------------------------------------------------
# LLM client helpers
# ---------------------------------------------------------------------------


def call_anthropic(
    api_key: str,
    model: str,
    system: str,
    messages: list[dict[str, str]],
) -> str:
    """Send a chat completion request to the Anthropic Messages API."""
    import anthropic

    client = anthropic.Anthropic(api_key=api_key)
    response = client.messages.create(
        model=model,
        max_tokens=4096,
        system=system,
        messages=messages,
    )
    # response.content is a list of ContentBlock; concatenate text blocks.
    return "".join(block.text for block in response.content if block.type == "text")


def call_openai(
    api_key: str,
    model: str,
    system: str,
    messages: list[dict[str, str]],
) -> str:
    """Send a chat completion request to the OpenAI Chat Completions API."""
    from openai import OpenAI

    client = OpenAI(api_key=api_key)
    full_messages = [{"role": "system", "content": system}, *messages]
    response = client.chat.completions.create(
        model=model,
        messages=full_messages,
        max_tokens=4096,
    )
    return response.choices[0].message.content or ""


def call_groq(
    api_key: str,
    model: str,
    system: str,
    messages: list[dict[str, str]],
) -> str:
    """Send a chat completion request via the Groq SDK (OpenAI-compatible)."""
    from groq import Groq

    client = Groq(api_key=api_key)
    full_messages = [{"role": "system", "content": system}, *messages]
    response = client.chat.completions.create(
        model=model,
        messages=full_messages,
        max_tokens=4096,
    )
    return response.choices[0].message.content or ""


PROVIDER_CALLERS = {
    "Anthropic (Claude)": call_anthropic,
    "OpenAI": call_openai,
    "Groq (Grok-3)": call_groq,
}


def get_completion(
    provider: str,
    api_key: str,
    model: str,
    system: str,
    messages: list[dict[str, str]],
) -> str:
    """Dispatch to the correct provider and return the assistant's text."""
    caller = PROVIDER_CALLERS[provider]
    return caller(api_key=api_key, model=model, system=system, messages=messages)


# ---------------------------------------------------------------------------
# Streamlit page setup
# ---------------------------------------------------------------------------

st.set_page_config(
    page_title=APP_TITLE,
    page_icon=APP_ICON,
    layout="centered",
    initial_sidebar_state="expanded",
)

# Minimal custom CSS for a clean chat experience.
st.markdown(
    """
    <style>
    /* Tighten spacing around chat messages */
    .stChatMessage { padding-top: 0.5rem; padding-bottom: 0.5rem; }
    /* Make the header stand out */
    h1 { margin-bottom: 0 !important; }
    .subtitle { color: #666; margin-top: -0.5rem; margin-bottom: 1.5rem; font-size: 1.05rem; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title(f"{APP_ICON} {APP_TITLE}")
st.markdown(
    '<p class="subtitle">Paste a prompt. Answer clarifying questions. Get an elite-level rewrite.</p>',
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Sidebar: provider, model, and API key selection
# ---------------------------------------------------------------------------

with st.sidebar:
    st.header("Settings")

    provider = st.selectbox(
        "LLM Provider",
        options=list(PROVIDERS.keys()),
        index=0,
        help="Choose which LLM backend to use for the refinement agent.",
    )

    provider_info = PROVIDERS[provider]
    model = st.selectbox(
        "Model",
        options=provider_info["models"],
        index=provider_info["models"].index(provider_info["default_model"]),
    )

    # Try to load key from env; let user override in sidebar.
    env_key_name = provider_info["env_key"]
    default_key = os.getenv(env_key_name, "")
    api_key = st.text_input(
        f"{env_key_name}",
        value=default_key,
        type="password",
        help=f"Loaded from .env ({env_key_name}) if available. You can override here.",
    )

    st.divider()

    if st.button("Clear conversation", use_container_width=True):
        st.session_state.pop("messages", None)
        st.rerun()

    st.markdown(
        "---\n"
        "**How it works:**\n"
        "1. Paste your raw prompt.\n"
        "2. Answer the clarifying questions.\n"
        "3. Receive an optimized, annotated prompt.\n\n"
        "*Your API key is never stored — it lives only in your session.*"
    )

# ---------------------------------------------------------------------------
# Session state: conversation history
# ---------------------------------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages: list[dict[str, str]] = []

# Render existing chat history.
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---------------------------------------------------------------------------
# Chat input handling
# ---------------------------------------------------------------------------

system_prompt = load_system_prompt()

if user_input := st.chat_input("Paste a prompt to refine, or answer a question..."):
    # Guard: require an API key.
    if not api_key:
        st.error(
            f"Please enter your **{env_key_name}** in the sidebar (or set it in `.env`)."
        )
        st.stop()

    # Append user message and display it.
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Call the LLM.
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                assistant_reply = get_completion(
                    provider=provider,
                    api_key=api_key,
                    model=model,
                    system=system_prompt,
                    messages=st.session_state.messages,
                )
            except Exception as exc:
                error_type = type(exc).__name__
                st.error(
                    f"**{error_type}:** {exc}\n\n"
                    "Check your API key, model selection, and network connection."
                )
                # Remove the user message we just added so they can retry.
                st.session_state.messages.pop()
                st.stop()

        st.markdown(assistant_reply)

    # Persist assistant reply.
    st.session_state.messages.append({"role": "assistant", "content": assistant_reply})
