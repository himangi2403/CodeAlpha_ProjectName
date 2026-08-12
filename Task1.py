#Task 1
import random

# 1. Setup predefined word list
words = ["python", "coding", "program", "laptop", "screen"]
secret_word = random.choice(words)

# 2. Track game state variables
guessed_letters = []
incorrect_guesses = 0
max_attempts = 6

print("--- Welcome to Hangman! ---")

# 3. Main game loop
while incorrect_guesses < max_attempts:
    # Display the current word progress
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print("\nWord to guess: " + display_word.strip())
    print(f"Incorrect guesses left: {max_attempts - incorrect_guesses}")

    # Check if the player won
    if "_" not in display_word:
        print("\nCongratulations! You guessed the word correctly!")
        break

    # Get player input
    guess = input("Guess a letter: ").lower()

    # Validate the input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single valid letter.")
        continue
    if guess in guessed_letters:
        print("You already guessed that letter. Try another one.")
        continue

    # Process the guess
    guessed_letters.append(guess)
    if guess in secret_word:
        print(f"Good job! '{guess}' is in the word.")
    else:
        print(f"Sorry, '{guess}' is not in the word.")
        incorrect_guesses += 1

# 4. Handle game over loss
if incorrect_guesses == max_attempts:
    print(f"\nGame Over! You ran out of guesses. The word was: {secret_word}")