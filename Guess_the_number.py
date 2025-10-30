import random

def guess_number():
    number = random.randint(1, 100)
    guess = int(input("Guess the number (between 1 and 100): "))
    attempts = 1

    while guess != number:
        if guess > number:
            print("Lower number please!")
        else:
            print("Higher number please!")
        attempts += 1
        guess = int(input("Try again: "))

    print(f" You guessed the number {number} correctly in {attempts} attempts!")

guess_number()
