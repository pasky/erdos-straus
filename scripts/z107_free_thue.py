# z107 FREE: falsifier for the natural Thue/Minkowski map. lambda = sqrt(-q) mod p (q least prime nonresidue), Gauss-reduce
# the lattice {(x,y): x ≡ lambda*y (mod p)}; short vectors (x,y) give x^2+q y^2 = r p. Test whether some b in a small
# menu built from short vectors gives a level-q Type I certificate: m | 4qb^2+1, m ≡ -p (mod 4qb), m+p >= 4qb.
import sys
from z107_free_typeI import least_nonres, divisors
def isp(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
def sqrtmod(a,p):
    for x in range(p):
        if (x*x-a)%p==0: return x
def reduce(u,v):
    while True:
        if u[0]**2+u[1]**2>v[0]**2+v[1]**2: u,v=v,u
        n=u[0]**2+u[1]**2; t=round((u[0]*v[0]+u[1]*v[1])/n)
        if t==0: return u,v
        v=(v[0]-t*u[0],v[1]-t*u[1])
def certI(p,e,b):
    mod=4*e*b
    return any((m+p)%mod==0 and m+p>=mod for m in divisors(4*e*b*b+1))
def anyI(p,e,B):
    return [b for b in range(1,B+1) if certI(p,e,b)]
X=int(sys.argv[1]); M={1,121,169,289,361,529}; tot=hit=lev=0
for p in range(3,X+1):
    if p%840 in M and isp(p):
        q=least_nonres(p); lam=sqrtmod(-q%p,p)
        if lam is None:  # (-q/p)=(q/p)=-1 for p≡1 (4): no Thue lattice for the least nonresidue field (note §4.2)
            # menu test is therefore not run; the independent level-q search IS run (audit R2 fix)
            tot+=1; nolat=globals().get('nolat',0)+1; globals()['nolat']=nolat
            lev+=bool(anyI(p,q,(p+1)//(2*q))); continue   # complete: b<=t orientation gives 4qbd<=2p+2
        u,v=reduce((p,0),(lam,1))
        menu={abs(c) for w in (u,v) for c in w}|{abs(u[0]+v[0]),abs(u[1]+v[1]),abs(u[0]-v[0]),abs(u[1]-v[1])}
        menu.discard(0)
        ok=[b for b in menu if certI(p,q,b)]
        bs=anyI(p,q,p//(4*q)+1)
        tot+=1; hit+=bool(ok); lev+=bool(bs)
print("hard primes",tot,"no sqrt(-q) lattice",globals().get("nolat",0),"Thue-menu level-q hits (menu run only where a root exists)",hit,"level q nonempty (all b <= (p+1)/(2q))",lev)
