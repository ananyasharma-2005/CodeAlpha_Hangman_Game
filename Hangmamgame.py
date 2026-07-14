import random

words = ["apple" , "mango" , "boat" , "eagle" , "clock"]
word = random.choice(words)
guessed = ["_"] * len(word)

attempts = 6
guessed_letters = []

print("Welcome To The Hangman Game !")
print("Guess The Word")
print(" ".join(guessed))

while attempts > 0 and "_" in guessed:
    guess = input(" \nEnter a letter : ").lower()

    if not guess.isalpha() or len(guess) != 1:
        print("Please enter only alphabet : ")
        continue

    if guess in guessed_letters:
        print("\n You've already guess that letter")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct")

    for i in range(len(word)):
        if word[i] == guess:
             guessed[i] = guess
    else:
       attempts -= 1
       print("Wrong! Attempts left: ",attempts)
       print(" ".join(guessed))
if "_" not in guessed:
    print("Congratulations! You Win")
    print("The word was" , word)
else:
    print("Better luck next time")
    print("The word was" , word)