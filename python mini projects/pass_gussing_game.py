import random


easy_words = ["apple", "train", "monkey", "india", "tiger"]
medium_words = ["elephant", "giraffe", "computer", "python", "jupiter"]
hard_words = ["caterpillar", "extraordinary", "unbelievable", "incomprehensible", "characteristic"]

print("Welcome to the password guessing game!")
print("Choose a difficulty level:")

level = input("enter difficulty :").lower()
if level == "easy":
    secret = random.choice(easy_words)
elif level == "medium":
    secret = random.choice(medium_words)
elif level == "hard":
    secret = random.choice(hard_words)
else:
    print("Invalid difficulty level. Defaulting to Easy.")
    secret = random.choice(easy_words)


attempts = 0
print("\n guess the secret password:")

while True:
    guess = input("enter your guess")
    attempts += 1

    if guess == secret:
        print(f"Congratulations! You've guessed the password '{secret}' in {attempts} attempts.")
        break
    hint = ""

    for i in range(len(secret)):
        if i < len(guess) and guess[i] == secret[i]:
            hint += guess[i]
        else:
            hint += "_"
            print("Hint:", hint)

            print("game over")