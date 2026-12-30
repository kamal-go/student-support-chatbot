from app.graph import chatbot

result = chatbot.invoke({
    "question": "Why is my fee payment pending?",
    "student_id": "STU002"
})

print("\n========== CHATBOT RESULT ==========")
print("Question:", result.get("question"))
print("Category:", result.get("category"))
print("Context:", result.get("context"))
print("Answer:", result.get("answer"))
print("====================================")