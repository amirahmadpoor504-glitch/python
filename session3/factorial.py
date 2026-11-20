number = int(input("Enter a positive number: "))

result = 1

if number < 0:
    print("Invalid number.")
else:
    for i in range(1, number + 1):
        result *= i

    print(f"Factorial: {result}")
