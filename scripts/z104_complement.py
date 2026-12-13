"""Finite pressure test for the nontrivial 4-gap crossing in COMPLEMENT §2."""
from math import gcd, isqrt
from pathlib import Path


def divisors_square(r):
    return [k for k in range(1, r*r+1) if r*r % k == 0]


def families(R, L):
    # r*C - s*D = 1. Both orientations are exchanged by swapping the two splits.
    for r in range(1, R+1):
        for s in range(1, R+1):
            if gcd(r,s) != 1:
                continue
            for D in range(1, L+1, 2):
                C, rem = divmod(1+s*D,r)
                if rem or C % 2 == 0 or C > L:
                    continue
                F, G = D + 4*r, C + 4*s
                A, B = F*C, G*D
                assert A-B == 4
                for u in divisors_square(r):
                    for v in divisors_square(s):
                        m, n = C*G*u, F*D*v
                        if gcd(m,n) != 1:
                            continue
                        a = pow(n,-1,m)
                        d = (a*n-1)//m
                        assert 0 < d < n
                        yield (r,s,C,D,u,v), (m,n,a,d,B)


def pressure(R, L, H):
    groups = []
    for name in ['star_prime_zeros','gstar_zeros','r8_zeros_1e10','composite_zeros_le8e6']:
        lines = Path('data/z58/screens', name+'.txt').read_text().splitlines()
        groups.append({int(x.split()[0]) for x in lines if x and x[0] != '#'})
    groups.append({193,241,2521,3361,66529,5101441})
    targets = set.union(*groups)
    found = {}
    first = {}
    for key, (m,n,a,d,B) in families(R,L):
        r,s,C,D,u,v = key
        F,G = D+4*r,C+4*s
        for h in range(H+1):
            for j in range(H+1):
                aa,bb,cc,dd = a+m*h,n-d+n*j,m-a+m*j,d+n*h
                p = 4*cc*dd-B*(1+h+j)
                if p < 2 or p % 4 != 1:
                    continue
                assert p == F*C*cc*dd-G*D*aa*bb
                X, Y = (4*m*dd-B)//(F*G), (4*n*cc-B)//(C*D)
                assert X*Y == 4*u*v*p+1 and min(X,Y) > 0
                q = gcd((X+1)//4, u*v)
                assert q*q % (u*v) == 0 and (Y+1) % (4*q) == 0
                f,e = u*v//q, q*q//(u*v)
                b,t = (X+1)//(4*q), (Y+1)//(4*q)
                x,y,z = e*b*t,p*q*b,p*q*t
                assert 4*x*y*z == p*(x*y + x*z + y*z)
                info = (p,key,h,j,(aa,bb,cc,dd),(X,Y),(x,y,z))
                if p in targets:
                    found.setdefault(p,info)
                if p % 840 in (1,121,169,289,361,529):
                    if f not in first or p < first[f][0]:
                        first[f] = info
    for group in groups:
        print(len(group), sorted(group.intersection(found)))
    for p in sorted(found):
        print(found[p])
    for f in sorted(first)[:6]:
        print('f =', f, first[f])


def sweep(targets):
    # Complete positive r,s search: the base value exceeds 2 max(m,n)-4.
    T = (max(targets)+4)//2
    count = 0
    found = {}
    for C in range(1,isqrt(T)+1,2):
        for D in range(1,isqrt(T)+1,2):
            if gcd(C,D) != 1:
                continue
            for s in range((-pow(D,-1,C))%C or C, (T//C-C)//4+1, C):
                r = (1+s*D)//C
                F,G = D+4*r,C+4*s
                if F*D > T:
                    break
                B = G*D
                for u in range(1,T//(C*G)+1):
                    if r*r % u:
                        continue
                    m = C*G*u
                    for v in range(1,T//(F*D)+1):
                        n = F*D*v
                        if s*s % v or gcd(m,n) != 1:
                            continue
                        count += 1
                        a = pow(n,-1,m)
                        d = (a*n-1)//m
                        c = m-a
                        p0 = 4*c*d-B
                        assert p0 > 2*max(m,n)-4
                        for p in targets:
                            if p < p0 or p in found:
                                continue
                            # At least one coordinate <= sqrt((p-p0)/(4mn)).
                            for w in range(isqrt((p-p0)//(4*m*n))+1):
                                for swap in (False,True):
                                    U,V = 4*n*c-B, 4*m*d-B
                                    if swap:
                                        U,V = V,U
                                    z,rem = divmod(p-p0-U*w,V+4*m*n*w)
                                    if rem or z < 0:
                                        continue
                                    h,l = (z,w) if swap else (w,z)
                                    assert p == 4*(c+m*l)*(d+n*h)-B*(1+h+l)
                                    found[p] = (r,s,C,D,u,v,h,l)
    print('full', targets, T, count, found)


def any_transfer(p):
    # Use the actual Type II pairs only as a necessary filter on mn.
    candidates = set()
    for k in range(3,(p+4)//3+1,4):
        x = (p+k)//4
        for i in range(1,x+1):
            if x % i:
                continue
            for j in range(1,x//i+1):
                if x%(i*j) or gcd(i,j)>1 or (i+j)%k:
                    continue
                e,f = x//(i*j), (i+j)//k
                candidates.add((e*f*f,4*e*f*i-1,4*e*f*j-1))
    T = p+4
    hits = []
    raw = 0
    for E,X,Y in sorted(candidates):
        for B in range(1,T//isqrt(E)+1,2):
            P = E*B*(B+4)
            if P > T*T:
                break
            for m in range(max(2,(P+T-1)//T),isqrt(P)+1):
                if P%m:
                    continue
                n = P//m
                if gcd(m,n)>1:
                    continue
                a = pow(n,-1,m)
                d = (a*n-1)//m
                c = m-a
                L = p-4*c*d+B
                for h in range(L//(4*n*c-B)+1):
                    l,rem = divmod(L-h*(4*n*c-B),4*m*(d+n*h)-B)
                    if rem:
                        continue
                    raw += 1
                    t = 1+h+l
                    U,V = 4*m*(d+n*h)-B,4*n*(c+m*l)-B
                    assert U*V == X*Y*B*(B+4)
                    if t*U%X == t*V%Y == 0:
                        hits.append((E,X,Y,B,m,n,h,l,t))
    print('transfer',p,len(candidates),raw,hits[:5])


if __name__ == '__main__':
    any_transfer(5569)
    pressure(12,61,6)
    sweep([409,577,3361,5569,9601,23929])
