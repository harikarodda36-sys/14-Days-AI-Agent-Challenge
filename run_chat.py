
from studybuddy.chat import chat

history = []

print("StudyBuddy is ready! Type 'exit' to stop.\n")

while True:
    user_text = input("You: ").strip()

    if user_text.lower() in {"exit", "quit"}:
        print("StudyBuddy: Goodbye!")
        break

    if not user_text:
        continue

    try:
        reply, history = chat(history, user_text)
        print(f"StudyBuddy: {reply}\n")

    except Exception as e:
        print(f"Error: {e}")
