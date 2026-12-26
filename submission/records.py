"""Exact likelihood check for the revised two-path optimum. Python 3.10+."""
from fractions import Fraction as F
from itertools import product
from math import comb


def circle(t):
    return (1 - t*t) / (1 + t*t), 2*t / (1 + t*t)


def twice_error(P, Q, n):
    """Enumerate records compressed by counts; ties count once."""
    ans = F(0)
    for i in range(n + 1):
        for j in range(n - i + 1):
            k = n - i - j
            coeff = comb(n, i) * comb(n - i, j)
            ans += coeff * min(r[0]**i * r[1]**j * r[2]**k for r in (P, Q))
    return ans


def check():
    total = tight = dark = 0
    grid = (F(0), F(1, 4), F(1, 2), F(3, 5), F(1))
    for z, v, phase, s in product(grid, grid, (F(-1), F(0), F(1, 3)), (*grid[:-1], F(99, 100))):
        a, b = circle(z)
        u, w = circle(v)
        h, k = circle(phase)
        t = s*s

        def clicks(x, y):
            return ((u*x + w*h*y)**2 + (w*k*y)**2,
                    (w*x - u*h*y)**2 + (u*k*y)**2)

        # First column (u,w), second (w,-u) times the phase h+ik.
        P = ((1-t)*a*a, *clicks(s*a, b))
        Q = ((1-t)*b*b, *clicks(a, s*b))
        assert sum(P) == sum(Q) == 1 and P[0] + Q[0] == 1-t
        p = max(a*a, b*b)
        one_dark = 0 in clicks(a, b)
        if one_dark:
            assert P[1:] == tuple((1-(1-s)*a*a)**2 if x else
                                  (1-s)**2*a*a*b*b for x in clicks(a,b))
        for n in (1, 2, 3, 6):
            e = twice_error(P, Q, n)
            assert e >= (t + (1-t)*(1-p))**n
            assert (e == t**n) == (p == 1)
            total += 1
            tight += int(p == 1 and not one_dark)
            dark += int(one_dark)
    assert 0 < tight < total and 0 < dark < total
    print("exact two-path record laws, N=1,2,3,6", total)
    print("single-path, both outputs lit", tight)
    print("one dark output", dark)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    check()
