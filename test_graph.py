
from app.graph import chatbot

question = "Why is my fee payment pending?"

result = chatbot.invoke({
    "question": question
})

print("\nQuestion:", result["question"])
print("Category:", result["category"])
print("Context:", result["context"])
print("Answer:", result["answer"])
