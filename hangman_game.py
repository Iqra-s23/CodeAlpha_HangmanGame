import random

# List of predefined words
word_list = ["python", "apple", "mango", "banana", "orange"]

# Select a random word
secret_word = random.choice(word_list)

# Variables
guessed_letters = []
attempts_left = 6

print("=================================")
print("      WELCOME TO HANGMAN GAME    ")
print("=================================")
print("Guess the hidden word one letter at a time.")
print(f"You have {attempts_left} attempts.\n")

# Game loop
while attempts_left > 0:

    # Display guessed word
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Word:", display_word)

    # Check if player has won
    if "_" not in display_word:
        print("\n🎉 Congratulations!")
        print("You guessed the word correctly:", secret_word)
        break

    # Take input from user
    guess = input("\nEnter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.")
        continue

    # Check if letter was already guessed
    if guess in guessed_letters:
        print("You already guessed this letter.")
        continue

    # Store guessed letter
    guessed_letters.append(guess)

    # Check guess
    if guess in secret_word:
        print("✅ Correct Guess!")
    else:
        attempts_left -= 1
        print("❌ Wrong Guess!")
        print("Attempts Left:", attempts_left)

    print()

# If player loses
if attempts_left == 0:
    print("\n💔 Game Over!")
    print("The correct word was:", secret_word)

print("\nThank you for playing Hangman Game!")