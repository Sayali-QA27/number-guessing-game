import random

def play_game():
    print("Welcome to Number Guessing Game")
    print("Guess a number between 1 and 10")

    number = random.randint(1, 10)
    attempts = 0

    while True:
        guess = int(input("Enter number (1-10): "))
        attempts += 1

        if guess == number:
            print("Correct!")
            print("Total attempts:", attempts)
            break
        elif guess < number:
            print("Too low")
        else:
            print("Too high")

play_game()
