from app.nodes.classifier import classify_question

questions = [
    "Why is my fee payment pending?",
    "What is included in the Python course?",
    "Is the student portal working?",
    "What is LangGraph?",
    "Can I get a refund for my course fee?",
    "Where can I download my assignment?",
    "Why am I getting a 500 error on the portal?",
    "Who developed Python?"
]

for question in questions:

    state = {"question": question}

    result = classify_question(state)

    print(question, "=>", result["category"])