
from langgraph.graph import StateGraph, START, END

from app.state import ChatState
from app.nodes.classifier import classify_question


# 1. Database Node (temporary)
def database_node(state: ChatState):
    return {
        "context": "Payment database lookup will be implemented here."
    }


# 2. RAG Node (temporary)
def rag_node(state: ChatState):
    return {
        "context": "Course information retrieval will be implemented here."
    }


# 3. API Node (temporary)
def api_node(state: ChatState):
    return {
        "context": "Service status checking will be implemented here."
    }


# 4. General Node (temporary)
def general_node(state: ChatState):
    return {
        "context": "General question processing will be implemented here."
    }


# 5. Answer Node
def answer_node(state: ChatState):
    return {
        "answer": state.get("context", "No information available.")
    }


# 6. Routing Function
def route_question(state: ChatState):

    category = state.get("category", "general")

    return category


# 7. Create Graph
builder = StateGraph(ChatState)


# 8. Register Nodes
builder.add_node("classifier", classify_question)
builder.add_node("database", database_node)
builder.add_node("rag", rag_node)
builder.add_node("api", api_node)
builder.add_node("general", general_node)
builder.add_node("answer", answer_node)


# 9. Connect START to Classifier
builder.add_edge(START, "classifier")


# 10. Conditional Routing
builder.add_conditional_edges(
    "classifier",
    route_question,
    {
        "payment": "database",
        "course": "rag",
        "api": "api",
        "general": "general"
    }
)


# 11. Connect all route nodes to Answer
builder.add_edge("database", "answer")
builder.add_edge("rag", "answer")
builder.add_edge("api", "answer")
builder.add_edge("general", "answer")


# 12. Connect Answer to END
builder.add_edge("answer", END)


# 13. Compile Graph
chatbot = builder.compile()
