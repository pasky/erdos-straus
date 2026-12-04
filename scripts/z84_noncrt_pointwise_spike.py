"""Finite normalized-level spike. --generate emits certificates; default replays them.
No reliance on a probable-prime decision: the trace test proves primality.
"""
from itertools import combinations
from math import gcd, isqrt, prod
from pathlib import Path
import sys

PINS = [r for r in range(11,400,4) if all(r%d for d in range(2,isqrt(r)+1))][:28]
Q = prod(PINS)
assert len(PINS)==28
DATA = Path('data/z84/noncrt_pointwise/spike.txt')


def V(P, n, mod):
    a,b = 2,P
    for bit in bin(n)[2:]:
        c = (a*b-P)%mod
        if bit=='0': a,b=(a*a-2)%mod,c
        else: a,b=c,(b*b-2)%mod
    return a


def trace_test(N, pins, P):
    # One common quadratic for ALL pin primes; order divides l-1 or l+1 at each l|N.
    F = prod(pins)
    assert (N+1)%F==0 and F>isqrt(N)+1
    if V(P,N+1,N)!=2:
        return False
    return all(gcd(V(P,(N+1)//r,N)-2,N)==1 for r in pins)


def ring_test(N,pins,P):
    """Independent verifier in (Z/N)[T]/(T²-PT+1), no Lucas V recurrence."""
    F=prod(pins)
    if N<3 or N%2==0 or (N+1)%F or F<=isqrt(N)+1:
        return False
    def mult(y,z):
        a,b=y;c,d=z;bd=b*d
        return ((a*c-bd)%N,(a*d+b*c+P*bd)%N)
    def power(base,e):
        z=(1,0)
        for bit in bin(e)[2:]:
            z=mult(z,z)
            if bit=='1':z=mult(z,base)
        return z
    def check_sublist(z,rr):
        if len(rr)==1:
            a,b=z;a-=1
            return gcd(a*a+P*a*b+b*b,N)==1
        m=len(rr)//2;left,right=rr[:m],rr[m:]
        return check_sublist(power(z,prod(right)),left) and check_sublist(power(z,prod(left)),right)
    z=power((0,1),(N+1)//F)
    return power(z,F)==(1,0) and check_sublist(z,pins)


def get_trace(N,pins):
    if N<=3 or N%2==0 or any(N%d==0 for d in (3,5,7,11,13,17,19)) or pow(2,N-1,N)!=1:
        return None
    return next((P for P in range(3,80) if trace_test(N,pins,P)),None)


def main(gen):
    if gen:
        p = 1+840*((-2*pow(840,-1,Q))%Q)
        while not (T:=get_trace(p,PINS)):
            p+=840*Q
        print('# planted p and its n+1 trace',p,T,flush=True)
    else:
        rows = DATA.read_text().splitlines()
        p,T = map(int,rows[0].split()[-2:])
    assert p%840==1 and p%Q==Q-1 and ring_test(p,PINS,T)
    U = 1+(7*p.bit_length()+19)//20   # Mw < 1+log(sqrt(p)); log 2 < 7/10
    # All f have 1<=omega(f)<=7, odd; cents accumulated exactly in units of 1/128.
    cost, ncert, seen = 0,0,set()
    if gen:
        def records():
            for k in (1,3,5,7):
                for rr in combinations(PINS,k):
                    f=prod(rr)
                    if (f+1)//4>isqrt(p): continue
                    w=p+(p+1)//f
                    if Q//f<=isqrt(w)+1: continue
                    if (T:=get_trace(w,[r for r in PINS if f%r])):
                        yield f,T
    else:
        def records():
            for row in rows[1:]:
                if row and row[0]!='#': yield tuple(map(int,row.split()))
    for f,T in records():
        assert Q%f==0 and f%4==3 and f not in seen and (f+1)//4<=isqrt(p)
        seen.add(f)
        pins=[r for r in PINS if f%r]
        k=len(PINS)-len(pins)
        w=p+(p+1)//f
        assert f<w and (p+1)%f==0 and w*f==(f+1)*p+1 and k in (1,3,5,7)
        if not gen: assert ring_test(w,pins,T)
        if gen: print(f,T)
        ncert+=1
        cost+=2**(7-k)
        if gen and cost>2*U*128: break
    assert cost>2*U*128
    text=f'# levels={ncert} ordered_Rw_at_least={cost}/128 BM_at_most={U} p_bits={p.bit_length()}'
    if not gen: assert text==rows[-1]
    print(text)


if __name__=='__main__':
    main(sys.argv[1:]==['--generate'])
