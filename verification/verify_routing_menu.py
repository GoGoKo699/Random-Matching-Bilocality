"""Exact cut, majority and observed-witness checks for private permutation menus."""

from fractions import Fraction
from itertools import product


def rejects(first, second, margin):
    """Compare sqrt(a)+sqrt(b)>1 using rational arithmetic."""
    a = max(abs(first) - margin, 0)
    b = max(abs(second) - margin, 0)
    return a + b > 1 or 4 * a * b > (1 - a - b) ** 2


def check_cuts(routes, n):
    """Check the deterministic good-route implication for every type cut."""
    margin = Fraction(1, 8)
    over_fraction = 0
    comparisons = 0
    for left in product((0, 1), repeat=n):
        for right in product((0, 1), repeat=n):
            baseline_zero = Fraction(sum(left) * sum(right), n**2)
            baseline_one = Fraction((n - sum(left)) * (n - sum(right)), n**2)
            over = 0
            for route in routes:
                zero = Fraction(sum(left[i] * right[j] for i, j in enumerate(route)), n)
                one = Fraction(sum((1-left[i]) * (1-right[j]) for i, j in enumerate(route)), n)
                assert zero - baseline_zero == one - baseline_one
                if zero - baseline_zero > margin / 2:
                    over += 1
                else:
                    # Worst possible magnitudes under the setting event.
                    assert not rejects(zero + margin / 2, one + margin / 2, margin)
                comparisons += 1
            over_fraction = max(over_fraction, Fraction(over, len(routes)))
    return comparisons, str(over_fraction)


def check_majority(routes, n):
    """Enumerate all signs and tied-majority coins, including repeated preimages."""
    preimages = [{route.index(j) for route in routes} for j in range(n)]
    edge_sums = [{i: 0 for i in indices} for indices in preimages]
    charlie_sums = [0] * n
    for alice in product((-1, 1), repeat=n):
        sums = [sum(alice[i] for i in indices) for indices in preimages]
        for ties in product((-1, 1), repeat=n):
            charlie = [1 if s > 0 else -1 if s < 0 else coin for s, coin in zip(sums, ties)]
            for j, indices in enumerate(preimages):
                charlie_sums[j] += charlie[j]
                for i in indices:
                    edge_sums[j][i] += alice[i] * charlie[j]
    assert charlie_sums == [0] * n
    profiles = []
    for indices, edges in zip(preimages, edge_sums):
        size = len(indices)
        total = sum(abs(sum(row)) for row in product((-1, 1), repeat=size))
        predicted = Fraction(total, size * 2**size)
        assert all(Fraction(value, 2 ** (2*n)) == predicted for value in edges.values())
        assert 3 * size * predicted**2 >= 1
        profiles.append([size, str(predicted)])
    return profiles


def check_weighted_spoof(routes):
    """Use actual setting records for two heavily weighted aligned routes."""
    n = 4
    types = (0, 0, 1, 1)
    probabilities = (Fraction(1, 2), Fraction(1, 3), Fraction(1, 6))
    margin = Fraction(1, 16)
    assert sum(probabilities) == 1
    setting_counts = []
    weighted = 0
    for route, probability in zip(routes, probabilities):
        rejected = 0
        totals = [0, 0]
        for settings in product((0, 1), repeat=2*n):
            x, z = settings[:n], settings[n:]
            moments = []
            for s in (0, 1):
                signed_sum = sum((-1) ** ((types[i] + s)*x[i] + (types[j] + s)*z[j])
                                 for i, j in enumerate(route))
                moments.append(Fraction(signed_sum, n))
                totals[s] += signed_sum
            rejected += rejects(*moments, margin)
        expected = [sum(types[i] == types[j] == s for i, j in enumerate(route))
                    for s in (0, 1)]
        assert totals == [2 ** (2*n) * count for count in expected]
        setting_counts.append(rejected)
        weighted += probability * Fraction(rejected, 2 ** (2*n))
    return setting_counts, str(weighted)


def check():
    routes = ((0, 1, 2, 3), (1, 0, 2, 3), (2, 3, 0, 1))
    checks, bad_fraction = check_cuts(routes, 4)
    profiles = check_majority(routes, 4)
    assert {entry[0] for entry in profiles} == {2, 3}
    counts, weighted = check_weighted_spoof(routes)
    return {
        "all_checks_passed": True,
        "cuts_times_routes": checks,
        "largest_bad_label_fraction_at_cut_tolerance_1_over_16": bad_fraction,
        "distinct_preimage_degree_and_edge_correlation": profiles,
        "rejecting_setting_tapes_out_of_256_per_route": counts,
        "actual_weighted_one_block_rejection_probability": weighted,
    }
