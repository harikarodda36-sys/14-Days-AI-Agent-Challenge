
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)

from studybuddy.llm import get_llm
from studybuddy.memory import message_based_trim


SYSTEM_PROMPT = """
You are StudyBuddy, a friendly and encouraging AI learning assistant.

Explain technical topics in simple English.
Be patient and supportive.
At the end of every explanation, ask one question
to check the student's understanding.
"""


def chat(history, user_text):

    # Initialize conversation with StudyBuddy's persona.
    if not history:
        history = [SystemMessage(content=SYSTEM_PROMPT)]

    # Add the user's latest message.
    history.append(HumanMessage(content=user_text))

    # Keep the system message and the last four messages.
    history = message_based_trim(history, max_messages=4)

    # Generate response using the conversation history.
    llm = get_llm()
    response = llm.invoke(history)

    # Add the AI response to conversation history.
    history.append(AIMessage(content=response.content))

    return response.content, history
