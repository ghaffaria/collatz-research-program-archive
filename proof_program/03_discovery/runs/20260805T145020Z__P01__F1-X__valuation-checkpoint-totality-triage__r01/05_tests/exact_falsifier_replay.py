#!/usr/bin/env python3
"""Replay the fixed exact witnesses for the valuation-checkpoint target.

The finite loops below are diagnostics for implementation mistakes. Universal
scope is asserted only where an accompanying algebraic identity is recorded;
the script never promotes bounded search to theorem evidence.
"""

from __future__ import annotations

import argparse
import json
import os
import stat
import tempfile
from pathlib import Path
from typing import Any


def raw_collatz(n: int) -> int:
    if n <= 0:
        raise ValueError("raw Collatz domain is the positive integers")
    return n // 2 if n % 2 == 0 else 3 * n + 1


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 expects a positive integer")
    valuation = 0
    while n % 2 == 0:
        valuation += 1
        n //= 2
    return valuation


def odd_successor(n: int) -> tuple[int, int]:
    if n <= 0 or n % 2 == 0:
        raise ValueError("odd_successor expects a positive odd integer")
    valuation = v2(3 * n + 1)
    return (3 * n + 1) // (1 << valuation), valuation


def raw_iterate(n: int, steps: int) -> int:
    current = n
    for _ in range(steps):
        current = raw_collatz(current)
    return current


