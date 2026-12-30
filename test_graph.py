from app.graph import chatbot

result = chatbot.invoke({
    "question": "What is LangGraph?"
})

print("\n========== CHATBOT RESULT ==========")
print("Question:", result.get("question"))
print("Category:", result.get("category"))
print("Context:", result.get("context"))
print("Answer:", result.get("answer"))
print("====================================")