"""R2 full range: distinctness promise modulo any subgroup contained in the
positive box; all positive p-free seed corrections permitted with legal multiplicity.
Surviving count tests are searched for explicit avoiding lists using signed DP.
"""
from itertools import combinations
from math import gcd,isqrt,prod
from random import Random
from sympy import primerange,factorint,totient
from sympy.external.ntheory import jacobi
from z83_jug_dyadic import prime


def groups(B,k):
    seen={frozenset({1})};queue=list(seen)
    while queue:
        H=queue.pop();yield H
        for a in B-H:
            h=a;V=set(H)
            while h not in H:
                C={s*h%k for s in H}
                if not C<=B:break
                V.update(C);h=h*a%k
            else:
                V=frozenset(V)
                if V not in seen:seen.add(V);queue.append(V)


def run():
    p=3153419441929;assert prime(p);X=3*p//4;ll=list(primerange(2,isqrt(X)+2));r=next(l for l in ll if jacobi(l,p)<0);assert r==41
    def maxbox(cap,i=0,e=64):
        ans=y=1
        for j in range(1,e+1):
            y*=ll[i]
            if y>cap:break
            ans=max(ans,(2*j+1)*maxbox(cap//y,i+1,j))
        return ans
    z=d=1
    for l in ll:
        if z*l>2*p:break
        z*=l;d*=l-1
    def weight(n):return (3**n-(-1)**n)//4+n*(n-1)//2
    bound=max(2*z*weight(n)*maxbox(X//r**n)//d for n in range(1,8));assert r**8>X
    print('p',p,'bound',bound,flush=True)
    x0=(p+3)//4;cnt=(bound+1)//4;rem=list(range(x0,x0+cnt));fs=[[] for _ in rem];phi=list(range(3,bound+1,4));stats=[0]*4;rng=Random(163)
    for l in ll:
        if l*l>x0+cnt:break
        for i in range(-x0%l,cnt,l):
            j=0
            while rem[i]%l==0:rem[i]//=l;j+=1
            fs[i].append((l,j))
    for i,y in enumerate(rem):
        if y>1:fs[i].append((y,1))
    for l in primerange(3,bound+1):
        for i in range(-3*pow(4,-1,l)%l,cnt,l):phi[i]=phi[i]//l*(l-1)
    for i,F in enumerate(fs):
        k=4*i+3;neg=[l%k for l,v in F if jacobi(l,p)<0];n=len(set(neg));pos=[(l,v) for l,v in F if jacobi(l,p)>0]
        if not n or phi[i]>2*weight(n)*prod(2*v+1 for l,v in pos):continue
        stats[0]+=1;assert dict(F)==factorint(x0+i) and phi[i]==totient(k)
        B={1}
        for l,v in pos:B={b*pow(l,j,k)%k for b in B for j in range(-v,v+1)}
        if phi[i]>2*weight(n)*len(B):continue
        stats[1]+=1;print('literal-size survivor',k,'distinct n',n,'B',len(B))
        need={-w%k for w in B};D=[w for w in range(1,k) if jacobi(w,k)<0]
        def miss(T):
            S={1}
            for a in T:
                S|={s*v%k for s in S for v in (a,pow(a,-1,k))}
                if S&need:return False
            return True
        if miss(neg):continue # actual box already misses using one per base here
        # neg list might repeat residues: using all is a safe upper bound on this shortcut.
        found=False
        for _ in range(80):
            T=rng.sample(D,n)
            if miss(T) and all(a*pow(b,-1,k)%k not in B for a,b in combinations(T,2)):
                found=True;break
        if found:continue
        stats[2]+=1;print('test subgroups at',k)
        for H in groups(B,k):
            rep=lambda w:min(w*h%k for h in H);m=len({rep(w) for w in neg});pool=[w for w in D if w not in need];rng.shuffle(pool)
            if not any(len({rep(w) for w in T})==m and miss(T) for T in combinations(pool,m)):
                print('FORCED',k,m,len(H),len(B),flush=True);stats[3]+=1;break
    print('size coarse/literal, detailed windows, actual forced windows',*stats)

if __name__=='__main__':run()