def atomic_write_json(path: Path, value: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() or path.is_symlink():
        info = path.lstat()
        if not stat.S_ISREG(info.st_mode) or stat.S_ISLNK(info.st_mode) or info.st_nlink != 1:
            raise ValueError(f"refusing to overwrite unsafe output path: {path}")
    fd, temporary_name = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    temporary = Path(temporary_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            json.dump(value, handle, indent=2, sort_keys=True, ensure_ascii=False)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(temporary, 0o644)
        os.replace(temporary, path)
    finally:
        if temporary.exists():
            temporary.unlink()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        help="optional JSON output path; without it the report is printed to stdout",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    errors: list[str] = []

    # Exact symbolic all-odd prefix: m_i = 3^i 2^(N-i) - 1 for i<N.
    checked_exponents = list(range(4, 513))
    for exponent in checked_exponents:
        start = (1 << exponent) - 1
        if start % 16 != 15:
            errors.append(f"2^N-1 residue failure at N={exponent}")
            break
        current = start
        for index in range(exponent):
            expected = (3**index) * (1 << (exponent - index)) - 1
            if current != expected:
                errors.append(f"2^N-1 odd-prefix identity failure at N={exponent}, i={index}")
                break
            if index < exponent - 1:
                next_value, valuation = odd_successor(current)
                if valuation != 1:
                    errors.append(f"unexpected prefix valuation at N={exponent}, i={index}")
                    break
                current = next_value
        if errors:
            break

    # For odd N, the first post-all-odd renewal has A_N=N+1 and does not
    # activate 3^N 2^A_N > 10^N. N>=5 is the target residue-15 range.
    odd_renewal_checks: list[dict[str, int | bool]] = []
    for exponent in range(5, 512, 2):
        start = (1 << exponent) - 1
        current = start
        accumulated = 0
        valuations: list[int] = []
        for _ in range(exponent):
            current, valuation = odd_successor(current)
            valuations.append(valuation)
            accumulated += valuation
        expected_valuations = [1] * (exponent - 1) + [2]
        checkpoint_holds = (3**exponent) * (1 << accumulated) > 10**exponent
        if valuations != expected_valuations or accumulated != exponent + 1 or checkpoint_holds:
            errors.append(f"odd-N first-renewal falsifier failure at N={exponent}")
            break
        if current <= start:
            errors.append(f"odd-N first renewal unexpectedly descends at N={exponent}")
            break
        if exponent in {5, 7, 511}:
            odd_renewal_checks.append(
                {
                    "N": exponent,
                    "start": start,
                    "renewal_value": current,
                    "A_N": accumulated,
                    "checkpoint_holds": checkpoint_holds,
                }
            )

    # Recorded odd-only witness 7 -> 11 -> 17 -> 13; first renewal is not
    # below the start. The following step reaches 5 and activates the exact
    # checkpoint inequality with A_4=7.
    odd_trace = [7]
    odd_valuations: list[int] = []
    for _ in range(4):
        next_value, valuation = odd_successor(odd_trace[-1])
        odd_trace.append(next_value)
        odd_valuations.append(valuation)
    if odd_trace != [7, 11, 17, 13, 5] or odd_valuations != [1, 1, 2, 3]:
        errors.append("recorded odd-only witness mismatch")
    accumulated_four = sum(odd_valuations)
    if accumulated_four != 7 or not (3**4) * (1 << accumulated_four) > 10**4:
        errors.append("recorded n=7 checkpoint arithmetic mismatch")
    raw_steps_four = sum(1 + value for value in odd_valuations)
    if raw_steps_four != 11 or raw_iterate(7, raw_steps_four) != 5:
        errors.append("n=7 odd-only to raw-map expansion mismatch")

    # Recorded raw-map witness for the natural renewal obstruction.
    raw_trace = [27]
    for _ in range(5):
        raw_trace.append(raw_collatz(raw_trace[-1]))
    if raw_trace != [27, 82, 41, 124, 62, 31]:
        errors.append("recorded n=27 raw-map witness mismatch")
    if min(raw_trace[1:]) <= 27:
        errors.append("n=27 witness unexpectedly descends below its original start")

    # Different lifts of each residue class have different exact odd successors.
    lift_pairs = [(7, 23), (11, 27), (15, 31)]
    lift_results: list[dict[str, int]] = []
    for left, right in lift_pairs:
        left_successor, left_v = odd_successor(left)
        right_successor, right_v = odd_successor(right)
        if left % 16 != right % 16 or left_successor == right_successor:
            errors.append(f"distinct-lift successor check failed for {left}, {right}")
        lift_results.append(
            {
                "residue": left % 16,
                "left": left,
                "left_successor": left_successor,
                "left_v2": left_v,
                "right": right,
                "right_successor": right_successor,
                "right_v2": right_v,
            }
        )

    # Every sampled odd-only edge expands to one raw odd step and exactly a_i
    # raw halvings. These are witness replays, not universal coverage evidence.
    edge_expansions: list[dict[str, int]] = []
    for start in (7, 11, 15, 23, 27, 31, 47, 63, 79, 95):
        successor, valuation = odd_successor(start)
        expanded = raw_iterate(start, 1 + valuation)
        if expanded != successor:
            errors.append(f"raw expansion mismatch at start={start}")
        edge_expansions.append(
            {
                "start": start,
                "a": valuation,
                "raw_steps": 1 + valuation,
                "odd_successor": successor,
            }
        )

    # The m_j=1 terminal disjunct also has an exact raw expansion.
    terminal_successor, terminal_valuation = odd_successor(5)
    if terminal_successor != 1 or terminal_valuation != 4 or raw_iterate(5, 5) != 1:
        errors.append("terminal m_j=1 bridge mismatch")

    report: dict[str, Any] = {
        "schema_version": "collatz-p1-successor-exact-falsifier-replay/v1",
        "status": "PASS" if not errors else "FAIL",
        "errors": errors,
        "arithmetic": "unbounded Python integers; exact equality and inequality only",
        "mandatory_falsifiers": {
            "symbolic_2_power_family": {
                "identity": "m_i=3^i*2^(N-i)-1 for 0<=i<N",
                "universal_derivation": "substitution into S(m) with v2(3m+1)=1 for i<N-1",
                "diagnostic_exponents": [min(checked_exponents), max(checked_exponents)],
                "scope": "finite loop is diagnostic only; the recorded algebraic identity carries the arbitrary-N statement",
            },
            "odd_N_first_renewal_failure": {
                "valuation_identity": "for odd N, valuations are 1 repeated N-1 times followed by 2, hence A_N=N+1",
                "inequality_reduction": "3^N*2^(N+1)>10^N iff 2*(3/5)^N>1",
                "universal_failure_range": "false for every odd N>=3 because 2*(3/5)^N <= 54/125 < 1",
                "diagnostic_samples": odd_renewal_checks,
            },
            "odd_only_witness": {
                "trace": odd_trace,
                "valuations": odd_valuations,
                "first_renewal_value": odd_trace[3],
                "first_renewal_below_original_start": odd_trace[3] < odd_trace[0],
                "A_4": accumulated_four,
                "checkpoint_at_j4": (3**4) * (1 << accumulated_four) > 10**4,
            },
            "raw_map_witness": {
                "trace": raw_trace,
                "descent_below_original_start": min(raw_trace[1:]) < raw_trace[0],
            },
            "distinct_lifts": lift_results,
            "all_three_residue_classes": [7, 11, 15],
            "raw_map_expansions": edge_expansions,
            "original_start_bridge": {
                "start": 7,
                "K_4": raw_steps_four,
                "raw_endpoint": raw_iterate(7, raw_steps_four),
                "strict_descent": raw_iterate(7, raw_steps_four) < 7,
            },
            "terminal_bridge": {
                "start": 5,
                "a_0": terminal_valuation,
                "K_1": 1 + terminal_valuation,
                "raw_endpoint": terminal_successor,
            },
            "exceptional_set_boundary": "No density, probability, genericity, finite-search, or no-counterexample result is treated as universal coverage.",
        },
        "proof_claim": False,
        "target_totality_closed": False,
    }

    if args.output:
        atomic_write_json(args.output.resolve(), report)
    else:
        print(json.dumps(report, indent=2, sort_keys=True, ensure_ascii=False))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
