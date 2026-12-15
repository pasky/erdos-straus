# Independent replay for CLOCK §1 (canonical b=2 modulus); ordinary arithmetic only.
from math import gcd
def pell_pow(c,D,r,mod):
    x,y=1,0
    for _ in range(r): x,y=(c*x+D*y)%mod,(x+c*y)%mod
    return x,y
obstr=0; n=0; gen=0
for A in range(9,20000):
    for M in ([4*A+1] + ([m for m in [m for m in range(A|1,4*A+2,2)][::max(1,A//3)] if m!=4*A+1] if A<400 else [])):
        assert M%2==1 and A<=M<=4*A+1
        c=M+((5*pow(4,-1,M))%M); assert M<=c<2*M and (4*c-5)%M==0
        H=c-1; D=c*c-1; L=M*H
        assert gcd(M,H)==1 and H>5
        # residues: honest 5th power mod H, (-1,0) mod M, CRT
        x5,y5=pell_pow(c,D,5,H)
        assert (x5%H,y5%H)==(1,5)
        u=pow(M,-1,H); v=pow(H,-1,M)
        rx=(x5*M*u + (-1)*H*v)%L; ry=(y5*M*u + 0)%L
        assert (rx-1)%H==0 and (ry-5)%H==0 and (rx+1)%M==0 and ry%M==0
        assert (rx*rx-D*ry*ry-1)%L==0
        assert (rx+(2-c)*ry)%M==M-1
        # t^4 <= A-2 < M-1, and residue of 2^5 test is false
        t=int((A-2)**0.25)
        while (t+1)**4<=A-2: t+=1
        assert M-1>t and M-1!=32 or M<=33
        # specializations: (x5-rx)/L in Z[1/M], (-1-rx)/L in Z[1/H]
        X5,Y5=pell_pow(c,D,5,10**200)
        assert (X5-rx)%H==0 and (Y5-ry)%H==0 and (-1-rx)%M==0 and (0-ry)%M==0
        if M==4*A+1:
            n+=1
            if pow(2,H,M)==1:
                obstr+=1
                # every honest Pell point with y=5 mod H evaluates to 2^r=32 mod M
                for w in range(4):
                    r=5+H*w; x,y=pell_pow(c,D,r,M)
                    assert (x+(2-c)*y)%M==32
        else: gen+=1
print('canonical cases',n,'obstructed (2^H=1 mod M)',obstr,'noncanonical cases',gen,'ok')
