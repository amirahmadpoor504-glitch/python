def is_prime(number):
    if number < 2:
        return False

    for i in range(2, number):
        if number % i == 0:
            return False

    return True


def filter_primes(numbers):
    primes = []

    for number in numbers:
        if is_prime(number):
            primes.append(number)

    return primes


numbers = [2, 4, 7, 9, 11, 15, 17, 20]

result = filter_primes(numbers)

print(result)