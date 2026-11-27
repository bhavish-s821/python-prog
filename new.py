import random


def get_guess(low, high):
    """Prompt until the user enters a valid integer in range."""
    while True:
        try:
            guess = int(input(f"Guess a number between {low} and {high}: "))
            if low <= guess <= high:
                return guess
            print(f"Please enter a number between {low} and {high}.")
        except ValueError:
            print("That's not a valid number. Try again.")


def play_game(low=1, high=100, max_attempts=7):
    secret = random.randint(low, high)
    print(f"\nI'm thinking of a number between {low} and {high}.")
    print(f"You have {max_attempts} attempts.\n")

    for attempt in range(1, max_attempts + 1):
        guess = get_guess(low, high)

        if guess == secret:
            print(f"Correct! You got it in {attempt} attempt(s).")
            return
        elif guess < secret:
            print("Too low.")
        else:
            print("Too high.")

        print(f"Attempts left: {max_attempts - attempt}\n")

    print(f"Out of attempts. The number was {secret}.")


def main():
    print("=== Number Guessing Game ===")
    while True:
        play_game()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()