Questions = {
    "q1": {
    "question":"Which planet in our Solar System has the highest number of confirmed natural satellites (moons)?",
    "options":["Earth","Mars","Saturn","Neptune"],
    "correct": "C"
    },
    "q2": {
        "question":"What is the capital city of Australia?",
        "options":["Sydney","Canberra","Melbourne","Perth"],
        "correct": "B"
    },
    "q3": {
        "question":"Which author wrote the classic 1813 novel Pride and Prejudice?",
        "options":["Jane Austen","Charlotte Brontë","Mary Shelley","George Eliot"],
        "correct": "A"
    }
}
letters = ["A", "B", "C", "D"]
score = 0
ans = True
for question in Questions.values():
    ans = True
    print(question["question"])
    opts=question["options"]
    for index, opt in enumerate(opts):
        print(letters[index], opt)

    while ans == True:
        b = input("Tell me your answer: ").upper()
        if b in letters:
            if b == question["correct"]:
                print("Your answer is right!")
                score = score + 1
            else:
                print("Your answer is wrong!")
            ans = False
        else:
            print("Choose letter from the given options")
            ans = True
print(f"Your total score is {score}/{(len(Questions))}")
