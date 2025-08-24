import random
import datetime
import time


def get_num() -> int:
    current_time = datetime.datetime.now()
    seed_value = int(current_time.timestamp())
    random.seed(seed_value)
    return random.randint(1, 100)


# Enter your choice: 2

# Great! You have selected the Medium difficulty level.
# Let's start the game!


# Enter your guess: 50
# Incorrect! The number is less than 50.
def get_guess(prompt: str) -> int:
    while True:
        try:
            user_input = input(prompt).strip()
            return int(user_input)
        except ValueError:
            print("That's not a valid integer. Please try again.")


def get_duration(time_start: float, time_end: float) -> tuple[int, int]:
    duration = time_end - time_start
    minutes = duration // 60

    seconds = duration % 60

    return int(minutes), int(seconds)


def main():
    DIFF_MAP = {
        1: {"text": "Easy", "guesses": 10},
        2: {"text": "Medium", "guesses": 5},
        3: {"text": "Hard", "guesses": 3},
    }
    high_scores = {
        "Easy": 0,
        "Medium": 0,
        "Hard": 0,
    }
    rounds = 0
    while True:
        print(
            """Welcome to the Number Guessing Game!
    I'm thinking of a number between 1 and 100.
    You have 5 chances to guess the correct number.

    Please select the difficulty level:
    1. Easy (10 chances)
    2. Medium (5 chances)
    3. Hard (3 chances)
    """
        )
        if rounds:
            print(f"\nRounds Played: {rounds}\n")
        mode = input("Enter your choice: ")
        try:
            mode = int(mode)
            if mode not in range(1, 4):
                raise ValueError
                continue
        except:
            print("Please enter a number from 1 to 3")
            continue
        print(
            f"\nGreat! You have selected the {DIFF_MAP[mode]['text']} difficulty level."
        )
        if high_scores[DIFF_MAP[mode]["text"]]:
            print(
                f"--- Your High Score for this difficulty is {high_scores[DIFF_MAP[mode]['text']]} guesses! ---"
            )
        print("Let's start the game!")

        num_guesses = DIFF_MAP[mode]["guesses"]
        num = get_num()
        strikes = 0

        start = time.time()
        while num_guesses != strikes:
            guess = get_guess("Enter your guess: ")
            strikes += 1

            if guess == num:
                end = time.time()
                mins, secs = get_duration(start, end)

                print(
                    f"Congratulations! You guessed the correct number in {strikes} attempts."
                )
                print(
                    f"It only took you {mins} minutes and {secs} seconds to get it right!\n"
                )

                if high_scores[DIFF_MAP[mode]["text"]]:
                    high_scores[DIFF_MAP[mode]["text"]] = min(
                        high_scores[DIFF_MAP[mode]["text"]], strikes
                    )
                else:
                    high_scores[DIFF_MAP[mode]["text"]] = strikes

                break

            elif guess > num:
                print(f"Incorrect! The number is less than {guess}\n")

            else:
                print(f"Incorrect! The number is greater than {guess}\n")

            if num_guesses == strikes:
                print(f"You Failed! Correct number was {num}\n")

        keep_playing = (
            input("Try Again? Type Y to continue, any other button to stop. ")
            .strip()
            .lower()
        )
        if keep_playing == "y":
            rounds += 1
            print("")
            continue


if __name__ == "__main__":
    main()
