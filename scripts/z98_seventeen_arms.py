"""Integer tests of the gap-three lift in SEVENTEEN §§7–8."""
from math import isqrt
from scripts.z98_seventeen_mix import prime, rows


def whole():
    for f in range(1,14):
        for v in range(isqrt(f)+1):
            bound = isqrt(3*f-3*v*v)
            for u in range(-bound,bound+1):
                k = 3*f-3*v*v-u*u
                if k > 0 and k+2*u-1 == -f:
                    yield f,k,u,v


def repartition(p):
    for b,w,e,f in rows(p):
        for k,d in ((b,w),(w,b)):
            if k >= 3*f:
                continue
            D = 4*e*f*k-1
            for s in range(1,isqrt(e)+1):
                if e%(s*s):
                    continue
                F = s*f
                N = s*(p*f+k)
                assert N == s*d*D
                A = isqrt((p+3)*F)
                while A*A >= N:
                    B = (p+3)*F-A*A
                    if isqrt(A*A-N)**2 == A*A-N and 3*isqrt(B//3)**2 == B:
                        yield F,s*k,D,A
                    A -= 1


def all_sources(p):
    for b,w,e,f in rows(p):
        for k in (b,w):
            for s in range(1,isqrt(e)+1):
                if e%(s*s):
                    continue
                F = s*f
                N = s*(p*f+k)
                for a in range(1,isqrt(N)+1):
                    if N%a or (a+N//a)%2:
                        continue
                    A = (a+N//a)//2
                    for v in range(isqrt(F-1)+1):
                        t,r = divmod(A*A-p*F,F-v*v)
                        if not r and t%4 == 3:
                            yield t, A, v, F, s*k


print('whole',list(whole()))
for t,A,v,F,K in sorted(all_sources(2521)):
    assert not prime(t)
    print('source', t, A, v, F, K)
X,t = 29**2,843
assert 4*X == 2521+t and prime(2521)
S = {(2521**i*29**j)%t for i in range(2) for j in range(3)}
assert not any((-r)%t in S for r in S)
for p in (2521,68209,96769):
    assert p%17 == 5 and prime(p)
    R = (p+3)//4
    assert not any(R%i == 0 for i in range(2,R+1,3))
    print('repartition',p,list(repartition(p)))
e,f,k,u,v = 28994,7,2,-4,1
D = 4*e*f*k-1
A,d = D+u,D+2*u
p = 376609792609
assert p%17 == 5 and p%840 in {1,121,169,289,361,529}
assert all(prime(n) for n in (p,(p+12)//17,(3*p+2)//17,(p+3)//4))
assert A*A+3*v*v == (p+3)*f and d*D == p*f+k == A*A-u*u
X,Y,Z = e*k*d, p*e*k*f, p*e*d*f
assert 4*X*Y*Z == p*(X*Y+Y*Z+Z*X)
print('paid',p,A,D,d,X,Y,Z)
