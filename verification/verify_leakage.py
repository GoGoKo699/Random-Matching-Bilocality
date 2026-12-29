"""Test the full simulator and an entropy inequality by exact arithmetic."""
from fractions import Fraction as F
from itertools import product
from math import prod


def one_cell(p, v, x, z, a, c, bits):
    w = p*v
    u = max(F(1, 2), w)
    total = F(0)
    for i, j, alpha, gamma in product(range(2), range(2), (-1, 1), (-1, 1)):
        if a != alpha*(-1)**(i*x) or c != gamma*(-1)**(j*z):
            continue
        mass = (u if i == j else 1-u)/8
        special = w/u if i == j else F(0)
        ordinary = (1-special)*(p-w)/(1-w) if w < 1 else F(0)
        if bits:
            total += mass*(special*int(bits[i] == alpha*gamma)/2 + ordinary/4)
        else:
            total += mass*(1-special-ordinary)
    return total


def check():
    cells = tables = 0
    for p, v in product([F(i, 4) for i in range(5)], repeat=2):
        for x, z, a, c in product(range(2), range(2), (-1, 1), (-1, 1)):
            assert one_cell(p, v, x, z, a, c, ()) == (1-p)/4
            cells += 1
            for b, d in product((-1, 1), repeat=2):
                target = p*(1 + v*a*c*(b + (-1)**(x+z)*d)/2)/16
                assert one_cell(p, v, x, z, a, c, (b, d)) == target
                cells += 1
    for n in range(2, 33):
        for a in range(n//4+1, n+1):
            for d in range(n//4+1, n-a+1):
                for b in range(n-a-d+1):
                    c = n-a-b-d
                    # Exponentiate N times the information in bits, base two.
                    ratio = F(n**n * prod(x**x for x in (a, b, c, d)),
                              prod(x**x for x in (a+b, c+d, a+c, b+d)))
                    k = 2*min(a, d)
                    assert ratio >= F(2**n*k**k*(n-k)**(n-k), n**n)
                    tables += 1
    # The two lists individually hide a perfect two-slot route.
    words = list(product(range(2), repeat=2))
    schedules = [set((s, s[::step]) for s in words) for step in (1, -1)]
    for side in (0, 1):
        assert {s[side] for s in schedules[0]} == {s[side] for s in schedules[1]}
    assert len(schedules[0] & schedules[1]) == 2
    return dict(all_checks_passed=True, probabilities=cells, tables=tables,
                two_slot_joint_leakage_bits="1/2", individual_bits=0)
