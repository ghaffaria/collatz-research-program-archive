#!/usr/bin/env python3
"""Exact regression checks for LEM-C-ADAPTIVE-SHALLOW-SURVIVAL-NOGO-v1.

Falsification/regression only; the symbolic inequalities carry the universal claim.
"""

from fractions import Fraction


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def S(n: int) -> int:
    t = 3 * n + 1
    return t >> v2(t)


def main() -> None:
    checks = 0
    for L in range(1, 13):
        H = 2 ** (L + 1)
        for r in range(64):
            z = H * (r + 1) - 1
            y = z
            for i in range(L + 1):
                expected = 3**i * 2 ** (L + 1 - i) * (r + 1) - 1
                assert y == expected and y >= z
                checks += 1
                if i < L:
                    assert v2(3 * y + 1) == 1
                    y = S(y)

    # Exact microcases for the elementary logarithm-free factor inequality:
    # (1+x)^4 >= 1+3x for x in [0,1/3], used only as a sanity check.
    for denominator in range(3, 1000):
        x = Fraction(1, denominator)
        assert (1 + x) ** 4 >= 1 + 3 * x
        checks += 1

    print({"status": "PASS", "exact_checks": checks, "role": "regression-only"})


if __name__ == "__main__":
    main()

