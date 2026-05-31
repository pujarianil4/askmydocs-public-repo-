import os
from groq import Groq


def get_llm_response(prompt: str) -> str:
    try:
        api_key = os.environ.get("GROQ_API_KEY", "")
        if not api_key or api_key == "your_groq_api_key_here":
            raise Exception("GROQ_API_KEY not set. Check your .env file.")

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
