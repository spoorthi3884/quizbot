# ==========================================
#          QUIZ MASTER BOT v1.0
# ==========================================

import os


# ==========================================
#              QUIZ BANK
# ==========================================

quiz_bank = {

    "Maths": [
        {
            "question": "What is 2 + 2?",
            "answer": "4"
        },
        {
            "question": "What is 10 - 3?",
            "answer": "7"
        },
        {
            "question": "What is 5 × 5?",
            "answer": "25"
        },
        {
            "question": "What is 100 ÷ 10?",
            "answer": "10"
        },
        {
            "question": "What is 12 × 2?",
            "answer": "24"
        }
    ],

    "Geography": [
        {
            "question": "What is the capital of Japan?",
            "answer": "Tokyo"
        },
        {
            "question": "What is the capital of France?",
            "answer": "Paris"
        },
        {
            "question": "Which is the largest continent?",
            "answer": "Asia"
        },
        {
            "question": "Which country has the Great Barrier Reef?",
            "answer": "Australia"
        },
        {
            "question": "What is the capital of India?",
            "answer": "New Delhi"
        }
    ],

    "Python": [
        {
            "question": "Which keyword is used to create a loop?",
            "answer": "for"
        },
        {
            "question": "Which function is used to display output?",
            "answer": "print"
        },
        {
            "question": "Which function gets input from the user?",
            "answer": "input"
        },
        {
            "question": "Which data type stores True or False?",
            "answer": "boolean"
        },
        {
            "question": "Which symbol starts a comment in Python?",
            "answer": "#"
        }
    ]
}


# ==========================================
#              HELPER FUNCTIONS
# ==========================================

def show_line():
    print("=" * 50)


def show_categories():

    category_names = list(quiz_bank.keys())

    print()
    print("Available Categories:")
    print()

    for i, name in enumerate(category_names, start=1):
        print(i, "-", name)


def choose_category():

    category_names = list(quiz_bank.keys())

    while True:

        show_categories()

        choice = input(
            "\nChoose category number or name: "
        ).strip()

        if choice == "":
            print("Please enter a category.")
            continue

        # User enters a number
        if choice.isdigit():

            number = int(choice)

            if 1 <= number <= len(category_names):

                return category_names[number - 1]

            print("Invalid category number.")
            continue

        # User enters category name
        for name in category_names:

            if choice.lower() == name.lower():

                return name

        print("Category not found.")
        print("Please choose one of the available categories.")


# ==========================================
#          CHOOSE DIFFICULTY
# ==========================================

def choose_difficulty():

    while True:

        print()
        print("Difficulty:")
        print("1 - Easy")
        print("2 - Hard")

        choice = input(
            "Choose difficulty: "
        ).strip().lower()

        if choice == "1" or choice == "easy":

            return "Easy"

        elif choice == "2" or choice == "hard":

            return "Hard"

        else:

            print("Invalid difficulty. Please choose Easy or Hard.")


# ==========================================
#          VIEW PAST SCORES
# ==========================================

def read_scores():

    scores = []

    try:

        file = open("scores.txt", "r")

        lines = file.readlines()

        file.close()

        for line in lines:

            line = line.strip()

            if line:
                scores.append(line)

    except FileNotFoundError:

        pass

    return scores


def view_scores():

    show_line()
    print("                 LEADERBOARD")
    show_line()

    scores = read_scores()

    if len(scores) == 0:

        print("No scores yet!")

    else:

        for i, score in enumerate(scores, start=1):

            print(i, ".", score)

    show_line()


# ==========================================
#          CALCULATE LEADERBOARD RANK
# ==========================================

def get_rank(player, score, total_questions):

    scores = read_scores()

    current_score = score

    all_scores = []

    for line in scores:

        try:

            # Example:
            # Spoorthi | Python | Hard | Score: 4/5

            score_part = line.split("Score:")[1]

            score_value = score_part.split("/")[0]

            old_score = int(score_value.strip())

            all_scores.append(old_score)

        except (IndexError, ValueError):

            continue

    all_scores.append(current_score)

    all_scores.sort(reverse=True)

    rank = all_scores.index(current_score) + 1

    return rank


# ==========================================
#              SAVE SCORE
# ==========================================

