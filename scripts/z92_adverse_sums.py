"""Check both radix decoders against literal signed triples at two probes."""
from z92_adverse_fixed import divisors


def triples(p):
    for x in range(1,3*p//4+1):
        M,k=p*x,4*x-p
        for d in divisors(x*x):
            for s in (1,p,p*p,-1,-p,-p*p):
                h=s*d
                if (M+h)%k or (M+M*M//h)%k:
                    continue
                y,z=(M+h)//k,(M+M*M//h)//k
                if not y or not z or y<0<z or 0<y<x or 0<z<y or y<z<0:
                    continue
                assert 4*x*y*z == p*(x*y+x*z+y*z)
                yield x,y,z


for p in (577,3361):
    seen=set()
    count=both=0
    for xyz in triples(p):
        R=sum(xyz)
        S=4*R-p
        J,r=divmod(R,p)
        H=4*((S+3*p*p)//(4*p*p))-1
        Z=(p*H+1)//4
        u=R-p*Z
        first=H>0 and u>0
        second=p<4*r<=2*p and J>0
        P=[x//p for x in xyz if x%p==0]
        if len(P)==1:
            X,Y=(x for x in xyz if x%p)
            assert P==[Z] and H*X*Y==u*Z and abs(4*u)<2*p*p
            assert first==(min(xyz)>0)
        else:
            Y,W=P
            assert r in xyz and J==Y+W and (4*r-p)*Y*W==J*r
            assert second==(min(xyz)>0)
        key=(R,len(P))
        assert key not in seen
        seen.add(key)
        count += min(xyz)>0
        both += first and second
    print(p,'total',len(seen),'positive',count,'both',both)
