"""Verify matching cuts, local switch influence, and the support obstruction."""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import comb, factorial
from random import Random


def route(n, switches, decisions):
    at_position = list(range(n))
    for (left, right), swap in zip(switches, decisions):
        if swap:
            at_position[left], at_position[right] = at_position[right], at_position[left]
    destination = [0] * n
    for position, slot in enumerate(at_position):
        destination[slot] = position
    return destination


def count_matching_cuts():
    n = 5
    counts = Counter()
    cut_pairs = tuple(product((set(), {1, 2}, {0, 2, 4}, set(range(n))), repeat=2))
    for matching in permutations(range(n)):
        for index, (left, right) in enumerate(cut_pairs):
            same_plus = sum(matching[i] in right for i in left)
            same_minus = sum(i not in left and matching[i] not in right for i in range(n))
            assert same_plus * n - len(left) * len(right) == (
                same_minus * n - (n - len(left)) * (n - len(right))
            )
            counts[index, same_plus] += 1

    for index, (left, right) in enumerate(cut_pairs):
        for count in range(n + 1):
            if count <= len(right) and 0 <= len(left) - count <= n - len(right):
                hypergeometric = Fraction(
                    comb(len(right), count) * comb(n - len(right), len(left) - count),
                    comb(n, len(left)),
                )
            else:
                hypergeometric = Fraction(0)
            assert Fraction(counts[index, count], factorial(n)) == hypergeometric
    return len(cut_pairs) * factorial(n)


def check_coordinate_switches():
    n = 8
    switches = tuple(
        (i, i ^ (1 << layer))
        for layer in range(3)
        for i in range(n)
        if not i & (1 << layer)
    )
    matchings = {}
    frequencies = Counter()
    for decisions in product((0, 1), repeat=len(switches)):
        matching = route(n, switches, decisions)
        matchings[decisions] = matching
        frequencies.update(enumerate(matching))
    assert all(frequencies[i, j] * n == len(matchings) for i, j in product(range(n), repeat=2))

    for decisions, matching in matchings.items():
        for index, decision in enumerate(decisions):
            toggled = decisions[:index] + (1 - decision,) + decisions[index + 1 :]
            new_matching = matchings[toggled]
            i, j = [i for i in range(n) if matching[i] != new_matching[i]]
            assert (matching[i], matching[j]) == (new_matching[j], new_matching[i])
    return len(matchings), len(matchings) * len(switches)


def reachable_from(start, layers):
    positions = {start}
    for layer in layers:
        old_positions = positions.copy()
        for left, right in layer:
            if left in old_positions:
                positions.add(right)
            if right in old_positions:
                positions.add(left)
    return positions


def check_support_obstruction():
    random = Random(17)
    checked_routes = 0
    for n, depth in ((8, 0), (8, 1), (32, 2), (128, 3)):
        limit = 2**depth
        layers = []
        for _ in range(depth):
            ordering = list(range(n))
            random.shuffle(ordering)
            layers.append(tuple(zip(ordering[::2], ordering[1::2])))
        reachability = [reachable_from(i, layers) for i in range(n)]
        assert max(map(len, reachability)) <= limit

        left = set(range(n // (limit * (limit + 1))))
        right = set.union(*(reachability[i] for i in left))
        assert len(left) > 0
        assert len(right) <= limit * len(left)
        switches = tuple(switch for layer in layers for switch in layer)
        if len(switches) <= 4:
            patterns = product((0, 1), repeat=len(switches))
        else:
            patterns = (tuple(random.randrange(2) for _ in switches) for _ in range(40))
        for decisions in patterns:
            matching = route(n, switches, decisions)
            assert all(j in reachability[i] for i, j in enumerate(matching))
            same_plus = sum(i in left and j in right for i, j in enumerate(matching))
            same_minus = sum(i not in left and j not in right for i, j in enumerate(matching))
            assert same_plus == len(left)
            assert same_minus == n - len(right)
            checked_routes += 1
    return checked_routes


def check():
    matching_cut_checks = count_matching_cuts()
    switch_patterns, single_switch_checks = check_coordinate_switches()
    support_routes = check_support_obstruction()
    return {
        "all_checks_passed": True,
        "matching_cut_checks": matching_cut_checks,
        "coordinate_switch_patterns": switch_patterns,
        "single_switch_transposition_checks": single_switch_checks,
        "support_obstruction_routes": support_routes,
        "support_obstruction_depths": [0, 1, 2, 3],
    }
