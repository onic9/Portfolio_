questions = {
    "Capital of India?": "delhi",
    "2 + 2 = ?": "4",
    "Which language is this?": "python",
    "Largest planet?": "jupiter",
    "H2O is?": "water"
}
score = 0
for q, ans in questions.items():
    user = input(q + " ").lower()
    if user == ans:
        print("Correct")
        score += 1
    else:
        print("Wrong, answer is", ans)
print("Your Score:", score, "/", len(questions))