def save_score(
    player,
    category,
    difficulty,
    score,
    total_questions
):

    file = open("scores.txt", "a")

    file.write(
        player
        + " | "
        + category
        + " | "
        + difficulty
        + " | Score: "
        + str(score)
        + "/"
        + str(total_questions)
        + "\n"
    )

    file.close()


# ==========================================
#              PLAY QUIZ
# ==========================================

def play_quiz():

    show_line()
    print("                 START QUIZ")
    show_line()

    # -------------------------------
    # Player name
    # -------------------------------

    while True:

        player = input(
            "What is your name? "
        ).strip()

        if player != "":
            break

        print("Name cannot be empty.")


    # -------------------------------
    # Category
    # -------------------------------

    chosen_category = choose_category()


    # -------------------------------
    # Difficulty
    # -------------------------------

    difficulty = choose_difficulty()


    # -------------------------------
    # Select questions
    # -------------------------------

    all_questions = quiz_bank[chosen_category]

    if difficulty == "Easy":

        questions = all_questions[:3]

    else:

        questions = all_questions


    # -------------------------------
    # Quiz information
    # -------------------------------

    print()
    show_line()

    print("Player     :", player)
    print("Category   :", chosen_category)
    print("Difficulty :", difficulty)
    print("Questions  :", len(questions))

    show_line()

    input("\nPress ENTER to start...")


    # ======================================
    #             QUIZ LOOP
    # ======================================

    score = 0
    question_number = 1

    for item in questions:

        print()
        print(
            "Question",
            question_number,
            "of",
            len(questions)
        )

        print(item["question"])

        user_answer = input("Your answer: ")

        user_answer = user_answer.lower().strip()

        # Empty answer
        if user_answer == "":

            print(
                "No answer entered."
            )

            print(
                "Wrong. The answer was",
                item["answer"]
            )

        elif user_answer == item["answer"].lower():

            print("Correct!")

            score = score + 1

        else:

            print(
                "Wrong. The answer was",
                item["answer"]
            )

        question_number += 1


    # ======================================
    #             SAVE RESULT
    # ======================================

    save_score(
        player,
        chosen_category,
        difficulty,
        score,
        len(questions)
    )


    # ======================================
    #          CALCULATE RANK
    # ======================================

    rank = get_rank(
        player,
        score,
        len(questions)
    )


    # ======================================
    #             END SCREEN
    # ======================================

    print()
    show_line()
    print("              QUIZ COMPLETE!")
    show_line()

    print()
    print("Player     :", player)
    print("Category   :", chosen_category)
    print("Difficulty :", difficulty)
    print(
        "Score      :",
        score,
        "/",
        len(questions)
    )

    print(
        "Leaderboard Rank : #",
        rank
    )

    print()


    # ======================================
    #             FEEDBACK
    # ======================================

    percentage = (
        score / len(questions)
    ) * 100

    if score == len(questions):

        print("🏆 PERFECT SCORE!")
        print("Absolutely amazing!")

    elif percentage >= 50:

        print("🎉 GOOD JOB!")
        print("You're doing great!")

    else:

        print("💪 KEEP PRACTISING!")
        print("You'll improve with every attempt.")

    show_line()

    print("Your score has been saved!")

    input("\nPress ENTER to return to the menu...")


# ==========================================
#              WELCOME SCREEN
# ==========================================

def welcome():

    print()
    show_line()
    print("       WELCOME TO QUIZ MASTER BOT")
    show_line()

    print()
    print("Test your knowledge.")
    print("Choose a category.")
    print("Choose your difficulty.")
    print("Beat your previous score!")

    show_line()


# ==========================================
#                MAIN MENU
# ==========================================

while True:

    welcome()

    print()
    print("1 - Play Quiz")
    print("2 - View Leaderboard")
    print("3 - Exit")

    choice = input(
        "\nChoose an option: "
    ).strip()


    # ======================================
    #              PLAY
    # ======================================

    if choice == "1":

        play_quiz()


    # ======================================
    #          LEADERBOARD
    # ======================================

    elif choice == "2":

        view_scores()

        input(
            "\nPress ENTER to return to the menu..."
        )


    # ======================================
    #               EXIT
    # ======================================

    elif choice == "3":

        print()
        show_line()
        print("Thanks for playing!")
        print("See you next time 👋")
        show_line()

        break


    # ======================================
    #          INVALID OPTION
    # ======================================

    else:

        print()
        print(
            "Invalid option. Please choose 1, 2, or 3."
        )