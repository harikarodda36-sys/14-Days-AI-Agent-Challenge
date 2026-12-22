
from dotenv import load_dotenv
from langchain_groq import ChatGroq

def get_llm():
    load_dotenv()

    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0.3,
        reasoning_effort="low"
    )

    return llm
