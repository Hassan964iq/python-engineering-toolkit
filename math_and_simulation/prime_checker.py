"""Prime Number Checker Utility."""

import math


def is_prime(number: int) -> bool:
    """Return True if the given integer is a prime number."""
    if number < 2:
        return False
    for divisor in range(2, math.isqrt(number) + 1):
        if number % divisor == 0:
            return False
    return True


def main() -> None:
    try:
        value = int(input("Enter an integer: "))
    except ValueError:
        print("Invalid input. Please enter a whole number.")
        return

    if is_prime(value):
        print(f"{value} is a prime number.")
    else:
        print(f"{value} is not a prime number.")


if __name__ == "__main__":
    main()
