questions = [("2 + 2?", "4"), ("Capital of France?", "Paris"), ("5 x 3?", "15")]
score = 0
for question, answer in questions:
    if input(question + " ").strip().lower() == answer.lower():
        score += 1
print("Score:", score, "out of", len(questions))
