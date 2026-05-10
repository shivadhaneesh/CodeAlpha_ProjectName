import random

words = ["apple", "tiger", "chair", "table", "phone"]
word = random.choice(words)

guessed = []
chances = 6

while chances > 0:
    display = ""
    
    for letter in word:
        if letter in guessed:
            display += letter
        else:
            display += "_"
    
    print("Word:", display)

    guess = input("Enter letter: ")

    if guess in word:
        guessed.append(guess)
    else:
        chances -= 1
        print("Wrong! Chances left:", chances)

    if "_" not in display:
        print("You won!")
        break

if chances == 0:
    print("You lost! Word was:", word)
