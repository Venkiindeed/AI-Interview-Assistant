from graph import graph

def run():
    role = input("Enter role (Data Scientist): ")
    level = "easy"
    asked_questions = []

    while True:

        state = {
            "role": role,
            "level": level,
            "asked_questions": asked_questions
        }
        
        result = graph.invoke(state)
        question = result["question"]

        print("\nQuestion:", question)
        asked_questions.append(question)

        
        answer = input("\nYour Answer: ")

        
        state.update({
            "question": question,
            "answer": answer
        })

        result = graph.invoke(state)

        print("\nFeedback:\n", result["feedback"])

        level = result["level"]

        cont = input("\nContinue? (y/n): ")
        if cont.lower() != "y":
            break

if __name__ == "__main__":
    run()