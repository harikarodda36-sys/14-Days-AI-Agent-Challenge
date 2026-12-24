from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

llm = get_llm()
# Step 1: Explain a topic
explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are an AI/ML tutor.

Explain the requested topic specifically in the context of
Large Language Models (LLMs).

Follow these technical facts:
- Tokens are units of text, such as words, subwords,
  or characters, processed by an LLM.
- Temperature controls randomness during text generation.
  Lower values generally produce more predictable outputs,
  while higher values allow more varied outputs.
- Context window is the amount of tokens a model can process 
as context when generating a response. Its supported size depends on the model.

Instructions:
- Explain only the requested topic.
- Use simple and technically accurate language.
- Include one relevant example.
- Do not invent facts or numbers.
- Keep the explanation under 120 words.
- Adjust the explanation for a {level} learner."""
    ),
    ("human", "Explain {topic}."),
])
explain_chain = explain_prompt | llm | StrOutputParser()

# Step 2: Convert explanation into revision points
points_prompt = ChatPromptTemplate.from_template(
    """Convert the explanation below into exactly 3 short
and technically accurate revision bullet points.

Instructions:
- Preserve the original meaning.
- Include only information supported by the explanation.
- Do not add unrelated examples or invented facts.

Explanation:
{text}"""
)

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)
