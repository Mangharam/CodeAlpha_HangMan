import random

words = ["apple", "mango", "grape", "peach", "lemon"]

word = random.choice(words)

guessed_letters = []
tries = 6

print("Welcome to Hangman Game")

while tries > 0:
    display = ""

    for letter in word:
        if letter in guessed_letters:
            display = display + letter
        else:
            display = display + "_"

    print("Word:", display)

    if "_" not in display:
        print("You won! The word was:", word)
        break

    guess = input("Enter a letter: ")

    if guess in word:
        guessed_letters.append(guess)
        print("Correct guess!")
    else:
        tries = tries - 1
        print("Wrong guess! Tries left:", tries)

if tries == 0:
    print("Game Over! The word was:", word)
