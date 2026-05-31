import streamlit as st
from groq import Groq


def get_llm_response(prompt: str) -> str:
    """Send a prompt to Groq API and return the text response."""
    try:
        api_key = st.secrets.get("GROQ_API_KEY", "")
        if not api_key or api_key == "your_groq_api_key_here":
            raise Exception("API key not configured. Please check secrets.toml.")

        client = Groq(api_key=api_key)

        chat_completion = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model="llama-3.1-8b-instant",
            temperature=0.5,
            max_tokens=1024,
        )

        return chat_completion.choices[0].message.content

    except Exception as e:
        error_msg = str(e)
        if "rate_limit" in error_msg.lower() or "429" in error_msg:
            raise Exception("Too many requests. Please wait a moment and try again.")
        raise Exception(f"LLM Error: {error_msg}")
