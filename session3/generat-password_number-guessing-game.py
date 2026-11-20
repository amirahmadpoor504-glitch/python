import random

while True:
    print("\n========== MAIN MENU ==========")
    print("1. Password Generator")
    print("2. Number Guessing Game")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        length = int(input("Enter password length: "))

        if length <= 0:
            print("Invalid password length.")
        else:
            characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@#$%&*!"
            password = ""

            for i in range(length):
                password += random.choice(characters)

            print(f"Your password: {password}")

    elif choice == "2":
        secret_number = random.randint(1, 100)
        luck=7

        print("\nGuess the number between 1 and 100!")

        for i in range(luck):
            print(f"You have {luck} attempts.")
            guess = int(input("Enter your guess: "))

            if guess == secret_number:
                print("You win!")
                break

            elif guess < secret_number:
                print("Too low!")

            else:
                print("Too high!")

            luck-=1

        else:
            print("You lose!")
            print(f"The secret number was: {secret_number}")

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid option. Please try again.")

