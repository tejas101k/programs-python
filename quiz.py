import random
questions = [
    {"question": "what is 2+3", "answer": "5"},
    {"question": "what is 6-2", "answer": "4"},
    {"question": "what is 3+1", "answer": "4"},
    {"question": "what is 5-3", "answer": "2"}
]
score = 0
print("random simple quiz")
for i in range(3):
    q = random.choice(questions)
    answer = input(q["question"] + " ")
    if answer == q["answer"]:
        print("good")
        score = score + 1
    else:
        print("no correct answer is " + q["answer"])
print("final score " + str(score) + " out of 3")
print("all games ready")
