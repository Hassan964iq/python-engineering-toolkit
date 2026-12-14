"""Hull-Dobell Theorem Checker for Linear Congruential Generators (LCG).

Checks whether an LCG defined by X_{n+1} = (a * X_n + c) mod m
achieves a full period of length m.
"""

from math import gcd
import sympy


def check_hull_dobell(a: int, c: int, m: int) -> dict[str, bool]:
    """Evaluate the three Hull-Dobell full-period conditions."""
    cond_coprime = gcd(m, c) == 1
    prime_factors = sympy.factorint(m).keys()
    cond_prime_factors = all((a - 1) % q == 0 for q in prime_factors)
    cond_divisible_by_4 = (m % 4 != 0) or ((a - 1) % 4 == 0)

    return {
        "gcd(m, c) == 1": cond_coprime,
        "(a - 1) divisible by all prime factors of m": cond_prime_factors,
        "If 4 divides m, then 4 divides (a - 1)": cond_divisible_by_4,
    }


def main() -> None:
    a = 5
    c = 5
    m = 8

    results = check_hull_dobell(a, c, m)
    print(f"Hull-Dobell Check for a={a}, c={c}, m={m}:")
    for description, is_met in results.items():
        status = "MET" if is_met else "NOT MET"
        print(f" - {description}: {status}")

    if all(results.values()):
        print("Result: Full period conditions are satisfied.")
    else:
        print("Result: Full period conditions are NOT satisfied.")


if __name__ == "__main__":
    main()
