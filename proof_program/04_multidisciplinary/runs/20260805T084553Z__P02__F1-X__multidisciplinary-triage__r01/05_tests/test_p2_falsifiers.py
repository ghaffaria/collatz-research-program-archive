#!/usr/bin/env python3
"""Exact finite replay of memo falsifiers; diagnostic only, never universal evidence."""

import json
from fractions import Fraction


def c(n): return n // 2 if n % 2 == 0 else 3 * n + 1
def t(n): return n // 2 if n % 2 == 0 else (3 * n + 1) // 2
def v2(n):
    value = 0
    while n % 2 == 0: value += 1; n //= 2
    return value
def odd_return(n):
    a = v2(3*n+1)
    return (3*n+1)//(1<<a), a


for exponent in range(4, 257):
    start = (1 << exponent) - 1
    assert start % 16 == 15
    current = start
    for step in range(2 * exponent + 1):
        if step % 2 == 0:
            j = step // 2
            assert current == (3**j) * (1 << (exponent-j)) - 1
        else:
            j = (step-1)//2
            assert current == (3**(j+1)) * (1 << (exponent-j)) - 2
        if step >= 1: assert current > start
        if step < 2*exponent: current = c(current)

for exponent in range(5, 258, 2):
    start = (1 << exponent) - 1
    current = start
    for _ in range(2*exponent+1): current = c(current)
    assert current == (3**exponent - 1)//2
    assert current > start

m = 7; values=[m]; valuations=[]; cumulative=0; triggers=[]
for j in range(1,5):
    m,a = odd_return(m); values.append(m); valuations.append(a); cumulative += a
    triggers.append((3**j)*(1<<cumulative) > 10**j)
assert values == [7,11,17,13,5]
assert valuations == [1,1,2,3]
assert triggers == [False,False,False,True]
assert values[-1] < values[0]

measures = {str(n): str(Fraction(1, 1 << (n-4))) for n in range(4, 17)}
print(json.dumps({
    "schema_version":"collatz-p2-falsifier-replay/v1",
    "status":"PASS",
    "arithmetic":"unbounded Python integers, exact equality and Fraction only",
    "two_power_family_exponents_checked":[4,256],
    "two_power_scope":"finite replay of separately stated symbolic identities; not universal evidence",
    "odd_first_return_exponents_checked":[5,257],
    "s02_trace":{"odd_values":values,"valuations":valuations,"checkpoint_triggers":triggers},
    "s05_model_cylinder_measures_N_4_to_16":measures,
    "s06_endpoint_note":"the 2N+1 endpoint also remains above start on checked odd/even N; this mutation is not a semantic falsifier",
    "proof_claim":False
}, indent=2, sort_keys=True))
