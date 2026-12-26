from pydantic import BaseModel, Field, field_validator, model_validator


class Flashcard(BaseModel):
    question: str = Field(
        description="A short question about the topic"
    )
    answer: str = Field(
        description="A clear, one-line answer"
    )


class FlashcardSet(BaseModel):
    topic: str
    cards: list[Flashcard]


class QuizQuestion(BaseModel):
    question: str = Field(
        description="A beginner-friendly quiz question"
    )
    options: list[str] = Field(
        min_length=4,
        max_length=4,
        description="Exactly four different answer options"
    )
    correct_answer: str = Field(
        description="The exact text of the one correct option"
    )
    correct_index: int = Field(
        default=0,
        ge=0,
        le=3,
        description="Zero-based index calculated from correct_answer"
    )
    explanation: str = Field(
        description="Why the correct answer is factually correct"
    )

    @field_validator("options")
    @classmethod
    def validate_options(cls, options):
        if any(not option.strip() for option in options):
            raise ValueError("Options cannot be empty.")

        normalized_options = [
            option.strip().casefold() for option in options
        ]

        if len(set(normalized_options)) != 4:
            raise ValueError("All four options must be different.")

        return options

    @model_validator(mode="before")
    @classmethod
    def calculate_correct_index(cls, data):
        if not isinstance(data, dict):
            return data

        options = data.get("options")
        answer = data.get("correct_answer")

        if not isinstance(options, list) or not isinstance(answer, str):
            return data

        matches = [
            index
            for index, option in enumerate(options)
            if isinstance(option, str)
            and option.strip().casefold() == answer.strip().casefold()
        ]

        if len(matches) != 1:
            raise ValueError(
                "correct_answer must match exactly one option."
            )

        data = dict(data)
        data["correct_index"] = matches[0]

        return data


class QuizSet(BaseModel):
    topic: str
    questions: list[QuizQuestion]