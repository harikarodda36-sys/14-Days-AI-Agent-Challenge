
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.3
)

question = "Explain what an AI Agent is."

personalities = [
    "You are a patient teacher who explains concepts to beginners.",
    "You are a strict examiner. Give a precise and formal explanation.",
    "You are a friendly person who explains everything using cricket examples."
]

for personality in personalities:
    print("\n" + "=" * 60)
    print("SYSTEM MESSAGE:", personality)
    print("=" * 60)

    reply = llm.invoke([
        ("system", personality),
        ("human", question)
    ])

    print(reply.content)
