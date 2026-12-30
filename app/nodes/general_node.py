
import ollama

from app.state import ChatState

MODEL_NAME = "qwen2.5:1.5b"


def general_node(state: ChatState):

    question = state["question"]

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": """
                You are a helpful student support assistant.

                Answer general knowledge questions clearly
                and accurately.

                Keep answers simple and concise.
                If you are unsure about something, say so.
                """
            },
            {
                "role": "user",
                "content": question
            }
        ],
        options={"temperature": 0}
    )

    answer = response.message.content

    return {"answer": answer}
