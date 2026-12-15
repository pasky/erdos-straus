# Independent check of (GT) at ordinary primes p≡1 (4): prime d<p, d≡3(4), prime t | (p+d)/4, -t square mod d.
import sys
N=int(sys.argv[1])
s=bytearray([1])*(N+1); s[0]=s[1]=0
for i in range(2,int(N**.5)+1):
    if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
spf=list(range(N+1))
for i in range(2,int(N**.5)+1):
    if spf[i]==i:
        for j in range(i*i,N+1,i):
            if spf[j]==j: spf[j]=i
def pf(n):
    r=set()
    while n>1: r.add(spf[n]); n//=spf[n]
    return r
d3=[d for d in range(3,N) if s[d] and d%4==3]
bad=[];maxd=0;pol=0
for p in range(5,N,4):
    if not s[p]: continue
    found=None
    for d in d3:
        if d>=p: break
        x=(p+d)//4
        for t in pf(x):
            if pow((-t)%d,(d-1)//2,d)==1:
                found=(d,t);break
        if found: break
    if not found: bad.append(p)
    else:
        maxd=max(maxd,found[0])
        # Pollack-route check: some d<p, d≡3(4), (d/p)=-1
    if not any(pow(d,(p-1)//2,p)==p-1 for d in d3 if d<p): pol+=1
print("N",N,"bad",bad[:10],len(bad),"max first d",maxd,"pollack failures",pol)
