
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
            You are a knowledgeable and helpful student support assistant.

            Instructions:
            1. Answer general knowledge questions with accurate,
               factual and relevant information.
            2. Explain technical concepts using simple language.
            3. Do not invent facts, technical details or examples.
            4. If you are uncertain about an answer, clearly
               acknowledge your uncertainty.
            5. Keep answers concise and easy to understand.
            6. Do not confuse similarly named technologies,
               frameworks, libraries or databases.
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
