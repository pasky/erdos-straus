"""WINDSEMI: unbounded-product projective obstruction, base 3361.

Every ordered cross ratio of every target is compared with all unordered
quartets in products of three input letters. Integer comparisons only.
"""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd

from z114_eisen_theta import winding, inv
from z116_windsemi_null import brute, mul, I


P = 3361
SEEDS = ((893225,528,1774608,1049), (896027,514,1727554,991))


def normalize(x, y):
    g = gcd(x, y) * (-1 if x < 0 or x == 0 and y < 0 else 1)
    return x//g, y//g


def act(M, v):
    a,b,c,d = M
    x,y = v
    return normalize(a*x+b*y, c*x+d*y)


def det(a,b):
    return a[0]*b[1] - a[1]*b[0]


def ratio(a,b,c,d):
    # The ratio [ac][bd]/[ab][cd] in lowest terms, signed.
    x = det(a,c)*det(b,d)
    y = det(a,b)*det(c,d)
    g = gcd(x,y) * (1 if y>0 else -1)
    return x//g, y//g


def polygon(coeffs):
    # coefficients = twice the shear exponents
    raw = [(Fraction(-1),Fraction(0)),(Fraction(0),Fraction(1))]
    for t in coeffs:
        raw.append(tuple(t*a-b for a,b in zip(raw[-1],raw[-2])))
    assert raw[-2:] == [(1,0),(0,-1)]
    V = tuple(normalize(a.numerator*b.denominator,a.denominator*b.numerator)
              for a,b in raw[1:-1])
    assert len(set(V)) == len(V)
    return V


def generators():
    out = []
    for t,M in enumerate(SEEDS,2):
        a,b,c,d = M
        assert c == P*b
        for N in ((a,b,c,d),(d,b,c,a)):
            sign = 1 if N[0]%4 == 1 else -1
            w,F,G = winding(tuple(sign*x for x in N),P)
            assert w==t and all(y>0 for _,y in F) and all(y<0 for _,y in G)
            assert F[0][0]==F[-1][0]=='a' and G[0][0]==G[-1][0]=='b'
            V = polygon([Fraction(2*y) for _,y in F] +
                        [Fraction(-2*y,P) if k=='b' else Fraction(-2*y*P)
                         for k,y in reversed(G)])
            assert all(x>=0 and y>=0 for x,y in V)
            assert all(x*y<=0 for x,y in (act(inv(N),v) for v in V))
            assert all(act(N,v) in V and v in V for v in ((0,1),(1,0)))
            print('input',N,'w',w,'f',F,'rays',len(V))
            out.append((N,V))
    return out


def targets():
    T = set()
    sols = brute(P,4)
    print('solutions x<=y<=z',len(sols),sols)
    for x,y,z in sols:
        # Consecutive products of these coefficients are 4x/p,4y/p,4z/p twice.
        V = polygon([Fraction(1),Fraction(4*x,P),Fraction(y,x),Fraction(4*z*x,P*y),
                     Fraction(y,z),Fraction(4*z,P)])
        T.update(ratio(*U) for U in permutations(V,4))
    bound = max(abs(Fraction(x,y)) for x,y in T)
    print('distinct ordered target ratios',len(T),'max absolute',bound)
    return T,bound


def mod_model(t):
    """The four matrices and outer shell rays at formal level t mod P."""
    result = []
    for a,b,c,d in SEEDS:
        f = []
        x = b*pow(d,-1,P)%P
        for m in ((a,b,c,d),(d,b,c,a)):
            sign = 1 if m[0]%4 == 1 else -1
            _,runs,_ = winding(tuple(sign*h for h in m),P)
            v,u = (-1,0),(0,1)
            rays = []
            for _,k in runs:
                rays.append(u)
                v,u = u,(2*k*u[0]-v[0], 2*k*u[1]-v[1])
            f.append(rays)
        # Reversed f acquires L^{(t-P)b/d} on the left.
        f[1] = [(u,(v+t*x*u)%P) for u,v in f[1]]
        for j in (0,1):
            # g run centers in backwards traversal, omitting the same inner ends.
            rays = f[j][:-1] + [(v,t*u) for u,v in f[1-j][:-1]]
            A = (1+b*b*t)*pow(d,-1,P)%P
            M = (A,b,b*t,d) if j==0 else (d,b,b*t,A)
            result.append((M,rays))
    return result


def primitive_chords():
    # Upper-triangular factors and lower slopes may merge in pairs only.
    slopes = [b*pow(q,-1,P)%P for _,b,_,q in SEEDS]
    assert all(x and (x+y)%P for x,y in product(slopes,repeat=2))
    # Angle reversal also interchanges the two constant diagonal entries.
    for (_,b,_,q),(_,c,_,r) in product(SEEDS,repeat=2):
        assert (q*c+b*r)%P
    params = (1,2,3)
    models = [mod_model(t) for t in params]
    def key(M,v):
        a,b,c,d = M
        x,y = v
        num,den = (a*x+b*y)%P,(c*x+d*y)%P
        assert num or den
        return num*pow(den,-1,P)%P if den else P
    def keys(seq,j):
        return [tuple(key(M,v) for M,v in zip(seq,pt))
                for pt in zip(*(model[j][1] for model in models))]
    front = [keys([I]*len(params),j) for j in range(4)]
    assert all(len(set(S))==len(S) for S in front)
    for k in range(1,7):
        for word in product(range(4),repeat=k):
            Ms = []
            for model in models:
                M = I
                for i in word:
                    M = tuple(z%P for z in mul(M,model[i][0]))
                Ms.append(M)
            for j in range(4):
                assert set(front[word[0]]).isdisjoint(keys(Ms,j))
    print('primitive chord check mod',P,'at',params,'through distance 6')


def main():
    primitive_chords()
    L = generators()
    T,bound = targets()
    m = min(min(mul(x,y)) for (x,_),(y,_) in product(L,repeat=2))
    print('minimum pair-product entry',m)
    assert m*m>bound
    seen = hits = 0
    for seq in product(L,repeat=3):
        V = set()
        prefix = I
        for M,S in seq:
            V.update(act(prefix,v) for v in S)
            prefix = mul(prefix,M)
        for U in combinations(sorted(V),4):
            seen += 1
            hits += ratio(*U) in T
    print('triple blocks',len(L)**3,'quartets',seen,'hits',hits)
    assert hits == 0


if __name__ == '__main__':
    main()
