"""Necessary-condition falsifiers and canonical norm-square checks for SEVENTEEN R2b."""
from math import gcd
from scripts.z98_seventeen_mix import rows, prime


def receivers(n):
    # b>=2 even. a and f need not be primitive or coprime to n.
    for a in range(1,(n+2)//7+1):
        for e in range(1,(n+2)//(7*a)+1):
            c = 4*e*a
            for b in range(2*(n//(2*c)+1), (n+a)//(c-1)+1, 2):
                f,m = divmod(a+b,c*b-n)
                if m == 0:
                    assert 4*e*f*a*b == n*f+a+b
                    yield e,f,a,b


def nonterminal(p,r,Z):
    counts = []
    for z in range(2,Z):
        attempts = 0
        for e,f,a,b in receivers(p*z*z):
            attempts += 1
            u,v = 4*e*f*a-1,4*e*f*b-1
            assert (e*e*(u+v-2))%(2*r) != 0
        counts.append(attempts)
    print('nonterminal',p,r,Z,counts)


def support():
    p=2521
    assert prime(p) and p%840==1 and p%17==5
    old=16*p+1
    assert old==11*19*193 and all(prime(n) for n in (11,19,193))
    old_labels={11,19,11*193,19*193}
    for u in old_labels:
        v = old//u
        assert u%4==v%4==3 and u*v==old
    labels=set()
    for a,b,e,f in rows(p):
        for d in (a,b):
            u=4*e*f*d-1
            assert gcd(u,old)==1
            assert not any((u-x)%p==0 or (u+x)%p==0 for x in old_labels)
            labels.add(u)
    print('actual primitive labels',sorted(labels))


if __name__=='__main__':
    nonterminal(2521,1237,3)
    nonterminal(3361,1453,9)
    support()
