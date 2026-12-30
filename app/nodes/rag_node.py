
from app.state import ChatState
from app.rag.retrieval import retrieve_documents


def rag_node(state: ChatState):

    question = state["question"]

    documents = retrieve_documents(
        question,
        number_of_results=3
    )

    if not documents:
        context = "No relevant course information found."

    else:
        context = "\n\n".join(documents)

    return {
        "context": context
    }
