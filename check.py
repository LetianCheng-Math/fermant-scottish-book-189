"""Local checks for sections 3--5. Run with Python 3 and SymPy."""
from bisect import bisect_right
from fractions import Fraction as Q
from math import log, pi
import sympy as sp


def integrals():
    t, y, h, d, v, m, ell = sp.symbols('t y h D v m L', positive=True)
    c = 2 * sp.pi

    def region(expr, top, lo, hi):
        density = sp.diff(expr, t)**2 + sp.diff(expr, y)**2
        return sp.integrate(sp.integrate(density, (y, 0, top)), (t, lo, hi))

    # Nonzero parts in the three strips. The other triangles contribute zero.
    e1 = region((t-y/c)/h, c*t, 0, h)
    e2 = region(1-y/(c*t), c*t, h, 1)
    e3 = region(1-y/c, c, 1, d)
    assert sp.simplify(e1-sp.pi-1/(4*sp.pi)) == 0
    assert sp.simplify(e2+(c/3+1/c)*sp.log(h)) == 0
    assert sp.simplify(e3-(d-1)/c) == 0
    # Bounds on the two derivatives in the central strip.
    vertical = c * sp.integrate(4/(ell*(1+v))**2, (v, 0, sp.oo))
    horizontal = c * 8*m * (1/(c**2 * m * ell))**2
    assert sp.simplify(vertical-8*sp.pi/ell**2) == 0
    assert sp.simplify(horizontal-1/(sp.pi**3*m*ell**2)) == 0
    print("Symbolic integrals verified (three ramp strips, two central terms).")


def constants():
    # Upper bounds using 3 < pi < 4, L >= 4, n <= L, m >= 1.
    per_L = (4 + Q(1, 12))/4 + 2*(Q(8, 3)+Q(1, 6)) + Q(1, 6)
    assert per_L <= 12
    assert Q(9, 6) <= 2  # slope coefficient when 1+s <= 9j
    # For the polar integral, 1+8m <= 8(m+1) and log 8 < 4 <= L.
    per_pair = 8*4 + (8*4+Q(1, 27))/4
    assert per_pair <= 42
    assert 2*12*2 + 42 == 90
    print("Rational estimates verified (12, 42 and 90).")


def profile(m, side):
    # Small schematic chains. These are not the huge stages of section 2.
    ell = log(m+1)
    xs, ys = [0.0], [1.0]
    for j in range(1, m+1):
        width = (1 + ((11*j+side*7) % 19)) / (21*m*m)
        xs.append(xs[-1]+width)
        ys.append(ys[-1])
        xs.append(xs[-1]+2*pi)
        ys.append(1-log(j+1)/ell)
    assert xs[-1] < 8*m and ys[-1] == 0
    for a,b,p,q in zip(xs, xs[1:], ys, ys[1:]):
        assert abs(p-q)/(b-a) <= 2/(ell*(1+b)) + 1e-12

    def value(s):
        if s >= xs[-1]:
            return 0.0
        k = bisect_right(xs, s) - 1
        return ys[k]+(ys[k+1]-ys[k])*(s-xs[k])/(xs[k+1]-xs[k])

    return xs, value


def examples():
    for m in (4, 16, 64, 255, 1024):
        left, g = profile(m, 0)
        right, h = profile(m, 1)
        # Absolute difference attains its maximum at a knot of one profile.
        sup = max(abs(g(s)-h(s)) for s in left+right)
        assert 0 < sup <= 1/(2*pi*m*log(m+1)) + 1e-12
    print("Five pairs of unequal chains checked at every breakpoint.")


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    integrals()
    constants()
    examples()
