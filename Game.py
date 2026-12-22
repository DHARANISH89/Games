import random

def play_codebreaker():
    digits = random.sample("0123456789", 4)
    secret = "".join(digits)
    attempts = 0

    print("Welcome to Codebreaker! Guess the 4-digit code (unique digits).")

    while True:
        guess = input("\nEnter 4 digits (or 'q' to quit): ").strip()
        if guess.lower() == "q":
            print(f"The code was {secret}.")
            break
        if len(guess) != 4 or not guess.isdigit() or len(set(guess)) != 4:
            print("Invalid input. Enter 4 unique digits (e.g., 1234).")
            continue

        attempts += 1
        bulls = sum(s == g for s, g in zip(secret, guess))
        cows = sum(g in secret for g in guess) - bulls

        if bulls == 4:
            print(f"Solved! The code was {secret}. Attempts: {attempts}")
            break
        print(f"Result: {bulls} Bulls, {cows} Cows")

if __name__ == "__main__":
    play_codebreaker()