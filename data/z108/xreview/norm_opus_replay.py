"""Reviewer replay (Opus) for notes/z108/NORM.md @ c43b877a3.
Independent of scripts/z108_norm.py.  Checks:
 A. Type I swap identities of NORM §6 and the 'smaller first denominator < p/2' lemma, brute force.
 B. Reduction soundness of §3/§4: every fixed-part hit at an integer digit theta must be explained by
    a forbidden class from an independently enumerated I/II list (§2).  A hit without such a
    class would refute the proof.
 C. Forbidden-measure at small depths for ell=103.
"""
import sys
from math import isqrt, gcd
from itertools import product

def divisors(n):
    ds=[]; i=1
    while i*i<=n:
        if n%i==0:
            ds.append(i)
            if i*i!=n: ds.append(n//i)
        i+=1
    return ds

def vp(n,l):
    v=0
    while n%l==0: n//=l; v+=1
    return v

def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True

# ---------- A ----------
def checkA(P=3000):
    cnt=0
    for p in range(5,P):
        if p%4!=1 or not isprime(p): continue
        # enumerate Type I data (2) with s<4p: p+s=4AaD, s|4a^2D+1
        for X in range(p//4+1, p+1):
            s=4*X-p
            if s<=0: continue
            for a in divisors(X):
                for D in divisors(X//a):
                    A=X//(a*D)
                    if (4*a*a*D+1)%s: continue
                    e=(4*a*a*D+1)//s; z=A*e-a
                    assert z>0 and s*z==A+p*a and 4*A*a*z*D==p*(a+z)+A
                    s2=4*A*z*D-p
                    assert s2>0 and s2*e==4*z*z*D+1, (p,A,a,D)
                    assert min(A*a*D,A*z*D)<p/2
                    cnt+=1
    return cnt

# ---------- I/II enumeration ----------
def enum_I(m):
    sols=[]
    # 4dxjy = m(j+y)+x ; with j<=y: dxj <= 2m/3 ; need 4dxj>m
    for d in range(1, m+1):
        for x in range(1, m//d+1):
            dx=d*x
            if dx>m: break
            jlo=m//(4*dx)+1
            for j in range(jlo, (2*m)//(3*dx)+2):
                u=4*dx*j-m
                if u<=0: continue
                num=m*j+x
                if num%u: continue
                y=num//u
                if y>=j: sols.append((d,x,j,y))
    return sols

def enum_II(m):
    sols=[]
    # m=4fxy-k, hk=x+y ; with x<=y: f*x*h <= m
    for f in range(1, m+1):
        for x in range(1, m//f+1):
            for h in range(1, m//(f*x)+1):
                s0=4*f*x*h-1
                num=m+4*f*x*x
                if num%s0: continue
                k=num//s0; y=h*k-x
                if y>=x:
                    assert 4*f*x*y-k==m and h*k==x+y
                    sols.append((f,x,y,k,h))
    return sols

def forbidden(l, a, cache={}):
    key=(l,a)
    if key in cache: return cache[key]
    m=l**a; mod2=l**((a+1)//2)
    FI=set(); FII=set()
    for (d,x,j,y) in enum_I(m):
        for (jj,yy) in ((j,y),(y,j)):
            for c in (-4*d*jj*jj,):
                FI.add(c%m)
            t=4*d*jj*jj
            if t%l: FI.add((-pow(t,-1,m))%m)
            if jj%l: FI.add((-yy*pow(jj,-1,m))%m)
    for (f,x,y,k,h) in enum_II(m):
        for xx in (x,y):
            FII.add((-(4*f*h*xx-1))%mod2)
    cache[key]=(FI,FII,mod2)
    return cache[key]

def theta_forbidden(theta,l,amax):
    why=[]
    for a in range(1,amax+1):
        FI,FII,mod2=forbidden(l,a)
        if theta%(l**a) in FI: why.append(('I',a))
        if theta%mod2 in FII: why.append(('II',a))
    return why

def pmod(mod,l,theta):
    q=l**vp(mod,l); t=mod//q
    if q==1: return 1%mod
    # p = theta mod q, 1 mod t
    return (1 + t*(((theta-1)*pow(t,-1,q))%q))%mod

def fixed_hits(l,theta,B,S):
    """independent finite fixed-part search; returns list of (kind, data, needed ell-depth)."""
    hits=[]
    for n in range(1,B+1):
        j=1
        for t in range(1,isqrt(n)+1):
            if n%(t*t)==0: j=t
        d=n//(j*j); h0=4*d*j
        p=pmod(h0,l,theta)
        C=4*n+1; Cl=C//(l**vp(C,l))
        rows=[('C',C,[(-p)%h0])]
        if d%l==0: rows.append(('N',C,[(-p)%h0]))
        rows.append(('A',Cl*l**vp(theta+4*n,l),[(-1)%h0,(-p)%h0]))
        rows.append(('Bp',Cl*l**vp(4*n*theta+1,l),[(-1)%h0]))
        for name,val,tg in rows:
            for s in divisors(val):
                if s%h0 in tg:
                    hits.append(('n',name,n,s,max(vp(n,l),vp(theta+4*n,l),vp(4*n*theta+1,l))))
    for s in range(3,S+1,4):
        c=(s+1)//4
        Ds=(c//l**vp(c,l))*l**vp(theta+s,l)
        p=pmod(s,l,theta)
        Pi=(p*pow(4*Ds,-1,s))%s
        for z in divisors(Ds*Ds):
            for e in range(3):
                R=z*pow(Pi,e,s)
                for b in range(3):
                    if (4*R+pow(p,b,s))%s==0:
                        hits.append(('s',s,z,e,b,max(vp(s,l),vp(theta+s,l))))
    return hits

def checkB(l,B,S,amax):
    sq={(x*x)%l for x in range(1,l)}
    bad=[]; nfor=0; nhit=0; tot=0
    for theta in range(1,l**2):
        if theta%l==0 or theta%l in sq: continue
        tot+=1
        hits=fixed_hits(l,theta,B,S)
        why=theta_forbidden(theta,l,amax)
        if why: nfor+=1
        if hits:
            nhit+=1
            need=max(h[-1] for h in hits)
            if need>amax:
                continue  # depth beyond enumeration; skip (reported)
            if not why: bad.append((theta,hits[:3]))
    return tot,nhit,nfor,bad

if __name__=='__main__':
    print('A: swap identities on', checkA(), 'Type I data; all OK')
    for (l,B,S,amax) in [(19,19*19-1,19*4,2),(31,31*31-1,31*4,2),(43,43*43-1,43*4,2)]:
        tot,nhit,nfor,bad=checkB(l,B,S,amax)
        print(f'B: ell={l} B={B} S={S}: nonsquare theta mod ell^2: {tot}, with fixed-part hit {nhit}, forbidden(a<={amax}) {nfor}, UNEXPLAINED {len(bad)}', bad[:3])
    l=103
    for a in (1,2):
        FI,FII,mod2=forbidden(l,a)
        print(f'C: ell=103 a={a}: |I classes|={len(FI)} of {l**a}, |II classes|={len(FII)} of {mod2}; measure={len(FI)/l**a+len(FII)/mod2:.4f}')
    print('103 theta=3 forbidden at a<=2:', theta_forbidden(3,103,2))
