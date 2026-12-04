"""One fixed n at a time: positive (star) words, inverse-fibre weights and BM diagnostics.
Uses GNU factor in batches (no Python modules outside the standard library).
"""
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, prod
from pathlib import Path
from subprocess import run


def facts(ns):
    ns = sorted(set(ns))
    if not ns:
        return {}
    result = run(['factor'], input='\n'.join(map(str, ns))+'\n', text=True,
                 capture_output=True, check=True).stdout.splitlines()
    fs = {}
    for key, row in zip(ns, result, strict=True):
        num, ff = row.split(':')
        pp = list(map(int, ff.split()))
        assert int(num) == key == prod(pp)
        fs[key] = Counter(pp)
    return fs


def divisors(ff):
    ds = [1]
    for q, e in ff.items():
        ds += [d*q**j for j in range(1, e+1) for d in ds]
    return ds


def tau(ff):
    return prod(e+1 for e in ff.values())


def words(n):
    # min(u,b,C)=v implies 4v^3-2v<=n, by monotonicity on positive triples.
    v = 1
    while 4*v**3-2*v <= n:
        v += 1
    ix = range(1, v)
    fs = facts([n+u for u in ix]+[4*c*n+1 for c in ix])
    out = set()
    for v in ix:
        for f in divisors(fs[n+v]):
            c, rem = divmod(f+1, 4*v)
            b = (n+v)//f
            if rem == 0 and v <= b and v <= c:
                out.add((v,b,c))
        for f in divisors(fs[4*v*n+1]):
            u, rem = divmod(f+1,4*v)
            if rem == 0:
                b = ((4*v*n+1)//f+1)//(4*v)
                if v < u <= b:
                    out.add((u,b,v))
    assert all(4*c*u*b-u-b == n for u,b,c in out)
    return out


def level(n,H):
    fs = facts([4*c*n+1 for c in range(1,H+1)]+[4*c for c in range(1,H+1)])
    m, w = [], Fraction(0)
    m3, w3 = [], Fraction(0)
    levels = {c:divisors(fs[4*c*n+1]) for c in range(1,H+1)}
    def endpoint(d,g,t):
        return d*((g+1)//gcd(t,g+1))
    charges = {endpoint(d,(4*c*n+1)//d,4*c) for c,dl in levels.items() for d in dl}
    tau_table = {k:tau(v) for k,v in facts(charges).items()}
    out = set()
    for c in range(1,H+1):
        t = 4*c
        ff = fs[t*n+1]
        negative = [e for r,e in ff.items() if pow(-t%r,(r-1)//2,r) == r-1]
        # product of local means of (-t / d) over a uniform divisor of tn+1
        sig = 0 if any(e%2 for e in negative) else Fraction(1,prod(e+1 for e in negative))
        phi = prod((q-1)*q**(v-1) for q,v in fs[t].items())
        m.append(float((1-sig)/phi))
        for d in levels[c]:
            g=(t*n+1)//d
            wt3=Fraction(1,max(tau(ff),tau_table[endpoint(d,g,t)],tau_table[endpoint(g,d,t)]))
            # Compute the negative-symbol bit from the already known factorization of tn+1.
            sign=1
            for r in ff:
                if pow(-t%r,(r-1)//2,r) == r-1:
                    j=d
                    while j%r==0: sign=-sign; j//=r
            if sign==-1: m3.append(float(2*wt3/phi))
            if (d+1)%t == 0:
                assert sign==-1
                w3 += wt3
                u,b=(d+1)//t,((t*n+1)//d+1)//t
                assert 4*c*u*b-u-b == n
                w += Fraction(1,tau(ff))
                out.add((min(u,b),max(u,b),c))
    return sum(m), w, out, sum(m3), w3


def run_panel():
    z14 = [int(l) for l in Path('data/z58/screens/star_prime_zeros.txt').read_text().splitlines() if l and l[0].isdigit()]
    z7 = [105,1465,3865,4545,10305,12145,39361,67425]
    hard = [2521,3361,21841,76441,113035442521,183783601,2238327841,4367159449,3153419441929]
    r8zero = [11,17,131,241,1590284203561,6955940568721]
    print('# n H R R_even R[H] W_level[H] M_level[H] W_level[all] W_endpoint[all] W_min3[all] W3[H] M3[H]')
    for n in [81,121,169,17_401_609]+z7+z14+r8zero+hard+[3189177846574333650961]:
        partial = n > 10**17
        H = min(320,isqrt(n))
        m, w, truncated, m3, w3 = level(n,H)
        oo = truncated if partial else words(n)
        assert {e for e in oo if e[2]<=H} == truncated
        fs = facts([v for a,b,c in oo for v in (4*c*n+1,n+a,n+b)])
        wt, wa, wall = [Fraction(0) for _ in range(3)]
        ne, nH = 0, 0
        for a,b,c in oo:
            assert a!=b  # odd rows
            ne += 2*(c%2==0)
            nH += 2*(c<=H)
            t, u, v = [tau(fs[h]) for h in (4*c*n+1,n+a,n+b)]
            wt += Fraction(2,t)
            wa += Fraction(1,u)+Fraction(1,v)
            wall += Fraction(2,max(t,u,v))
        assert w == sum((Fraction(2,tau(fs[4*c*n+1])) for a,b,c in oo if c<=H),Fraction())
        assert w3 == sum((Fraction(2,max(tau(fs[4*c*n+1]),tau(fs[n+a]),tau(fs[n+b])))
                          for a,b,c in oo if c<=H),Fraction())
        assert 0<=w3<=w and 0<=m3<=m+1e-10
        if n in [81,121,169]: assert m == m3 == 0
        else: assert m>=m3-1e-10 and m3>0
        if n in z7+z14+[17401609,81,121,169]: assert not oo
        if n in r8zero: assert ne == 0
        if partial:
            print(n,H,'- -',nH,f'{float(w):.6f} {m:.6f} - - - {float(w3):.6f} {m3:.6f}')
        else:
            print(n,H,2*len(oo),ne,nH,f'{float(w):.6f} {m:.6f} {float(wt):.6f} {float(wa):.6f} {float(wall):.6f} {float(w3):.6f} {m3:.6f}')


def smooth():
    # Fix 840 fibre; grow number of preinstalled distinct 3 mod 4 prime factors of p+1.
    # Actual values of p (not just pseudoprime checks) decided by GNU factor.
    q = 1
    print('# forced r | p+1: k p count f=3(4) | Q with C<sqrt(p), their W_level, W_endpoint_fixed, W_endpoint_swapped')
    for k,r in enumerate([11,19,23,31,43,47,59,67,71,79,83],1):
        q *= r
        a = 1+840*((-2*pow(840,-1,q))%q)
        ns = [a+840*q*i for i in range(120)]
        p = next(p for p,ff in facts(ns).items() if ff=={p:1})
        ds = [d for d in divisors(facts([q])[q]) if d%4==3 and (d+1)//4<=isqrt(p)]
        levels = [(d+1)*p+1 for d in ds]
        opposite = [p+(p+1)//d for d in ds]
        ff = facts(levels+opposite+[p+1])
        vals = [sum(Fraction(1,tau(ff[h])) for h in part) for part in (levels,[p+1]*len(ds),opposite)]
        print(k,p,len(ds),*(f'{float(v):.7f}' for v in vals))


if __name__ == '__main__':
    run_panel()
    smooth()
