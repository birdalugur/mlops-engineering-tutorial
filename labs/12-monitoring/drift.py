"""İki pencere arasındaki kaba PSI hesabı."""

import math


def psi(expected: list[float], actual: list[float]) -> float:
    if len(expected) != len(actual) or not expected:
        raise ValueError("kovalar aynı uzunlukta olmalı")
    total_e = sum(expected) or 1
    total_a = sum(actual) or 1
    score = 0.0
    for exp, act in zip(expected, actual):
        pe = max(exp / total_e, 1e-6)
        pa = max(act / total_a, 1e-6)
        score += (pa - pe) * math.log(pa / pe)
    return score
