
from langgraph.graph import StateGraph, START, END

from app.state import ChatState
from app.nodes.classifier import classify_question

from app.nodes.database_node import database_node
from app.nodes.rag_node import rag_node
from app.nodes.api_node import api_node
from app.nodes.general_node import general_node


# 5. Answer Node
import ollama

MODEL_NAME = "qwen2.5:1.5b"



def answer_node(state: ChatState):

    question = state["question"]
    context = state.get("context", "")

    prompt = f"""
    You are a friendly, concise student support assistant.

    Rules:
    1. Answer using ONLY the facts in Context.
       Never guess or invent reasons, dates, or policies.

    2. Address the student by name if available.
       Write naturally and keep the answer to 1-3 sentences.

    3. If Context shows a status but does not explain WHY,
       state the recorded status and clarify that the
       specific reason is not available in the records.

    4. If Context is empty or unrelated to the question,
       say that the requested information is unavailable.

    5. Distinguish between a service being operational,
       unavailable, and its status being unknown.
       Missing configuration does not mean the service is down.

    6. Recommend next steps only when supported by Context.
       Do not invent contact details or procedures.

    Student question:
    {question}

    Context:
    {context}

    Provide a clear and simple answer.
    """

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {"role": "user", "content": prompt}
        ],
        options={"temperature": 0}
    )

    answer = response.message.content

    return {"answer": answer}

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {"role": "user", "content": prompt}
        ],
        options={"temperature": 0}
    )

    answer = response.message.content

    return {"answer": answer}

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
builder.add_edge("api", END)
builder.add_edge("general", END)


# 12. Connect Answer to END
builder.add_edge("answer", END)


# 13. Compile Graph
chatbot = builder.compile()
