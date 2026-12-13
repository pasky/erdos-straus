"""Exact R2 proper-block primal and two-level separating certificate. Stdlib only."""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod

from z103_fourier import factors

P = 4585020228792557975722911409
A, B, D = 113, 151, 67177814991393043071601
Q, R = 672949, 198225751771
T, M = 43, 1809

# Lucas witnesses; the remaining primes are small enough for trial division.
LUCAS = {
    P: (22, (2,2,2,2,3,3,78877,31800541,12693864883451)),
    D: (14, (2,2,2,2,3,5,5,12791,4376632983568723)),
    12693864883451: (2, (2,5,5,149,6067,280843)),
    4376632983568723: (2, (2,3,3,116167,2093075287)),
}


def prime(n):
    if n not in LUCAS:
        assert n < 10**12 and factors(n) == (n,)
        return
    a, qs = LUCAS[n]
    assert prod(qs) == n-1 and pow(a,n-1,n) == 1
    for q in set(qs):
        prime(q)
        assert gcd(pow(a,(n-1)//q,n)-1,n) == 1


def phi(n):
    for q in set(factors(n)):
        n = n//q*(q-1)
    return n


def proj(t,x):
    assert gcd(x,t) == 1
    return min(x%t, -x%t)


def box(qs, ns):
    return [prod(q**i for q,i in zip(qs,v)) for v in product(*(range(n+1) for n in ns))]


def check_psd(mat):
    # Exact successive 1x1 Schur complements, including singular cases.
    while mat:
        d,*row = mat[0]
        assert d >= 0
        assert row == [r[0] for r in mat[1:]]
        assert d or not any(row)
        mat = [[x-y*z/d if d else x for x,y in zip(xs,row)] for z,*xs in mat[1:]]


def proper(t, qs, ns, moment):
    full = {proj(t,x) for x in box(qs,ns)}
    blocks = 0
    for b in product(*(range(n+1) for n in ns)):
        if b == ns:
            continue
        columns = box(qs,b)
        rest = box(qs,[n-k for n,k in zip(ns,b)])
        d = len({proj(t,x) for x in rest})
        translates = [{proj(t,x*pow(u,-1,t)) for x in full} for u in columns]
        iso = [len(S-set().union(*(translates[:i]+translates[i+1:]))) if len(columns)>1 else 0
               for i,S in enumerate(translates)]
        check_psd([[len(full)*moment(u*pow(v,-1,t)%t)-d-(iso[i] if u==v else 0)
                    for v in columns] for i,u in enumerate(columns)])
        blocks += 1
    print('level',t,'projective',len(full),'proper blocks incl. 1',blocks)
    return full


def main():
    for n in (P,A,B,D,Q,R,T):
        prime(n)
    u = T*M
    K, J = (P+T)//4, (P+u)//4
    assert P%840 == 289 and K == A*B*D and J == A*A*Q*Q*R
    assert gcd(K,J)==A and Q%T==T-1 and Q%M==1 and R%u==Q%u
    print('Lucas + trial',P,'mod 840',P%840,'K',K,'Kprime',J)
    # Lower probability: all odd characters nontrivial on <21>, uniformly.
    X = {pow(21,i,T) for i in range(7)}
    assert len(X)==7 and pow(21,7,T)==1 and {A%T,B%T,D%T} == {(-pow(21,i,T))%T for i in (3,1,2)}
    assert F(1,18) <= F(7,21)
    def moment(v):
        s = 1 if v in X else -1
        assert s*v%T in X
        return F(s if s*v%T == 1 else -F(s,6))
    lower = proper(T,(A,B,D),(1,1,1),moment)
    # Upper probability: autocorrelation of the true signed indicator of a miss.
    pos = {x%u for x in box((A,Q,R),(2,2,1))}
    neg = {-x%u for x in pos}
    assert len(pos)==6 and pos.isdisjoint(neg)
    def genuine(v):
        return F(sum((v*x%u in pos)-(v*x%u in neg) for x in pos),len(pos))
    upper = proper(u,(A,Q,R),(2,2,1),genuine)
    common = {proj(u,x) for x in (1,A,J,J//A)}
    overlap = {x for x in upper if proj(T,x) in lower}
    assert len(common)==4 and common<=overlap and len(overlap)==6
    deleted = {proj(u,x) for x in box((A,Q,R),(2,1,1))}
    assert deleted==upper and pow(Q,2,u)==1 and Q%T==T-1
    e = phi(u)//phi(T)
    bound = F((2*len(common)-len(overlap))**2,e*len(lower)*len(upper))
    print('|R|',len(common),'W',len(overlap),'e',e,'affinity^2 required >=',bound,'inflated mass forced 0')
    assert bound>0


if __name__ == '__main__':
    main()
