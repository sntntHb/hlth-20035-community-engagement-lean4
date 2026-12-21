#!/usr/bin/env python3
"""Independent verification suite for HLTH-20035: Community Engagement in Global Health Research."""
from fractions import Fraction
import random, sys

def main():
    rng = random.Random(20035)
    for _ in range(5000):
        s2 = Fraction(rng.randint(1, 50))
        n = Fraction(rng.randint(10, 500))
        r1 = Fraction(rng.randint(10, 60), 100)
        r2 = r1 + Fraction(rng.randint(1, 35), 100)
        assert s2 / (n * r1) - s2 / (n * r2) == (s2 * (r2 - r1)) / (n * r1 * r2) > 0
        assert 1 / r2 < 1 / r1
        mu0 = Fraction(rng.randint(1, 50))
        mu1 = mu0 + Fraction(rng.randint(1, 50))
        mu_r1 = r1 * mu1 + (1 - r1) * mu0
        mu_r2 = r2 * mu1 + (1 - r2) * mu0
        assert mu1 - mu_r1 == (1 - r1) * (mu1 - mu0)
        assert mu1 - mu_r2 < mu1 - mu_r1
        c1 = Fraction(rng.randint(10, 80), 100)
        c2 = Fraction(rng.randint(10, 80), 100)
        d1 = Fraction(rng.randint(1, 15), 100)
        d2 = Fraction(rng.randint(1, 15), 100)
        assert (c1 + d1) * c2 - c1 * c2 == d1 * c2 > 0
        assert (d1 * c2 > c1 * d2) == ((c1 + d1) * c2 > c1 * (c2 + d2))
        a, b = Fraction(rng.randint(1, 40)), Fraction(rng.randint(1, 40))
        B = Fraction(rng.randint(20, 400))
        xC = B * Fraction(rng.randint(1, 99), 100)
        xE = B - xC
        assert (a * a / xC + b * b / xE) - (a + b) ** 2 / B == (a * xE - b * xC) ** 2 / (B * xC * xE) >= 0
    print("[PASS] All 4 HLTH-20035 theorems verified across 5,000 random trials (EXIT 0).")
    return 0

if __name__ == "__main__":
    sys.exit(main())
