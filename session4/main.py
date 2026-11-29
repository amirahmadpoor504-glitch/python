
watchlist = []

while True:
    print("\n===== Watchlist Manager =====")
    print("1. Add Movie")
    print("2. Remove Movie")
    print("3. Sort Movies")
    print("4. Show Watchlist")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Movie name: ")
        year = int(input("Release year: "))
        rating = float(input("Rating: "))

        movie = (name, year, rating)
        watchlist.append(movie)

        print("Movie added successfully!")

    elif choice == "2":
        name = input("Enter movie name to remove: ")

        found = False

        for movie in watchlist:
            if movie[0].lower() == name.lower():
                watchlist.remove(movie)
                found = True
                print("Movie removed successfully!")
                break

        if not found:
            print("Movie not found!")

    elif choice == "3":
        watchlist.sort(key=lambda movie: movie[0].lower())
        print("Watchlist sorted successfully!")

    elif choice == "4":
        if not watchlist:
            print("Watchlist is empty!")
        else:
            print("\n===== Your Watchlist =====")

            for movie in watchlist:
                print(f"Name: {movie[0]}")
                print(f"Year: {movie[1]}")
                print(f"Rating: {movie[2]}")
                print("----------------------")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid option! Try again.")
