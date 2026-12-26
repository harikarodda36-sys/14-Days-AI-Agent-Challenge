
# Day 5 – Structured Output: Flashcards and Quizzes

## What I Learned

Today I learned how to generate structured data using Large Language Models (LLMs).

Key concepts:

1. Structured Output – Organizes LLM responses into predictable formats.
2. Pydantic – Defines data models and validates generated data.
3. with_structured_output() – Generates responses according to a defined schema.
4. Field Validation – Checks individual field requirements.
5. Model Validation – Validates relationships between multiple fields.

## What I Implemented

### 1. Flashcard Generation

- Created Flashcard and FlashcardSet Pydantic models.
- Implemented make_flashcards(topic).
- Generated exactly five flashcards for a given topic.
- Each flashcard contains a question and an answer.

### 2. Quiz Generation

- Created QuizQuestion and QuizSet Pydantic models.
- Implemented make_quiz(topic).
- Generated exactly three quiz questions.
- Each question contains four unique answer options.
- Validated the correct answer.
- Automatically calculated the correct answer index (0–3).
- Added retry logic for structural validation failures.

### 3. Terminal Quiz Application

- Displayed questions and answer options.
- Accepted user answers from 1 to 4.
- Checked answers using the correct answer index.
- Calculated and displayed the final score.

## Testing

Tested StudyBuddy with these topics:

- Prompt Templates
- AI Agents

Successfully generated flashcards and quiz questions and ran the terminal scoring application.

## Model Mistake and Learning

During testing, I discovered that an LLM can generate structurally valid but factually incorrect or ambiguous quiz questions.

For example, in the AI Agents quiz, the explanation described Deep Learning as a technique used to analyze complex data, but the generated quiz selected Machine Learning as the correct answer.

This taught me that:

- Structured output does not guarantee factual accuracy.
- Pydantic validates structure and field constraints, not factual correctness.
- Generated questions and answers need additional quality checks.

## Technologies Used

- Python
- LangChain
- Pydantic
- Ollama (Llama 3.2 1B)
- VS Code

## Key Takeaway

I learned that structured output makes LLM responses easier to validate and integrate into applications. However, structural correctness and factual correctness are different.

## Screenshots

![Flashcards](../screenshots/day05-flashcards.png.png)

![Quiz Questions](../screenshots/day05-quiz-questions.png)

![Quiz Result](../screenshots/day05-quiz-result.png)

**Day 5 – Completed!**
