import random

number = random.randint(1, 10)
guess = float(input("Guess a number between 1 and 10: ").strip())

if guess == number:
    print("Correct!")
else:
    print(f"Wrong! The number was {number}")
