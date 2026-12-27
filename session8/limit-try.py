attempts = 3

while attempts > 0:
    filename = input(f"Enter file name ({attempts} attempts remaining): ")

    try:
        with open(filename, "r") as f:
            print(f.read())
            break

    except FileNotFoundError:
        print("Error: File not found.")
        attempts -= 1

else:
    print("Access denied.")