"""Mamdani Fuzzy Logic Tipping Controller.

Computes a suggested tip percentage based on service and food quality
ratings (0 to 10) using triangular membership functions.
"""

import matplotlib.pyplot as plt
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl


def build_tipping_system() -> tuple[ctrl.ControlSystemSimulation, ctrl.Consequent]:
    """Create and configure the fuzzy tipping control system."""
    service = ctrl.Antecedent(np.arange(0, 11, 1), "service")
    food = ctrl.Antecedent(np.arange(0, 11, 1), "food")
    tip = ctrl.Consequent(np.arange(0, 26, 1), "tip")

    service["poor"] = fuzz.trimf(service.universe, [0, 0, 5])
    service["average"] = fuzz.trimf(service.universe, [0, 5, 10])
    service["good"] = fuzz.trimf(service.universe, [5, 10, 10])

    food["bad"] = fuzz.trimf(food.universe, [0, 0, 5])
    food["ok"] = fuzz.trimf(food.universe, [0, 5, 10])
    food["delicious"] = fuzz.trimf(food.universe, [5, 10, 10])

    tip["low"] = fuzz.trimf(tip.universe, [0, 0, 13])
    tip["medium"] = fuzz.trimf(tip.universe, [0, 13, 25])
    tip["high"] = fuzz.trimf(tip.universe, [13, 25, 25])

    rule1 = ctrl.Rule(service["poor"] | food["bad"], tip["low"])
    rule2 = ctrl.Rule(service["average"], tip["medium"])
    rule3 = ctrl.Rule(service["good"] | food["delicious"], tip["high"])

    tipping_ctrl = ctrl.ControlSystem([rule1, rule2, rule3])
    return ctrl.ControlSystemSimulation(tipping_ctrl), tip


def main() -> None:
    tipping_sim, tip_var = build_tipping_system()

    tipping_sim.input["service"] = 8
    tipping_sim.input["food"] = 6

    tipping_sim.compute()
    suggested_tip = round(tipping_sim.output["tip"], 2)
    print(f"Suggested tip: {suggested_tip}%")

    tip_var.view(sim=tipping_sim)
    plt.show()


if __name__ == "__main__":
    main()
