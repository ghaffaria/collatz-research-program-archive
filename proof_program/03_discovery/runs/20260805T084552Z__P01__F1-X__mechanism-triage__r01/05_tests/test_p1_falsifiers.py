#!/usr/bin/env python3
"""Exact-arithmetic replay tests; these tests are diagnostics, not a proof."""

import json


def raw_c(n: int) -> int:
    return n // 2 if n % 2 == 0 else 3 * n + 1


def shortcut_t(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def v2(n: int) -> int:
    assert n > 0
    result = 0
    while n % 2 == 0:
        result += 1
        n //= 2
    return result


def rank_b(n: int) -> int:
    return n * (1 << v2(n + 1))


def is_subsequence(left: str, right: str) -> bool:
    cursor = iter(right)
    return all(any(candidate == bit for candidate in cursor) for bit in left)


checked_n = []
for exponent in range(4, 513):
    start = (1 << exponent) - 1
    assert start % 16 == 15
    current = start
    for step in range(exponent + 1):
        assert current == (3**step) * (1 << (exponent - step)) - 1
        if step < exponent:
            assert current >= start
            current = shortcut_t(current)
    checked_n.append(exponent)

trace = [27]
for _ in range(3):
    trace.append(shortcut_t(trace[-1]))
assert trace == [27, 41, 62, 31]
rank_trace = [rank_b(value) for value in trace]
assert rank_trace == [108, 82, 62, 992]

word_7 = format(7, "b")
word_11 = format(11, "b")
next_7 = format(shortcut_t(7), "b")
next_11 = format(shortcut_t(11), "b")
assert is_subsequence(word_7, word_11)
assert not is_subsequence(next_7, next_11)

for value in (7, 11, 15, 23, 27, 31, 47, 63, 79, 95):
    if value % 2:
        assert raw_c(raw_c(value)) == shortcut_t(value)

print(
    json.dumps(
        {
            "schema_version": "collatz-p1-falsifier-replay/v1",
            "arithmetic": "unbounded Python integers; exact equality only",
            "two_power_family_exponents_checked": [min(checked_n), max(checked_n)],
            "two_power_family_scope": "finite replay of a separately stated symbolic identity; not universal evidence",
            "renewal_trace": trace,
            "renewal_rank_B": rank_trace,
            "binary_subsequence_witness": {
                "before": [word_7, word_11, True],
                "after": [next_7, next_11, False],
            },
            "shortcut_to_raw_examples": "PASS",
            "status": "PASS",
            "proof_claim": False,
        },
        indent=2,
        sort_keys=True,
    )
)
