"""Check full probability laws and Werner-link moments by exact arithmetic."""

from collections import defaultdict
from fractions import Fraction
from itertools import product


SIGNS = (-1, 1)
SETTINGS = tuple(product((0, 1), repeat=2))
RESULTS = tuple(product(SIGNS, repeat=4))
I2 = ((1, 0), (0, 1))
Z = ((1, 0), (0, -1))
X = ((0, 1), (1, 0))
ZX = ((0, 1), (-1, 0))


def link_contraction(endpoint, center, visibility):
    """Trace with v|Phi+><Phi+| + (1-v)I/4 for real 2x2 factors."""
    bell = Fraction(sum(endpoint[i][j] * center[i][j] for i, j in SETTINGS), 2)
    endpoint_trace = endpoint[0][0] + endpoint[1][1]
    center_trace = center[0][0] + center[1][1]
    mixed = Fraction(endpoint_trace * center_trace, 4)
    return visibility * bell + (1 - visibility) * mixed


def endpoint_numerator(setting):
    return tuple(tuple(Z[i][j] + (-1) ** setting * X[i][j] for j in (0, 1)) for i in (0, 1))


def bell_measurement_law(left_visibility, right_visibility, x, z):
    """Evaluate the product of two endpoint projectors with both BSM projectors."""
    left_axis = endpoint_numerator(x)
    right_axis = endpoint_numerator(z)
    law = {}
    for a, c, b0, b1 in RESULTS:
        probability = Fraction(0)
        for center, central_sign in ((I2, 1), (Z, b0), (X, b1), (ZX, b0 * b1)):
            left_trace = link_contraction(I2, center, left_visibility)
            right_trace = link_contraction(I2, center, right_visibility)
            left_signal = link_contraction(left_axis, center, left_visibility)
            right_signal = link_contraction(right_axis, center, right_visibility)
            # The terms with only one endpoint signal vanish. The remaining
            # pair of endpoint numerators contributes (1/sqrt(2))^2 = 1/2.
            assert left_trace * right_signal == 0
            assert left_signal * right_trace == 0
            probability += central_sign * (
                left_trace * right_trace + a * c * left_signal * right_signal / 2
            )
        law[a, c, b0, b1] = probability / 16
    assert sum(law.values()) == 1
    assert min(law.values()) >= 0
    return law


def closed_form_law(visibility, x, z):
    return {
        (a, c, b0, b1): (1 + visibility * a * c * Fraction(b0 + (-1) ** (x + z) * b1, 2)) / 16
        for a, c, b0, b1 in RESULTS
    }


def classical_law(x, z, class_pairs, acceptance, bias):
    """Enumerate source signs, accept flags, and Bob's reported bits."""
    law = defaultdict(Fraction)
    for left_class, right_class in class_pairs:
        matched = left_class == right_class
        accept = acceptance[matched]
        for left_sign, right_sign in product(SIGNS, repeat=2):
            a = left_sign * (-1) ** (x * left_class)
            c = right_sign * (-1) ** (z * right_class)
            sign_product = left_sign * right_sign
            weight = Fraction(1, 4 * len(class_pairs))
            law[a, c, 0, 0] += weight * (1 - accept)
            for b0, b1 in product(SIGNS, repeat=2):
                if matched:
                    active_bit = (b0, b1)[left_class]
                    bob_probability = (1 + bias * active_bit * sign_product) / 4
                else:
                    bob_probability = Fraction(1, 4)
                law[a, c, b0, b1] += weight * accept * bob_probability
    assert sum(law.values()) == 1
    assert min(law.values()) >= 0
    return law


def check():
    link_grid = tuple(Fraction(k, 4) for k in range(5))
    quantum_cells = 0
    for left_visibility, right_visibility in product(link_grid, repeat=2):
        visibility = left_visibility * right_visibility
        scores = [Fraction(0), Fraction(0)]
        for x, z in SETTINGS:
            law = bell_measurement_law(left_visibility, right_visibility, x, z)
            assert law == closed_form_law(visibility, x, z)
            quantum_cells += len(law)
            for (a, c, b0, b1), probability in law.items():
                scores[0] += a * c * b0 * probability / 4
                scores[1] += (-1) ** (x + z) * a * c * b1 * probability / 4
        assert scores == [visibility / 2, visibility / 2]

    fixed_cells = 0
    for x, z in SETTINGS:
        spoof = classical_law(x, z, ((0, 0), (1, 1)), (Fraction(0), Fraction(1)), Fraction(1))
        target = bell_measurement_law(Fraction(1), Fraction(1), x, z)
        assert all(spoof[outcome] == probability for outcome, probability in target.items())
        assert all(spoof[a, c, 0, 0] == 0 for a, c in product(SIGNS, repeat=2))
        fixed_cells += len(target)

    erasure_grid = tuple(sorted({*link_grid, Fraction(1, 3), Fraction(2, 3), Fraction(5, 6)}))
    erasure_cases = 0
    threshold_cases = 0
    for p, visibility in product(erasure_grid, repeat=2):
        if p * visibility > Fraction(1, 2):
            continue
        acceptance = (max(Fraction(0), 2 * p - 1), min(Fraction(1), 2 * p))
        bias = p * visibility / (2 * min(Fraction(1, 4), p / 2)) if p else Fraction(0)
        assert 0 <= bias <= 1
        erasure_cases += 1
        threshold_cases += p * visibility == Fraction(1, 2)
        for x, z in SETTINGS:
            model = classical_law(x, z, SETTINGS, acceptance, bias)
            target = {
                outcome: p * probability
                for outcome, probability in bell_measurement_law(visibility, Fraction(1), x, z).items()
            }
            target.update({(a, c, 0, 0): (1 - p) / 4 for a, c in product(SIGNS, repeat=2)})
            assert model == target
            assert sum(a * c * b0 * probability for (a, c, b0, _), probability in model.items()) == (
                p * visibility / 2
            )
            assert sum((-1) ** (x + z) * a * c * b1 * probability for (a, c, _, b1), probability in model.items()) == (
                p * visibility / 2
            )

    return {
        "all_checks_passed": True,
        "quantum_probability_cells": quantum_cells,
        "fixed_pairing_probability_cells": fixed_cells,
        "erasure_parameter_cases": erasure_cases,
        "erasure_boundary_cases": threshold_cases,
        "erasure_probability_cells": erasure_cases * len(SETTINGS) * (len(RESULTS) + 4),
    }
