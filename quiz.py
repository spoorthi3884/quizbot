questions = [
    {"question": "What is 2 + 2?", "answer": "4"},
    {"question": "What colour is the sky?", "answer": "blue"},
    {"question": "What is the capital of France?", "answer": "Paris"},
    {"question": "What is 5 + 5?", "answer": "10"},
    {"question": "What is the capital of Japan?", "answer": "Tokyo"},
    {"question": "How many days are in a week?", "answer": "7"},
    {"question": "What language are we learning?", "answer": "python"},
    {"question": "What keyword is used to create a loop?", "answer": "for"}
]

score = 0
for item in questions:
    user_answer = input(item["question"] + " ")

    if user_answer.lower() == item["answer"].lower():
        print("Correct!")
        score = score + 1
    else:
        print("Wrong. The answer was", item["answer"])

print("Quiz over! You scored", score, "out of", len(questions))

if score == len(questions):
    print("Perfect score! Amazing!")
elif score >= len(questions) / 2:
    print("Good job!")
else:
    print("Keep practising — you will get there!")
    user_answer = input(item["question"] + " ")
user_answer = user_answer.lower().strip()

if user_answer == item["answer"].lower():
    print("Correct!")
else:
    print("Wrong. The answer was", item["answer"])