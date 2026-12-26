
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.exceptions import OutputParserException

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet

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


# Step 3: Generate 5 structured flashcards
def make_flashcards(topic):
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """You are an AI/ML tutor.
            Generate exactly 5 beginner-friendly flashcards.
            Each card must have a short question and a clear,
            technically accurate one-line answer.
            Stay focused on the given topic.
            Return exactly 5 cards in the cards field."""
        ),
        (
            "human",
            """Generate a FlashcardSet for this topic: {topic}

            Return:
            - topic: the given topic
            - cards: exactly 5 question-answer objects

            Do not return an empty cards list."""
        )
    ])

    card_chain = prompt | llm.with_structured_output(FlashcardSet)

    result = card_chain.invoke({"topic": topic})

    print("Generated flashcards:", len(result.cards))
    print(result)

    if len(result.cards) != 5:
        raise ValueError(
            f"Expected exactly 5 flashcards, but received {len(result.cards)}."
        )

    return result


# Step 4: Generate 3 structured quiz questions
def make_quiz(topic):

    # Generate a topic explanation
    source_prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """You are an accurate AI/ML tutor.

            Explain the given topic using simple and technically
            correct language.

            Instructions:
            - Include important concepts and definitions.
            - Do not invent facts.
            - Stay focused on the requested topic.
            - Make the explanation suitable for beginners."""
        ),
        (
            "human",
            "Explain this topic: {topic}"
        )
    ])

    source_chain = source_prompt | llm | StrOutputParser()

    source_explanation = source_chain.invoke({"topic": topic})

    print("\n===== TOPIC EXPLANATION =====")
    print(source_explanation)

    # Generate structured quiz questions
    quiz_prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """You are an educational quiz generator.

            Generate exactly 3 beginner-friendly questions
            using ONLY the supplied topic explanation.

            Rules:
            - Every question must have exactly 4 options.
            - All four options must be different.
            - Exactly one option must be correct.
            - correct_answer must contain the exact text
              of the correct option.
            - Include a clear explanation for the correct answer.
            - Avoid ambiguous questions.
            - Do not create questions with multiple valid answers.
            - Do not invent facts.
            - Select correct_answer directly by copying one option exactly.
            - Never create a correct_answer that is not present in options.
            - Make sure the explanation supports the selected correct_answer.
            - Before returning, compare correct_answer against all four options.
            - Do not generate correct_index. Python calculates it."""
        ),
        (
            "human",
            """Create a QuizSet about {topic}.

            Use this explanation as your only source:

            {source}

            Return exactly 3 questions.

            Each question must contain:
            - question
            - exactly 4 options
            - correct_answer
            - explanation

            Do not include correct_index."""
        )
    ])

    quiz_chain = quiz_prompt | llm.with_structured_output(QuizSet)

    # Retry quiz generation up to 3 times if validation fails
    for attempt in range(1, 4):
        try:
            print(f"\nGenerating quiz... Attempt {attempt}/3")

            result = quiz_chain.invoke({
                "topic": topic,
                "source": source_explanation
            })

            print("Quiz generated successfully!")
            break

        except OutputParserException as error:
            print(f"Quiz validation failed on attempt {attempt}.")

            if attempt == 3:
                raise RuntimeError(
                    "Quiz generation failed after 3 attempts."
                ) from error

    # Validate the quiz
    if len(result.questions) != 3:
        raise ValueError(
            f"Expected exactly 3 questions, but received {len(result.questions)}."
        )

    for question in result.questions:

        if len(question.options) != 4:
            raise ValueError("Each question must have exactly 4 options.")

        if not question.explanation.strip():
            raise ValueError("Answer explanation cannot be empty.")

        # Verify that Python calculated the correct index
        correct_option = question.options[question.correct_index]

        if (
            correct_option.strip().casefold()
            != question.correct_answer.strip().casefold()
        ):
            raise ValueError(
                "Correct answer does not match correct_index."
            )

    print("\nQuiz generated and structurally validated.")

    return result
