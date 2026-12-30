from typing import TypedDict


class ChatState(TypedDict, total=False):
    question: str
    category: str
    context: str
    answer: str
    student_id: str