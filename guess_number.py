import random

best_score = None

while True:

    print("\n===== NUMBER GUESSING GAME =====")
    print("1. Easy (1-10)")
    print("2. Medium (1-50)")
    print("3. Hard (1-100)")

    difficulty = input("Choose difficulty: ")

    if difficulty == "1":
        max_num = 10

    elif difficulty == "2":
        max_num = 50

    elif difficulty == "3":
        max_num = 100

    else:
        print("Invalid choice!")
        continue

    secret_number = random.randint(1, max_num)

    attempts = 0

    print(f"\nGuess a number between 1 and {max_num}")

    while True:

        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

        except ValueError:
            print("Please enter a valid number.")
            continue

        if guess < secret_number:
            print("Too Low!")

        elif guess > secret_number:
            print("Too High!")

        else:
            print("\nCongratulations!")
            print("You guessed the number correctly.")
            print("Attempts:", attempts)

            if best_score is None or attempts < best_score:
                best_score = attempts
                print("New Best Score!")

            print("Best Score:", best_score)
            break

    replay = input("\nPlay Again? (yes/no): ").lower()

    if replay != "yes":
        print("Thanks for playing!")
        break