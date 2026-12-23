
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama


def get_llm():
    load_dotenv()

    provider = os.getenv("LLM_PROVIDER", "groq").lower()

    if provider == "groq":
        return ChatGroq(
            model="openai/gpt-oss-20b",
            temperature=0.3,
            reasoning_effort="low"
        )

    elif provider == "ollama":
        return ChatOllama(
            model="llama3.2:1b",
            temperature=0.3
        )

    else:
        raise ValueError(f"Unsupported LLM provider: {provider}")
