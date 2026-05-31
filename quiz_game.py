# Quiz Game

score = 0

questions = [
    {
        "question": "What is the capital of France?",
        "answer": "paris"
    },
    {
        "question": "Which programming language is known as the language of the web?",
        "answer": "javascript"
    },
    {
        "question": "What is 5 + 3?",
        "answer": "8"
    }
]

print("Welcome to the Quiz Game!")
print("--------------------------")

for q in questions:
    user_answer = input(q["question"] + " ").strip().lower()

    if user_answer == q["answer"]:
        print("Correct!\n")
        score += 1
    else:
        print(f"Wrong! Correct answer is {q['answer'].title()}\n")

print("--------------------------")
print("Quiz Finished!")
print(f"Your Score: {score}/{len(questions)}")

percentage = (score / len(questions)) * 100
print(f"Percentage: {percentage:.2f}%")
