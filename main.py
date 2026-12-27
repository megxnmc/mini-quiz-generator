from config import llm
from quiz_generator import QuizGenerator

def display_quiz(topic, result):
    """Print a quiz question and answer in a readable format."""
    print()
    print("-" * 50)
    print(f"Topic: {topic}")
    print("-"  * 50)
    print(f"Question: \n{result['question']}")
    input("\nPress Enter to see the answer...")
    print(f"Answer: \n{result['answer']}")

def main():
    quiz = QuizGenerator(llm)

    topic = input("Enter a topic for the quiz: ").strip()

    if not topic:
        print("No topic entered.")
        return

    print("Generating your quiz...")
    result = quiz.generate(topic)
    display_quiz(topic, result)

if __name__ == "__main__":
    main()