"""Independent rational-interval check of the decisive log2(3) CF prefix.

This scratch-only verifier does not import the audited repository.  For x>1,

    ln(x) = 2 * sum_{k>=0} z^(2k+1)/(2k+1), z=(x-1)/(x+1).

The omitted positive tail is bounded by

    2*z^(2N+1) / ((2N+1)*(1-z^2)).

Interval division then encloses ln(3)/ln(2) using exact Fractions.  A CF
coefficient is emitted only when both interval endpoints have the same floor.
"""

from fractions import Fraction


def ln_interval(x: int, terms: int) -> tuple[Fraction, Fraction]:
    z = Fraction(x - 1, x + 1)
    z2 = z * z
    power = z
    partial = Fraction(0)
    for k in range(terms):
        partial += power / (2 * k + 1)
        power *= z2
    lower = 2 * partial
    tail = 2 * power / ((2 * terms + 1) * (1 - z2))
    return lower, lower + tail


def div_positive(
    numerator: tuple[Fraction, Fraction],
    denominator: tuple[Fraction, Fraction],
) -> tuple[Fraction, Fraction]:
    nlo, nhi = numerator
    dlo, dhi = denominator
    assert 0 < dlo <= dhi
    return nlo / dhi, nhi / dlo


def certified_cf(interval: tuple[Fraction, Fraction], count: int) -> list[int]:
    lo, hi = interval
    terms = []
    for _ in range(count):
        alo, ahi = lo.numerator // lo.denominator, hi.numerator // hi.denominator
        if alo != ahi:
            raise RuntimeError("interval does not certify next CF coefficient")
        terms.append(alo)
        lo, hi = 1 / (hi - alo), 1 / (lo - alo)
    return terms


def convergents(coefficients: list[int]):
    p0, q0, p1, q1 = 0, 1, 1, 0
    for a in coefficients:
        p0, p1 = p1, a * p1 + p0
        q0, q1 = q1, a * q1 + q0
        yield p1, q1


def main() -> None:
    interval = div_positive(ln_interval(3, 160), ln_interval(2, 160))
    coefficients = certified_cf(interval, 30)
    convs = list(convergents(coefficients))
    expected = [
        (9809721694, 6189245291),
        (10439860591, 6586818670),
        (103768467013, 65470613321),
        (217976794617, 137528045312),
    ]
    assert convs[20:24] == expected
    print("METHOD=exact-rational-atanh-series-interval")
    print("TERMS_PER_LOG=160")
    print("CERTIFIED_CF_TERMS=30")
    print("DECISIVE_CONVERGENTS=" + repr(convs[20:24]))
    print("STATUS=PASS")


if __name__ == "__main__":
    main()
