"""WINDSEMI §§5–7: cut identities and lift checks, exact at fixed levels."""
from fractions import Fraction
from math import gcd
from z114_eisen_theta import jacobi, phi, syllables, winding
from z116_windsemi_null import HARD, I, check, divs, hardy, mul, shear


def H(a, i):
    s = sum((-1)**((j+a*j//(2*i))%2) for j in range(1,2*i))
    return (1-s)//2


def labels(M):
    a,b,c,d = M
    L = list(syllables(M))
    alpha, beta = (sum(t for q,t in L if q == u) for u in 'ab')
    z,r = divmod(phi(M)+2*(alpha+beta),3)
    assert r == 0
    if c:
        i = abs(c)//2
        assert z == (2*H(a,i)-1)*(1 if c>0 else -1)
        assert alpha == (H(a,i)-hardy(a%(4*i),i))*(1 if c>0 else -1)
        assert (H(a,i)-jacobi(i,a%(4*i))) % 4 == 0
    return alpha,beta,z


def table():
    count = 0
    for p in (9,13,17,25,49,121,625)+HARD[:5]:
        for i in range(1,p):
            if gcd(p,i)>1:
                continue
            x = pow(4*i,-1,p)
            d = (4*i*x-1)//p
            M = (p,-2*x,2*i,-d)
            a,b,z = labels(M)
            assert H(p,i) == H(p,x) == b+hardy(p,x)
            labels((-d,-2*x,2*i,p))
            count += 2
    print('signed matrices tested', count)


def bridge(n,E,want):
    """Start at B fractional; simplify successive runs in integer charts."""
    assert E[0]%n and len(E)%2==0
    M = I
    turns = 0
    seams = []
    D = (n,1)
    for i,t in enumerate(E):
        N = mul(M,shear(i+1,Fraction(t,n)))
        turns += M[2]<=0<N[2]
        if t%n:
            assert gcd(t,n) == 1
            D1 = (n,1) if i%2==0 else (1,n)
            assert all(Fraction(M[t]*D[t//2],D1[t%2]).denominator==1 for t in range(4))
            seams.append((i,D1))
        M = N
    assert M==I and turns==want
    if want == 1:
        check([Fraction(t,n) for t in E[1:]+E[:1]], n, True)
    delta = 0
    total = I
    for (i,L),(j,R) in zip(seams, seams[1:]+[(len(E),D)]):
        total = mul(total,shear(i+1,E[i]))
        X = I
        for k in range(i+1,j):
            X = mul(X,shear(k+1,E[k]//n))
        assert all(X[t]*L[t//2]%R[t%2]==0 for t in range(4))
        Y = tuple(X[t]*L[t//2]//R[t%2] for t in range(4))
        total = mul(total,Y)
        delta += labels(X)[2]-labels(Y)[2]
    assert total == I and delta == 4*turns
    print(n, 'runs',len(E),'seams',len(seams),'turns',turns,'defect',delta)


def twogaps(p, P, u,v, Q, s,r, w):
    # P starts B, Q starts A. Their exponents are in the integral charts.
    E = tuple(x*(p*p if j%2 else 1) for j,x in enumerate(P)) + (p*u,p*v)
    E += tuple(x*(p*p if j%2 else 1) for j,x in enumerate(Q)) + (p*s,p*r)
    bridge(p,E,w)
    ha = H(p,u)+H(p,r)
    ja = hardy(p,u)+hardy(p,r)
    jb = hardy(p,v)+hardy(p,s)
    assert ha == 2-2*w == H(p,v)+H(p,s)
    assert ja == sum(P[1::2])+sum(Q[::2])+ha
    assert jb == sum(Q[1::2])+sum(P[::2])+ha
    print(' ', (u,v,s,r), 'H sum',ha,'J sums',ja,jb)


def half():
    seen = 0
    for p in (9,13,17,25,73,241,409,4545):
        for i in range(1,20):
            for y in range(1,20):
                if gcd(i*y,p) != 1:
                    continue
                c = (i+y)*pow(4*i*y,-1,p)%p or p
                d,r = divmod(4*c*i*y-i-y,p)
                assert not r and d>0
                V = 1-4*c*y
                assert H(p,i)+H(p,y)+H(V,d) == 1
                assert hardy(p,i)+hardy(p,y)+hardy(V%(4*d),d) == 1
                seen += 1
    print('single-bridge lift checks',seen)


def raw():
    p = 241
    entries = (1,16,1,61,161,2,37,57,163,35,3,13,2,13)
    T = sorted(set().union(*(set(divs(x)) for x in entries)))
    print('241 divisor menu',*T)
    for i in T:
        for y in T:
            g = gcd(i,y)
            M = 4*i*y//g
            for e in (-p%M, -pow(p,-1,M)%M):
                assert ((i+y)//g)%e != 0


def cone():
    for n,q,a,b in ((9,5,4,4),(25,7,2,6),(49,5,4,4),(121,7,4,6),(625,7,4,6),(4545,11,6,10)):
        k = pow(b,-1,q)
        t = (1+n*a*k)//q
        sign = 1 if q%4==1 else -1
        turn,F,G = winding(tuple(sign*x for x in (t,a,n*k,q)),n)
        E = [-x*(1 if letter=='b' else n*n) for letter,x in reversed(G)] + [t*n for _,t in F]
        assert min(E)>0
        if all(x%n==0 or gcd(x,n)==1 for x in E):
            bridge(n,E,turn)
        else:
            print(n,'cone turn',turn,'not all fractions of exact denominator')


def main():
    table()
    half()
    cone()
    twogaps(4545,[1148],1,7954,[14],82,97,1)
    twogaps(73,[22],1,55,[2],11,5,1)
    twogaps(13,[1,1,1],4,9,[1],5,2,1)
    twogaps(241,[1,16,1],61,161,[2],37,57,1)
    twogaps(73,[1,1,1],16,8,[2,1,1],21,20,1)
    twogaps(25,[2,1,7],1,19,[1,1,1],11,4,2)
    raw()


if __name__ == '__main__':
    main()
