"""Finite diagnostics: both roots lifted below half B; full split verification."""
from math import gcd
from sympy import divisors, factorint, sqrt_mod
from z90_joint_frames import triples


def test(p):
    n = paid = extra = 0
    best = first = extra_pair = shifted = None
    for B in range(7,1500,4):
        if gcd(B,p)>1 or any(v != 1 for v in factorint(B).values()):
            continue
        for e in divisors((B+1)//4):
            if e == 1: continue
            for t in sqrt_mod(-p*pow(4*e,-1,B),B,all_roots=True):
                f = (-t*pow(p,-1,B)) % B
                if max(t,f)*2 >= B: continue
                S,H = (p*f+t)//B,(4*e*t*f-1)//B
                assert S*B==p*f+t and H*B==4*e*t*f-1 and H%(4*e)==1
                n+=1
                if best is None or t*f*best[0]<best[2]*best[3]*B:
                    best=B,e,t,f,H
                if S%H and shifted is None and S>=H+4*t*f:
                    for d in divisors(S):
                        if d>H and (d-H)%(4*t*f)==0:
                            ep = e+B*((d-H)//(4*t*f))
                            assert B*d==4*ep*t*f-1
                            v=S//d
                            x,y,z=ep*t*v,p*ep*t*f,p*ep*v*f
                            assert 4*x*y*z==p*(x*y+y*z+z*x)
                            shifted=B,e,t,f,H,d,ep
                            break
                if S%H==0:
                    paid+=1
                    v=S//H
                    x,y,z=e*t*v,p*e*t*f,p*e*v*f
                    assert 4*x*y*z==p*(x*y+y*z+z*x)
                    if first is None: first=B,e,t,f,H
                    if H>1 and gcd(H,B)==1:
                        extra+=1
                        if extra_pair is None:
                            extra_pair=B,e,t,f,H
                            # Does a different price already pay at B alone?
                            assert all((4*d+p)%B for d in divisors(((B+1)//4)**2))
    print(p, n, paid, extra, best, first, extra_pair, 'shift', shifted)


if __name__=='__main__':
    p=3361
    for x,y,z in triples(p,4):
        if y%p==0:
            print('II',x,y//p,z//p,factorint(4*y//p-1),factorint(4*z//p-1))
    for p in (409,577,3361,8813281,11119687681,3153419441929,3189177846574333650961):
        test(p)
