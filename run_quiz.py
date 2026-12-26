
from studybuddy.chains import make_quiz

topic = input("Enter a topic for your quiz: ")

quiz = make_quiz(topic)

score = 0

print("\n===== STUDYBUDDY QUIZ =====\n")

for number, question in enumerate(quiz.questions, start=1):
    print(f"\nQuestion {number}: {question.question}")

    for index, option in enumerate(question.options, start=1):
        print(f"{index}. {option}")

    while True:
        try:
            answer = int(input("Enter your answer (1-4): "))

            if 1 <= answer <= 4:
                break

            print("Please enter a number between 1 and 4.")

        except ValueError:
            print("Please enter a valid number.")

    if answer - 1 == question.correct_index:
        print("Correct! ")
        score += 1
    else:
        correct_answer = question.options[question.correct_index]
        print(f"Incorrect! Correct answer: {correct_answer}")

print("\n===== QUIZ RESULT =====")
print(f"Your score: {score}/{len(quiz.questions)}")
