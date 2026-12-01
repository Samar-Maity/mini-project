# Number Guessing Game – Python Mini Project

## 1. Introduction
The Number Guessing Game is a simple Python-based mini project. In this game, the computer generates a random number between 1 and 100. The user has to guess the correct number.

The program provides hints such as "Too High" or "Too Low" after every guess. It also tracks the total number of attempts.

## 2. Objectives
- Generate a random number.
- Accept guesses from the user.
- Provide hints after every guess.
- Track the total number of attempts.
- Improve logical thinking and programming skills.

## 3. Technologies Used
- Programming Language: Python
- IDE: Visual Studio Code
- Module: Random
- Operating System: Windows

## 4. Features
- Random number generation.
- User input.
- High and low hints.
- Attempt counting.
- Automatic game completion when the correct number is guessed.

## 5. Python Source Code

```python
import random

print("===================================")
print("       NUMBER GUESSING GAME")
print("===================================")

secret_number = random.randint(1, 100)
attempts = 0

print("Guess a number between 1 and 100")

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
```

## 6. How to Run
1. Install Python.
2. Download the project.
3. Open the folder in VS Code.
4. Run the Python file.

Command:
`python "number guessing game.py"`

## 7. Python Concepts Used
- Variables
- Random number generation
- While loop
- If-elif-else statements
- Input and output
- Break statement

## 8. Future Improvements
- Add difficulty levels.
- Add a scoring system.
- Add a maximum attempt limit.
- Add a Play Again option.

## 9. Conclusion
The Number Guessing Game is an interesting beginner-level Python project. It helps students understand basic Python concepts and improve programming and problem-solving skills.

## Author
**Samar Maity**
