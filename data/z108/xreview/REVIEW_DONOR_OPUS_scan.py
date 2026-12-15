from math import gcd, isqrt
def divs(n):
    s=[]
    for d in range(1,isqrt(n)+1):
        if n%d==0: s+=[d,n//d]
    return sorted(set(s))
def isp(n): return n>1 and all(n%d for d in range(2,isqrt(n)+1))
def edges(p):
    E=[]
    for m in divs((p+1)//2):
        if m%2==0: continue
        k=2*m+1; V=1+(p+1)//(2*m)
        if V%4!=2: continue
        for h in divs(p-V):
            if h<=1 or h%4!=3: continue
            C=(h+1)//4
            for B in divs(gcd(C,V//2)):
                if B%2==0: continue
                for b in divs(V//(2*B)):
                    if b%2 and (2*m*B+b)%k==0:
                        L=(2*m*B+b)//k
                        if (V*L+B)%h==0: E.append((m,h,B,b,L))
    return E
q=7561; print('primes', isp(q),isp(q-2),isp(2*q-1), (2*q-1)%840)
print('edges at 15121:', edges(15121))
import itertools
hard=[p for p in range(3,200000) if p%840 in (1,121,169,289,361,529) and isp(p)]
noedge=[p for p in hard if not edges(p)]
print(len(hard),'hard primes <2e5; with no §1 edge at all:',len(noedge), noedge[:20])
from collections import defaultdict
def crit(p):
    E=edges(p); hits=[]
    grp=defaultdict(list)
    for m,h,B,b,L in E: grp[m,h,B].append(L)
    for (m,h,B),Ls in grp.items():
        C=(h+1)//4; S=C//B
        for e in divs(S):
            adj=defaultdict(set)
            for L in Ls:
                if L%e: continue
                R=L//e
                for x in divs(R): adj[x].add(R//x); adj[R//x].add(x)
            # bipartite check of component of 1
            col={1:0}; st=[1]; odd=False
            while st:
                u=st.pop()
                for v in adj[u]:
                    if v not in col: col[v]=1-col[u]; st.append(v)
                    elif col[v]==col[u]: odd=True
            if odd: hits.append((m,h,B,e))
    return E,hits
for p in [p for p in hard if p not in noedge]:
    E,hits=crit(p); print(p,len(E),'edges; constant-e odd walk:',hits[:3])
