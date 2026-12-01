import random

# Number Guessing Game

print("===================================")
print("       NUMBER GUESSING GAME")
print("===================================")

# Generate a random number
secret_number = random.randint(1, 100)

attempts = 0

print("\nI have selected a number between 1 and 100.")
print("Can you guess the correct number?")

while True:

    guess = int(input("\nEnter your guess: "))
    attempts += 1

    if guess < secret_number:
        print("Hint: Too Low! Try a bigger number.")

    elif guess > secret_number:
        print("Hint: Too High! Try a smaller number.")

    else:
        print("\nCongratulations! You won!")
        print("The correct number is:", secret_number)
        print("Total attempts:", attempts)
        break

print("\nThank you for playing!")
