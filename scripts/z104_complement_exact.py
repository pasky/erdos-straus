"""Exact last-prime tests at small fixed targets, by the central divisor, no primary ES list."""
from math import isqrt


def prime(n):
    return n >= 2 and all(n%d for d in range(2,isqrt(n)+1))


def rows(p,Q,sigma):
    # W=1 covers all W<=p^.02 here. Even Q or square factors are not used.
    assert p < 2**50
    N = p*p + 4*Q*sigma
    for d in range(4*Q-p%(4*Q), isqrt(N)+1,4*Q):
        if N%d:
            continue
        D = N//d
        K,z = (d+D+2*p)//(4*Q),(D-d)//(4*Q)
        assert Q*(K*K-z*z) == p*K+sigma
        if z%8 != 1 or not prime(K):
            continue
        L = (Q*K-p)//2
        if not (10*L<p<16*L and K%2==1 and L%2==1):
            continue
        # |f(L)-Qz| = Q/(f(L)+Qz) < 1/z < p^(-.025)
        assert z**40 > p and K>Q
        b = min(z%K,(-z)%K)
        assert (Q*b*b+sigma)%K==0
        x,y = Q*(K+z)//2,Q*(K-z)//2
        Z = sigma*p*(x*y//Q)
        assert 4*x*y*Z == p*(x*y+x*Z+y*Z)
        yield Q,L,K,z,b,(x,y,Z)


# Lucas certificates used only to check the output of the large example.
CERT = {
    40004405662231271131881481: (29, [2,3,5,17949199,2063664030574169]),
    17949199: (3, [2,3,241,12413]),
    2063664030574169: (3, [2,11,23450727620161]),
    23450727620161: (17, [2,3,5,8142613757]),
    8142613757: (2, [2,2035653439]),
    2035653439: (7, [2,3,7,13,3728303]),
    3728303: (5, [2,1864151]),
    1864151: (11, [2,5,23,1621]),
    79766443076872510565357: (2, [2,101,73973,2669104819114243]),
    2669104819114243: (3, [2,3,9643,23027,2003387]),
    2003387: (2, [2,7,11,13009]),
}


def lucas(n):
    if n<10**6:
        return prime(n)
    a,factors = CERT[n]
    left = n-1
    assert pow(a,left,n)==1
    for q in factors:
        assert lucas(q) and left%q==0 and pow(a,(n-1)//q,n)!=1
        while left%q==0:
            left //= q
    return left==1


def large():
    p,Q,W = 40004405662231271131881481,197,3
    assert lucas(p) and p%840==121 and W**50<=p
    assert prime(Q) and pow(Q,(p-1)//2,p)==p-1
    # The target was selected by reverse search; this replays the arc and
    # last-prime test without feeding either z or P to the loop.
    for P in range(3**48+4,3**48+10**6,8):
        K = W*P
        L = (Q*K-p)//2
        if (p*K+1)%Q or not 10*L<p<16*L:
            continue
        z = isqrt(2*L*Q*K)//Q
        if z%8!=1 or z%W!=2 or 2*L*K-Q*z*z!=1:
            continue
        assert lucas(P) and z**40>p and L%2==1
        assert (Q*z*z+1)%P==0
        x,y = Q*(K+z)//2,Q*(K-z)//2
        Z = p*x*y//Q
        assert 4*x*y*Z == p*(y*Z+x*Z+x*y)
        print('large',P,z,L,(x,y,Z))
        return
    raise AssertionError('missing large hit')


if __name__ == '__main__':
    large()
    for p in (3361,5569,9601,35809,169369,1099249):
        assert prime(p) and p%840 in (1,121,169,289,361,529)
        q = next(t for t in range(2,p) if pow(t,(p-1)//2,p)==p-1)
        positive = []
        for Q in range(5,min(p,161),4):
            if pow(Q,(p-1)//2,p)!=p-1 or any(Q%(d*d)==0 for d in range(2,isqrt(Q)+1)):
                continue
            positive.extend(rows(p,Q,1))
        print(p,'least',q,'positive',positive,'signed',list(rows(p,3,-1)))
