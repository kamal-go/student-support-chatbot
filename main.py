from app.graph import chatbot


def main():

    print("\n===================================")
    print("     STUDENT SUPPORT CHATBOT")
    print("===================================")
    print("Ask your questions below.")
    print("Type 'exit' to close the chatbot.")
    print("-----------------------------------")

    while True:

        question = input("\nYou: ").strip()

        if question.lower() in ["exit", "quit"]:
            print("\nThank you for using Student Support Chatbot!")
            break

        if not question:
            print("Please enter a question.")
            continue

        student_id = input(
            "Student ID (press Enter if not applicable): "
        ).strip()

        try:
            result = chatbot.invoke({
                "question": question,
                "student_id": student_id
            })

            print("\n---------- CHATBOT RESPONSE ----------")
            print(f"Category: {result.get('category', 'Unknown')}")

            if result.get("context"):
                print(f"\nContext:\n{result['context']}")

            print(f"\nBot: {result.get('answer', 'No answer generated.')}")
            print("--------------------------------------")

        except Exception as error:
            print(f"\nSomething went wrong: {error}")


if __name__ == "__main__":
    main()