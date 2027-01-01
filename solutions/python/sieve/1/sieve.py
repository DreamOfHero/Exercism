"""Find all prime numbers up to a given limit using the Sieve of Eratosthenes."""


def primes(limit):
    # There are no primes below 2, so building the sieve would be wasted work
    if limit < 2:
        return []
    numbers = init_flags(limit)
    current = 2
    # A composite number up to limit always has a factor not greater than its square root
    while current * current <= limit:
        if numbers[current]:
            # Smaller multiples were already marked by smaller primes
            multiple = current * current
            while multiple <= limit:
                numbers[multiple] = False
                multiple += current
        current += 1
    return only_primes(numbers)


def init_flags(limit):
    numbers = []
    # One extra slot makes each index match the number it represents
    for number in range(0, limit + 1):
        # 0 and 1 are not prime by definition and the sieve would never unmark them
        if number < 2:
            numbers.append(False)
        else:
            numbers.append(True)
    return numbers


def only_primes(numbers):
    result = []
    # The index is the number itself, the value only says whether it survived the sieve
    for index in range(0, len(numbers)):
        if numbers[index]:
            result.append(index)
    return result