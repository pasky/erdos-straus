"""Exact replay of CROSSING examples; no tables or external dependencies."""
from itertools import groupby
from math import isqrt

I = 1, 0, 0, 1
A = 1, 0, 2, 1
B = 1, -2, 0, 1


def mul(M, N):
    a, b, c, d = M
    e, f, g, h = N
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def inv(M):  # determinant 1
    a, b, c, d = M
    return d, -b, -c, a


def word(*runs):
    return ''.join('AB'[i % 2] * n for i, n in enumerate(runs))


def prefixes(s):
    M = I
    yield M
    for ch in s:
        M = mul(M, A if ch == 'A' else B)
        yield M


def mat(s):
    return list(prefixes(s))[-1]


def check(R, S, T, W, v, h, Z, w, J, L, cost):
    d, e, c = R+T, R+S, (R+1)//4
    p = R*W+4*d*e
    H = 0, 1, p, 0
    assert p % 840 in (1, 121, 169, 289, 361, 529)
    assert all(p % n for n in range(2, isqrt(p)+1))
    assert 4*c == R+1 and c % S == c % T == 0
    assert v*W == e+Z and h*W == d+w and h*Z == c+v*d
    N = 2*d, -R, -W, -2*e
    V = word(0,v,w), word(0,h,Z)
    ug, uf = (c//S)*(W+4*d)+d, (c//T)*(W+4*e)+e
    Ug = word(ug), word(S,c//S)
    Uf = word(T,c//T), word(uf)
    print('p', p, 'u_g,u_f', ug, uf, 'N', N)

    def join(*paths):
        return tuple(''.join(tape) for tape in zip(*paths))

    def state(pair, start=H):
        x,y = map(mat, pair)
        return mul(mul(inv(y), start), x)

    assert state(J) == N and state(V,N) == H
    assert state(Ug) == mul(inv(A),N) and state(Uf) == mul(N,A)
    assert state(L,mul(mul(inv(A),N),A)) == H
    P = join(J, ('A','A'), L)
    C = join(J,V)
    Dg = join(Ug, ('A',''), L)
    Df = join(Uf, ('','A'), L)
    for tag, path in zip(('P','C','Dg','Df'), (P,C,Dg,Df)):
        assert state(path) == H
        runs = [sum(1 for _ in groupby(tape)) for tape in path]
        assert all(tape[0]+tape[-1]=='AA' for tape in path)
        assert sum(runs) % 4 == 2
        r = (sum(runs)-2)//4
        assert r == (cost if tag == 'P' else (cost+1)//2)
        print(' ', tag, 'cost', r)

    # For each target orient the tape of the inverse A second. Enumerate *all*
    # prefix pairs on P, using letter equality and the exact matrix as necessary
    # conditions only. No array of pairs, no sign or projected label filters.
    for tag, (F,G), (X,Y), (U,_) in (
        ('g',P,Ug,V), ('f',P[::-1],Uf[::-1],V[::-1])):
        D = mul(A,mul(inv(mat(Y)),H))
        possible = {mul(D,x):i for i,x in enumerate(prefixes(X+U))}
        fs = list(prefixes(F))
        hits = []
        for j,(ch,y) in enumerate(zip(G,prefixes(G))):
            if ch != 'A':
                continue
            M = mul(inv(y),H)
            for i,x in enumerate(fs):
                pos = possible.get(mul(M,x))
                if pos is not None:
                    hits.append((i,j,pos))
        a,b = map(len, J if tag == 'g' else J[::-1])
        assert (a,b,len(X)) in hits
        assert all(i<=a and j==b for i,j,_ in hits)
        print(' ', tag, '(other prefix, own prefix, other target prefix)', hits)


if __name__ == '__main__':
    check(15,1,4,39,1,1,23,20,
          (word(1,42,1,1,1), word(453,8)),
          (word(1,5,26,5,1), word(3,56,474)), 3)
    check(23,3,6,15,2,16,4,211,
          (word(1,422,20,1,1), word(841,1,33,5,1,1)),
          (word(3,68,1146), word(1,1,2,2,1,9,4,1,1)), 5)
