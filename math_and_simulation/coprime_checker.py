"""Greatest Common Divisor (GCD) and Coprime Checker."""

import math


def main() -> None:
    try:
        num1 = int(input("Enter the first integer: "))
        num2 = int(input("Enter the second integer: "))
    except ValueError:
        print("Invalid input. Please enter whole numbers.")
        return

    divisor = math.gcd(num1, num2)
    print(f"The GCD of {num1} and {num2} is {divisor}.")

    if divisor == 1:
        print("The numbers are relatively prime (coprime).")
    else:
        print("The numbers are not relatively prime.")


if __name__ == "__main__":
    main()
