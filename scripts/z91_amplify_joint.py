"""Look for a finite instance requiring a joint change of cost."""
from .z91_amplify_chain import run,divisors,gcd,deque,Fraction,defaultdict


def check(reduced=False):
    p,lo,m=2521,840,4
    W,P,I,E,R,D=run(p,lambda q:q>=lo and q%m==1)
    goal=defaultdict(dict)
    for i in D:
        q,t=P[i]
        for j,x in enumerate(t):
            h=(4*x-q)//(gcd(4*x-q,q*x) if reduced else gcd(q,x))
            a=Fraction(t[j-1],t[j-2]);goal[h][a]=goal[h][1/a]=i

    def collect(roots):
        S=set(roots);front=deque(S)
        while front:
            j=front.popleft()
            for i,_ in E[j]:
                if i not in S: S.add(i);front.append(i)
        V=defaultdict(dict)
        for n in sorted(S):
            r,y=P[n]
            for j in range(3):
                a=Fraction(y[j-1],y[j-2])
                for h in divisors(a.numerator+a.denominator):
                    if h not in goal:continue
                    V[h][a]=V[h][1/a]=n
                    x=y[j]
                    if (4*x-r)%h==0 and r%h and gcd(r,h)==1:
                        step=Fraction(4*x,r)
                        for b in (a*step,a/step):V[h][b]=V[h][1/b]=n
        return V

    def join(V):
        for h,G in V.items():
            if len(G)>200: raise ValueError('large pool')
            T=goal[h]
            for a in G:
                if a in T:return (h,[(a,P[G[a]])],P[T[a]])
            for a in G:
                for b in G:
                    w=a*b
                    if len(G)<len(T):
                        c=next((v for v in G if w*v in T),None)
                    else:
                        c=next((v/w for v in T if v/w in G),None)
                    if c is not None:return (h,[(v,P[G[v]]) for v in (a,b,c)],P[T[w*c]])
        return None

    seeds=[]
    for q in (953,1013):
        live=[I[q,t] for t in W[q] if I[q,t] not in D]
        keep=[]
        for i in live:
            if not join(collect([i])):keep.append(i)
        if reduced:
            print('fully reduced',q,[P[i] for i in keep]);continue
        assert len(keep)==1
        print('input',q,'total',len(W[q]),'outside',len(live),'last',P[keep[0]])
        seeds.extend(keep)
    if reduced:return
    hit=join(collect(seeds))
    assert hit
    h,legs,end=hit
    print('joint',h,legs,end)
    z=Fraction(1)
    for v,node in legs:
        z*=v
        assert (v.numerator+v.denominator)%h==0
        for root in seeds:
            path={root:[]};Q=deque([root])
            while Q:
                i=Q.popleft()
                for j,op in E[i]:
                    if j not in path:
                        path[j]=path[i]+[(op,P[j])];Q.append(j)
            if I[node] in path:print(v,'from',P[root],path[I[node]])
    print('product',z)
    i=I[end]
    while D[i]>0:
        i,op=next((j,z) for j,z in E[i] if D.get(j)==D[i]-1)
        print(op,P[i])


if __name__=='__main__':
    check()
    check(True)
