import random

number = random.randint(1, 100)

print("Guess the number between 1 and 100")

while True:
    guess = int(input("Enter your guess: "))

    if guess < number:
        print("Higher!")

    elif guess > number:
        print("Lower!")

    else:
        print("Congratulations! Correct Guess.")
        break