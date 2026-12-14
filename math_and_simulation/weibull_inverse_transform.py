"""Weibull Random Variate Generator using the Inverse Transform Method."""

import numpy as np


def generate_weibull_samples(beta: float, alpha: float, size: int) -> np.ndarray:
    """Generate Weibull-distributed random samples via inverse transform sampling."""
    u = np.random.uniform(0.0, 1.0, size)
    return alpha * (-np.log(1.0 - u)) ** (1.0 / beta)


def main() -> None:
    beta = 5.0
    alpha = 1.5
    size = 1000

    samples = generate_weibull_samples(beta, alpha, size)
    print("First 20 generated Weibull samples:")
    print(np.round(samples[:20], 3))


if __name__ == "__main__":
    main()
