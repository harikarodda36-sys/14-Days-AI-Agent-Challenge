
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

llm = get_llm()

# Step 1: Explain a topic
explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an AI/ML tutor. Explain the topic specifically in the context of Large Language Models (LLMs). Use accurate facts, simple language, and an example. For temperature, explain that it controls randomness in token selection: lower values produce more predictable outputs, while higher values produce more varied outputs. Keep it under 120 words for a {level} learner."),
    ("human", "Explain {topic}."),
])

explain_chain = explain_prompt | llm | StrOutputParser()


# Step 2: Convert explanation into revision points
points_prompt = ChatPromptTemplate.from_template(
    "Turn this explanation into exactly 3 short revision bullet points. Preserve technical accuracy. Do not add unrelated information:\n\n{text}"
)

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)
