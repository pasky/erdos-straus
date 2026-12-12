"""Eliminate rational lines for a fixed greedy H=-1 frame at small p."""
from itertools import permutations
import sympy as sp

U, V = sp.symbols('U V')


def triples(p):
    for r in range(p//4+1, 3*p//4+1):
        k = 4*r-p
        for s in range(max(r, p*r//k+1), 2*p*r//k+1):
            t, rem = divmod(p*r*s, k*s-p*r)
            if not rem:
                assert t >= s and 4*r*s*t == p*(r*s+s*t+t*r)
                yield from set(permutations((r,s,t)))


def check(p):
    x = (p+3)//4
    y = (p*x+2)//3
    z = (p*x*y-1)//2
    b = 3*(V+p*x)
    a = 2*U+p*(b+6)
    h = [a,b,6]
    u = [4*v*w-p*sum(h) for v,w in zip(h,(x,y,z))]
    D = -sum(v*w for v,w in zip(h,u))
    F = [sp.expand(p*D-u[i-2]*u[i-1]) for i in range(3)]
    count = good = 0
    for X,Y,Z in triples(p):
        count += 1
        g = sp.expand(X*a*F[2]-Z*6*F[0])
        j = sp.expand(Y*b*F[2]-Z*6*F[1])
        R = sp.resultant(g,j,V)
        assert R != 0
        for w in sp.ground_roots(R,U):
            g0, j0 = g.subs(U,w), j.subs(U,w)
            assert g0 != 0 or j0 != 0
            for v in sp.ground_roots(g0 if g0 != 0 else j0,V):
                point = {U:w,V:v}
                if (g.subs(point) == j.subs(point) == 0 and
                        min(expr.subs(point) for expr in [*F,D,a,b]) > 0):
                    good += 1
                    print('lift',p,X,Y,Z,w,v)
    print('ordered, lifts',p,count,good,flush=True)


for prime in (73,97,409,2521):
    check(prime)
