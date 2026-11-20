balance = 1_000_000

while True:
    print("\n========== ATM ==========")
    print("1. Check Balance")
    print("2. Withdraw")
    print("3. Deposit")
    print("4. Exit")
    print("=========================")

    choice = input("Choose an option: ")

    if choice == "1":
        print(f"Your balance: {balance} Toman")

    elif choice == "2":
        amount = int(input("Enter withdrawal amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
        elif amount > balance:
            print("Not enough balance.")
        else:
            balance -= amount
            print("Withdrawal successful!")
            print(f"New balance: {balance} Toman")

    elif choice == "3":
        amount = int(input("Enter deposit amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
        else:
            balance += amount
            print("Deposit successful!")
            print(f"New balance: {balance} Toman")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid option. Please try again.")