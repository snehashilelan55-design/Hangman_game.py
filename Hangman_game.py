import random

words = ["apple", "tiger", "house", "chair", "bread"]

word = random.choice(words)

guessed_word = ["_"] * len(word)

wrong_guesses = 0
max_wrong = 6

print("Welcome to Hangman Game!")

while wrong_guesses < max_wrong and "_" in guessed_word:

    print("\nWord:", " ".join(guessed_word))
    print("Wrong guesses left:", max_wrong - wrong_guesses)

    guess = input("Enter a letter: ").lower()

    if guess in word:
        print("Correct!")

        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess

    else:
        print("Wrong!")
        wrong_guesses += 1

if "_" not in guessed_word:
    print("\nYou Won!")
else:
    print("\nYou Lost!")

print("The word was:", word)