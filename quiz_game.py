def show_menu():
    print("Welcome to the Quiz Game!")
    print("1. Start Quiz")
    print("2. Exit")


questions = [
    {
        "question": "What is 2+2?",
        "options": ["(a)3", "(b)4", "(c)5", "(d)6"],
        "answer": "b",
    },
    {
        "question": "What is the capital of India?",
        "options": ["(a)Banglore", "(b)Mumbai", "(c)New Jersey", "(d)New Delhi"],
        "answer": "d",
    },
    {
        "question": "What language is the code written in?",
        "options": ["(a)Python", "(b)C", "(c)C++", "(d)Java"],
        "answer": "a",
    },
]

while True:
    show_menu()

    choice = input("Enter your choice: ")
    if not choice.isdigit():
        print("Please enter a number.")
        continue
        # isdigit() checks if the input is a number before converting it,without it if user enter abc,it would crash with an error.
        # continue skips back to the top of the while loop and shows the menu again.

    choices = int(choice)

    print("You selected: ", choice)
    if choices == 1:
        print("Starting Quiz..")
        score = 0
        # Looping through the questions
        for q in questions:
            print("\n" + q["question"])  # Printing the question

            for option in q["options"]:  # looping through the options
                print(option)  # printing each option

            user_input = input("Enter your answer(a/b/c/d): ")

            if user_input == q["answer"]:
                print("Correct Answer!!")
                score += 1
            else:
                print("Wrong Answer.")

        print("\nQuiz finished!")
        print("\nYour final score is:", score, "/", len(questions))
    elif choices == 2:
        print("Exiting..")
        break
        # break exits the while True loop. Without it, the loop would run forever even after the quiz ends or the user exits.
    else:
        print("Invalid choice. Please try again.\n")
