
from app.state import ChatState
from app.database.db import get_payment_details


def database_node(state: ChatState):

    student_id = state.get("student_id")

    if not student_id:
        return {
            "context": "Please provide your student ID to check payment details."
        }

    payment = get_payment_details(student_id)

    if payment is None:
        return {
            "context": f"No payment record found for {student_id}."
        }

    student_name, course_name, payment_status = payment

    context = (
        f"Student: {student_name}\n"
        f"Course: {course_name}\n"
        f"Payment Status: {payment_status}"
    )

    return {"context": context}
