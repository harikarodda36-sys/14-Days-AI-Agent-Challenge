
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

question = "Explain an AI Agent using a funny real-life example."

for temp in [0, 1]:

    llm = ChatGroq(
       model="openai/gpt-oss-20b",
       temperature=temp,
       reasoning_effort="low",
       max_tokens=4096
)

    reply = llm.invoke([
        ("system", "You are a creative teacher."),
        ("human", question)
    ])

    print("\nTemperature:", temp)
    print("-" * 40)
    print("Response:", repr(reply.content))
    print("Metadata:", reply.response_metadata)
