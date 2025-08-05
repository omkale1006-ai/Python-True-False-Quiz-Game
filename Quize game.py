questions = [
    {
        "question": "Python is a case-sensitive language.",
        "answer": "True"
    },
    {
        "question": "The 'print' function is used to receive input from the user.",
        "answer": "False"
    },
    {
        "question": "Tuples in Python are immutable.",
        "answer": "True"
    },
    {
        "question": "HTML stands for HyperText Markup Language.",
        "answer": "True"
    },
    {
        "question": "In Python, '==' is used to assign a value.",
        "answer": "False"
    },
    {
        "question": "The 'def' keyword is used to define a function in Python.",
        "answer": "True"
    },
    {
        "question": "List is a built-in data type in Python.",
        "answer": "True"
    },
    {
        "question": "The CSS property 'color' is used to set background color.",
        "answer": "False"
    },
    {
        "question": "The loop 'for i in range(5)' runs 5 times.",
        "answer": "True"
    },
    {
        "question": "IDLE is a Python compiler.",
        "answer": "False"
    }
]

score = 0

for i in range(len(questions)):
    q = questions[i]
    print(F"Q{i+1}.",q["question"])
    user_anser = input("Enter your option (True/False)").title()
    if user_anser == q['answer']:
        print("Your answer is correct")
        score += 1
        # print(score)
    else:
        print("Your answer is incorrect")
        score -= 1
        print(score)
print("Your Total score is ", score)
