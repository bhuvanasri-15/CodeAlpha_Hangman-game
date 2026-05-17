import random

words = ["python", "apple", "table", "chair", "plant"]
word = random.choice(words)
guessed = []
tries = 6

print("Welcome to Hangman!")

while tries > 0:
    display = ""
    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "
    print("\nWord:", display)

    guess = input("Guess a letter: ").lower()

    if guess in guessed:
        print("Already guessed!")
        continue

    guessed.append(guess)

    if guess not in word:
        tries -= 1
        print("Wrong guess! Tries left:", tries)

    if all(letter in guessed for letter in word):
        print("🎉 You won! The word was:", word)
        break
else:
    print("❌ You lost! The word was:", word)