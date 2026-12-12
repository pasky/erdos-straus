"""Symmetric residues and double carries. See notes/z89/OBSTRUCT.md §§9ff."""
from scripts.z89_obstruct_lift import *


def row(p,R):
    E = pow(4*R,-1,p)
    H = (4*R*E-1)//p
    m,n = p//(4*R)+1,p//(4*E)+1
    k,l = 4*m*R-p,4*n*E-p
    c,d = m*H-E,n*H-R
    W = (4*c*d-1)//H
    assert 4*R*c==k*H-1 and 4*E*d==l*H-1 and 4*c*d==W*H+1
    assert p*W==k*l-4*m*n and k+W==4*n*c and l+W==4*m*d
    assert 0<k<4*R and 0<l<4*E and 0<c<H and 0<d<H
    return R,E,H,m,n,k,l,c,d,W


def seeds(p):
    q,v,*_=lift(p)
    r,s=(p+q)//4, (p+(p+4*v)//q)//4
    for i in ds(r):
        for j in ds(s):
            for u in ds(v):
                if pow(i*j*u,(p-1)//2,p)==p-1:
                    yield i*j*pow(u,-1,p)%p


def exit3(p,z):
    R,E,H=z[:3]
    for X in (R,E):
        hit=x_exit(p,X)
        if hit:
            return hit
    hit=test(p,H,p*R*E,(R,E))
    if hit:
        return 'Y',H,hit


def audit(p,z):
    R,E,H,m,n,k,l,c,d,W=z
    neg=lambda D: pow(D,(p-1)//2,p)==p-1
    targets=set()
    for K in (k,l):
        for Z in ds((K+1)//4):
            if neg(Z):
                targets.add(Z)
        for Z in ds((p+K)//4):
            if not neg(Z):
                continue
            targets.add(Z)
            b=(-pow(4*Z,-1,K))%K
            Zrow=row(p,Z)
            assert Zrow[-1] <= 4*b*(K//(4*b)+1)-K
            assert (Zrow[5]==K)==(Zrow[-1]==4*b*(K//(4*b)+1)-K)
    for i in ds(R):
        for j in ds(E):
            Z=i*j
            if not neg(Z):
                continue
            B=R*E//Z
            targets.add(Z%p)
            raw=(4*((-B)%H)*((-Z)%H)-1)//H
            cost=row(p,Z%p)[-1]
            assert cost<=raw and (cost==raw)==(max(Z,B)<p)
    return targets


if __name__=='__main__':
    for p,R,Z in ((1724209,143686,23989),(2094481,535798,71),(4617649,1154417,305)):
        assert R in set(seeds(p))
        z=row(p,R)
        _,E,H,m,n,k,l,c,d,W=z
        assert E%Z==0 and pow(Z,(p-1)//2,p)==p-1
        y=row(p,Z)
        assert y[-1]==1<W and y[5]==l%(4*Z) and y[2]==H%(4*Z)
        F=R*E//Z
        print('drop',p,z,y,'raw',(4*((-F)%H)*((-Z)%H)-1)//H,exit3(p,y))
        ss=set(seeds(p))
        for r in ss:
            h=row(p,r)
            assert not exit3(p,h)
            t=audit(p,h)
            if (p,r)==(2094481,523631):
                assert t==set(h[:2]) and pow(h[-1],(p-1)//2,p)==p-1
                dest=row(p,h[-1])
                print('isolated',p,h,'via W',dest,exit3(p,dest))
        print('oriented seeds checked',len(ss))
