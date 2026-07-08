import random

# List of words
words = ["python", "apple", "banana", "laptop", "school"]

# Choose a random word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Number of chances
attempts = 6

print("🎮 Welcome to Hangman!")

while attempts > 0:
    display_word = ""

    # Display guessed letters and underscores
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check if player won
    if "_" not in display_word:
        print("🎉 Congratulations! You guessed the word:", word)
        break

    guess = input("Guess a letter: ").lower()

    # Avoid duplicate guesses
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    # Wrong guess
    if guess not in word:
        attempts -= 1
        print("❌ Wrong guess!")
        print("Remaining attempts:", attempts)

# Game over
if attempts == 0:
    print("💀 Game Over!")
    print("The word was:", word)