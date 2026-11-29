answers = ["paris", "four", "jupiter"]
questions = ["Capital of France?", "How many sides has a square?", "Largest planet?"]
score = 0
for q, a in zip(questions, answers):
    if input(q + " ").lower() == a:
        score += 1
print("Score:", score)
