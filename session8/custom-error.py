def calculate_average(scores):
    if len(scores) == 0:
        raise ValueError("The scores list is empty.")

    return sum(scores) / len(scores)


grades = []

try:
    print(calculate_average(grades))

except ValueError as err:
    print(f"Error handled: {err}")