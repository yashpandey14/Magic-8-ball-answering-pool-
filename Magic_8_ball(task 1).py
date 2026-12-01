#Task 1 - Magic 8-Ball
import random

RESPONSES = {
    "serious": ["Yes, definitely.", "Ask again later.", "No chance.",
                "It is certain.", "Very doubtful.", "Signs point to yes."],
    "funny": ["My crystal ball is buffering...", "Ask your cat, she knows more.",
              "Yes, but only if you share your snacks.", "Absolutely not. Next!",
              "The universe left me on read."],
    "motivational": ["Yes, and you've got this!", "Not yet - keep going!",
                     "Believe in yourself, the answer is yes.",
                     "Every no brings you closer to a yes."],
}


def pick_category():
    options = list(RESPONSES) + ["mixed"]
    while True:
        choice = input(f"Choose a mode {options}: ").lower()
        if choice in options:
            return choice
        print("Please pick any modes from the list.")


def get_answer(category):
    if category == "mixed":
        pool = []

        for lst in RESPONSES.values():
            for r in lst:
                pool.append(r)
    else:
        pool = RESPONSES[category]
    return random.choice(pool)


def main():
    print("/// MAGIC 8-BALL /// (write 'quit' to leave)")
    category = pick_category()
    while True:
        question = input("\nAsk the universe a question: ")
        if question.lower() == "quit":
            print("See you again!")
            break
        if not question:
            print("Ask any question please!")
            continue
        if question.lower() == "mode":
            category = pick_category()
            continue
        print("Your Destiny: ", get_answer(category))


if __name__ == "__main__":
    main()
