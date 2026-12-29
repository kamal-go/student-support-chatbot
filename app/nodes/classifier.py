
import json
import ollama

from app.state import ChatState


MODEL_NAME = "qwen2.5:1.5b"

CATEGORIES = ["payment", "course", "api", "general"]


def classify_question(state: ChatState):

    question = state["question"]

    prompt = f"""
        You are a strict category classifier for a student support chatbot.

        Choose exactly ONE category from:

        1. payment
        - Fee payment
        - Transaction status
        - Refunds
        - Failed or pending payments

        2. course
        - Course details
        - Syllabus
        - Lessons
        - Assignments
        - Learning materials

        3. api
        - Website or portal availability
        - Login errors
        - Server errors
        - API and application failures

        4. general
        - General knowledge
        - Questions unrelated to student services

        Examples:

        Question: What is included in the Python course?
        Category: course

        Question: Can I get a refund for my course fee?
        Category: payment

        Question: Why am I getting a 500 error on the portal?
        Category: api

        Question: Who developed Python?
        Category: general

        Question: Where can I download my assignment?
        Category: course

        Student question: {question}

        Return only JSON:
        {{"category": "one_category_here"}}
        """

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {"role": "user", "content": prompt}
        ],
        format="json",
        options={"temperature": 0}
    )

    result = json.loads(response.message.content)

    category = result["category"].lower()

    if category not in CATEGORIES:
        category = "general"

    return {"category": category}
