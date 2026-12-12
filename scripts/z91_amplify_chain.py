"""Finite adversarial prime-input transport experiment. Run as module."""
from collections import defaultdict, deque, Counter
from functools import lru_cache
from math import gcd,isqrt
from fractions import Fraction
from .z91_amplify import prime

@lru_cache(maxsize=16384)
def divisors(n):
    ds=[1]
    for i in range(2,isqrt(n)+1):
        if i*i>n: break
        if n%i==0:
            powers=[]; u=1
            while n%i==0:
                n//=i;u*=i;powers.append(u)
            ds+= [a*b for b in powers for a in ds]
    if n>1: ds += [n*a for a in ds]
    return ds


def triples(q):
    for x in range(q//4+1,3*q//4+1):
        k=4*x-q; n=q*x
        for r in divisors(x*x):
            for d in (r,r*q):
                if d<=n and (d+n)%k==0:
                    y=(n+d)//k
                    if y>=x:
                        yield (x,y,(n+n*n//d)//k)


def solve(n,k,b,u,v):
    assert b%(u*v)==0 and (u+v)%k==0
    return tuple(sorted((n,(b//u)*((u+v)//k),(b//v)*((u+v)//k))))


def targets(q,t,ps,top):
    def ap(a,m):
        for r in range(a%m,top+1,m):
            if r in ps: yield r
    for i,x in enumerate(t):
        y,z=t[i-1],t[i-2]
        u,v=y//gcd(y,z),z//gcd(y,z)
        if v%q==0: u,v=v,u
        B=u*v
        for h in divisors(u+v):
            if h%2==0: continue
            for r in ap(-h,4*B):
                X=(r+h)//4
                yield r,solve(X,h,r*X,u,v),'X'
            for r in ap(-pow(h,-1,4*B),4*B):
                Y=(r*h+1)//4
                yield r,solve(r*Y,h,Y,u,v),'Y'
        if x%q==0:
            L=x//q; k=4*L-1
            if k%q==0: continue
            assert u%q==0 and gcd(q,k)==1
            for r in ap(q,k):
                yield r,solve(r*L,k,r*L,r*(u//q),v),'L'
            for r in ap(pow(q,-1,k),k):
                yield r,solve(r*L,k,r*L,u//q,r*v),'I'
        elif u%q==0:
            for h in divisors(4*x-q):
                for r in ap(-h,4*x):
                    X=(r+h)//4
                    yield r,solve(X,h,r*X,r*(u//q),v*(X//x)),'D'
                for r in ap(-pow(h,-1,4*x),4*x):
                    Y=(r*h+1)//4
                    yield r,solve(r*Y,h,Y,u//q,v*(Y//x)),'P'


def run(p,F):
    assert 5<=p<=5000 and p%4==1 and prime(p) and F(p)
    W={q:list(triples(q)) for q in range(3,p+1,2) if F(q) and prime(q)}
    for q in W:
        assert W[q]
        for t in W[q]: assert sum(Fraction(1,x) for x in t)==Fraction(4,q)
    ids={(q,t):i for i,(q,t) in enumerate((q,t) for q in W for t in W[q])}
    nodes=list(ids)
    outbound=[[] for _ in nodes]; rev=[[] for _ in nodes]
    for i,(q,t) in enumerate(nodes):
        if q==p: continue
        for r,tr,op in targets(q,t,W,p):
            j=ids[r,tr]
            if i!=j:
                outbound[i].append((j,op));rev[j].append(i)
    dist={ids[p,t]:0 for t in W[p]}; queue=deque(dist)
    while queue:
        j=queue.popleft()
        for i in rev[j]:
            if i not in dist: dist[i]=dist[j]+1;queue.append(i)
    full={q:max(dist.get(ids[q,t],10**9) for t in W[q]) for q in W if q<p}
    print('p',p,'nodes',len(ids),'reach',sorted(Counter(dist.values()).items()),'full',[(q,d) for q,d in full.items() if d<10**9][:24],flush=True)
    return W,nodes,ids,outbound,rev,dist

def hard(q): return q%840 in {1,121,169,289,361,529}


def paths():
    p=2521
    W,P,I,E,R,D=run(p,lambda q:q%24==1)
    for t in W[241]:
        i=I[241,t]
        assert not any((p-241)%(4*x)==0 or (p*241-1)%(4*x)==0 for x in t)
        chain=[(241,t)]
        while D[i]>0:
            j,op=next((j,z) for j,z in E[i] if D.get(j)==D[i]-1)
            chain.append((op,P[j][0],P[j][1]))
            i=j
        print(chain)


def avoidance():
    p=2521
    W,P,I,E,R,D=run(p,hard)
    H={(4*x-p)//gcd(4*x-p,p*x) for t in W[p] for x in t}
    forbidden={i for i,(q,t) in enumerate(P) if q==p or any((t[j]+t[j-1])//gcd(t[j],t[j-1])%h==0 for h in H for j in range(3))}
    queue=deque(forbidden)
    while queue:
        j=queue.popleft()
        for i in R[j]:
            if i not in forbidden: forbidden.add(i);queue.append(i)
    print('H',sorted(H),'closed',len(P)-len(forbidden))
    for q in W:
        if q<p:
            good=[t for t in W[q] if I[q,t] not in forbidden]
            print('adversary',q,len(good),good[0])


if __name__=='__main__':
    paths()
    avoidance()
