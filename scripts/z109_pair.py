"""Polynomial checks for notes/z109/PAIR.md §5. No large powers of p needed."""

from sympy import Poly, cyclotomic_poly, symbols

x = symbols('x')


def check(p, a, b, omitted, total, leading, degree, resultant):
    a, b, omitted, total = [Poly(f, x) for f in (a, b, omitted, total)]
    assert (total % (a * b * omitted)).is_zero
    assert a.degree() == b.degree() and a.LC() == b.LC()
    assert a.eval(0) == b.eval(0) == 1
    assert (a - b).LC() == leading and (a - b).degree() == degree
    assert abs(a.resultant(b)) == resultant
    print(f'p={p}: degree {a.degree()}, gap {a.degree() - degree}, |Res|={resultant}')
    return a, b


f = 343*x**6 + 343*x**5 + 147*x**4 + 49*x**3 + 21*x**2 + 7*x + 1
a, b = check(7, f, f.subs(x, -x), 1 + 7*x*x, 1 + 7**7*x**14, 686, 5, 2**6 * 7**21)
assert a.eval(1) % 2 == b.eval(1) % 2 == 1


def phi(n):
    return cyclotomic_poly(n, x)


a, b = check(23, phi(30)*phi(14), phi(42)*phi(6), 1 + x, 1 + x**105, -1, 11, 3**6 * 5**2)
assert b == Poly(x**14 - x**7 + 1, x)
assert all(b.eval(i) % 5 for i in range(5))
assert [i for i in range(3) if not b.eval(i) % 3] == [2] and a.eval(2) % 3
