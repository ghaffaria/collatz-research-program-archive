#!/usr/bin/env python3
"""Exact author-side hostile regressions for the PIIS r02 terminal-scope revision.

This script supplies falsification/regression evidence only. It does not certify
any universal mathematical claim.
"""

from __future__ import annotations

import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path


def v2(n: int) -> int:
    assert n > 0
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def cylinder(word: tuple[int, ...]) -> dict[str, int]:
    A = 0
    B = 0
    for a in word:
        assert a >= 1
        B = 3 * B + (1 << A)
        A += a
    M = 1 << (A + 1)
    inv = pow(3 ** len(word), -1, M)
    r = (((1 << A) - B) * inv) % M
    return {"A": A, "B": B, "M": M, "r": r}


def totalized_trace(n: int, length: int) -> tuple[list[int], list[int]]:
    assert n > 0 and n % 2 == 1
    states = [n]
    valuations: list[int] = []
    for _ in range(length):
        a = v2(3 * n + 1)
        n = (3 * n + 1) // (1 << a)
        valuations.append(a)
        states.append(n)
    return states, valuations


def realizes_totalized(n: int, word: tuple[int, ...]) -> bool:
    _, vals = totalized_trace(n, len(word))
    return vals == list(word)


def realizes_terminalized_prefix(n: int, word: tuple[int, ...]) -> bool:
    assert n > 0 and n % 2 == 1
    for a in word:
        if n == 1:
            return False
        actual = v2(3 * n + 1)
        if actual != a:
            return False
        n = (3 * n + 1) // (1 << actual)
    return True


def terminal_filter(n: int, word: tuple[int, ...]) -> bool:
    states, _ = totalized_trace(n, len(word))
    return all(m != 1 for m in states[:-1])


