import random

GREEN = "\033[92m"
RED = "\033[91m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RESET = "\033[0m"

words = ["python", "coding", "laptop", "screen", "script"]
secret_word = random.choice(words)
guessed_letters = []
wrong_guesses = 0
max_wrong = 6

print(f"{CYAN}Welcome to Hangman!{RESET}")
print(f"You have {YELLOW}{max_wrong}{RESET} wrong guesses allowed.")

while wrong_guesses < max_wrong:
    display = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print(f"\nWord: {CYAN}{display.strip()}{RESET}")

    if "_" not in display:
        print(f"{GREEN}You won! The word was: {secret_word}{RESET}")
        break

    guess = input("Guess a letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print(f"{YELLOW}Please enter a single valid letter.{RESET}")
        continue

    if guess in guessed_letters:
        print(f"{YELLOW}You already guessed that letter.{RESET}")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print(f"{GREEN}Good guess!{RESET}")
    else:
        wrong_guesses += 1
        print(f"{RED}Wrong guess! Remaining chances: {max_wrong - wrong_guesses}{RESET}")

if wrong_guesses == max_wrong:
    print(f"\n{RED}Game Over! The word was: {secret_word}{RESET}")