def main(output_path: Path) -> None:
    tested_words = 0
    tested_lifts = 0
    terminal_equivalence_checks = 0
    compatibility_checks = 0

    for length in range(1, 5):
        for word in itertools.product(range(1, 5), repeat=length):
            c = cylinder(word)
            assert c["r"] % 2 == 1
            for t in range(21):
                n = c["r"] + t * c["M"]
                assert n > 0 and n % 2 == 1
                assert realizes_totalized(n, word)
                assert realizes_terminalized_prefix(n, word) == terminal_filter(n, word)
                tested_lifts += 1
                terminal_equivalence_checks += 1
            if length > 1:
                prev = cylinder(word[:-1])
                assert c["M"] % prev["M"] == 0
                assert c["r"] % prev["M"] == prev["r"]
                compatibility_checks += 1
            tested_words += 1

    word_42 = (4, 2)
    c42 = cylinder(word_42)
    states_5, vals_5 = totalized_trace(5, 2)
    states_133, vals_133 = totalized_trace(133, 2)
    assert c42 == {"A": 6, "B": 19, "M": 128, "r": 5}
    assert vals_5 == [4, 2] and states_5 == [5, 1, 1]
    assert vals_133 == [4, 2] and states_133 == [133, 25, 19]
    assert 5 % 128 == 133 % 128 == 5
    assert not realizes_terminalized_prefix(5, word_42)
    assert realizes_terminalized_prefix(133, word_42)

    chain_422_residues = []
    for j in range(1, 13):
        word = (4,) + (2,) * (j - 1)
        c = cylinder(word)
        chain_422_residues.append(c["r"])
        assert c["r"] == 5
    assert totalized_trace(5, 12)[0] == [5] + [1] * 12

    all_ones = []
    for j in range(1, 17):
        c = cylinder((1,) * j)
        assert c["A"] == j
        assert c["B"] == 3**j - 2**j
        assert c["M"] == 2 ** (j + 1)
        assert c["r"] == 2 ** (j + 1) - 1
        all_ones.append({"j": j, "M": c["M"], "r": c["r"]})
    assert len({row["r"] for row in all_ones}) == len(all_ones)

    two_power_family = []
    for N in range(2, 18):
        n = 2**N - 1
        word = (1,) * (N - 1)
        states, vals = totalized_trace(n, N - 1)
        assert vals == list(word)
        expected = [3**i * 2 ** (N - i) - 1 for i in range(N)]
        assert states == expected
        two_power_family.append({"N": N, "n": n, "all_one_prefix_length": N - 1})

    periodic = (1, 1, 3)
    A = 0
    periodic_prefix_subcritical = []
    for j in range(1, 31):
        A += periodic[(j - 1) % 3]
        lhs = 3**j * 2**A
        rhs = 10**j
        assert lhs <= rhs
        periodic_prefix_subcritical.append({"j": j, "A_j": A, "E_j": A - j, "lhs_le_rhs": True})
    assert periodic_prefix_subcritical[-1]["E_j"] == 20
    block_ratio = Fraction(3**3 * 2**5, 10**3)
    base = Fraction(1, 3) + Fraction(2, 9) + Fraction(4, 27)
    two_adic_rational = -(base / (1 - Fraction(32, 27)))
    assert block_ratio == Fraction(108, 125)
    assert two_adic_rational == Fraction(19, 5)
    assert two_adic_rational.denominator != 1

    scoped_lifts = []
    for residue in (7, 11, 15):
        for q in range(32):
            n = 16 * q + residue
            assert n > 1 and n % 2 == 1 and n % 16 == residue
            scoped_lifts.append(n)
    states_7, vals_7 = totalized_trace(7, 4)
    states_23, vals_23 = totalized_trace(23, 4)
    assert vals_7[:4] == [1, 1, 2, 3]
    assert vals_23[:3] == [1, 1, 5]
    assert vals_7 != vals_23

    result = {
        "schema_version": "collatz-p1-piis-r02-exact-regression-output/v1",
        "role": "author-side falsification and regression only; not universal proof evidence",
        "engine": {
            "python": sys.version.split()[0],
            "integer_arithmetic": "exact Python integers",
            "rational_arithmetic": "fractions.Fraction",
        },
        "generic_roundtrip": {
            "words": tested_words,
            "lifts_per_word": 21,
            "total_lifts": tested_lifts,
            "terminal_filter_equivalence_checks": terminal_equivalence_checks,
            "nesting_compatibility_checks": compatibility_checks,
            "result": "PASS",
        },
        "mandatory_hostile_regressions": {
            "word_4_2": {
                **c42,
                "n_5_totalized_states": states_5,
                "n_5_totalized_valuations": vals_5,
                "n_5_terminalized_length_2_prefix": False,
                "n_133_states": states_133,
                "n_133_valuations": vals_133,
                "n_133_terminalized_length_2_prefix": True,
                "result": "PASS",
            },
            "chain_4_2_2_infinity": {
                "r_j_for_j_1_through_12": chain_422_residues,
                "fixed_start": 5,
                "terminal_event": "m_1=1",
                "result": "PASS",
            },
            "all_ones": {
                "samples": all_ones,
                "formula": "M_j=2^(j+1), r_j=2^(j+1)-1",
                "stabilizes": False,
                "two_adic_limit": "-1",
                "result": "PASS",
            },
            "two_power_N_minus_one": {
                "samples": two_power_family,
                "quantifier_warning": "arbitrarily long prefixes use varying starts; no fixed infinite positive start is inferred",
                "result": "PASS",
            },
            "periodic_1_1_3": {
                "three_step_checkpoint_ratio": f"{block_ratio.numerator}/{block_ratio.denominator}",
                "two_adic_rational": f"{two_adic_rational.numerator}/{two_adic_rational.denominator}",
                "positive_integer_realizability_assumed": False,
                "prefixes_checked": periodic_prefix_subcritical,
                "result": "PASS",
            },
            "all_scoped_lifts": {
                "domain": "n=16q+r, q>=0, r in {7,11,15}",
                "sample_count": len(scoped_lifts),
                "sample_q_range": [0, 31],
                "minimum_representative_reduction_used": False,
                "finite_horizon_promotion_used": False,
                "lift_diversity_example": {
                    "n_7_states": states_7,
                    "n_7_valuations": vals_7,
                    "n_23_states": states_23,
                    "n_23_valuations": vals_23,
                },
                "result": "PASS",
            },
        },
        "overall_result": "PASS",
        "nonclaim": "These finite exact checks can falsify displayed formulas but cannot establish the universal candidate lemmas.",
    }
    output_path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "overall_result": result["overall_result"],
        "words": tested_words,
        "total_lifts": tested_lifts,
        "terminal_checks": terminal_equivalence_checks,
        "compatibility_checks": compatibility_checks,
        "output": str(output_path),
    }, sort_keys=True))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: regression.py OUTPUT_JSON")
    main(Path(sys.argv[1]))
