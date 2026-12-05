"""Complete positive-stabilizer budget search at the hard prime, for x-only marks.
Reject large k using only the actual smallest negative prime, a highly-composite
DFS and the minimum totient ratio through 2p. Account even for arbitrary odd
mixed quotients using NECESSARY invariant-factor lower bound before filtering.
"""
from math import isqrt,prod
from sympy import factorint, primerange, totient
from sympy.external.ntheory import jacobi
from z83_jug_dyadic import prime


def run(p):
    assert prime(p);X=3*p//4
    ps=list(primerange(2,2*isqrt(X)+10));l0=next(l for l in ps if jacobi(l,p)<0)
    ratio_num=ratio_den=z=1
    for l in ps:
        if z*l>2*p:break
        z*=l;ratio_num*=l;ratio_den*=l-1
    def maxtau(N):
        def visit(i,e,L):
            v=y=1
            for j in range(1,e+1):
                y*=ps[i]
                if y>L:break
                v=max(v,(2*j+1)*visit(i+1,j,L//y))
            return v
        return visit(0,N.bit_length(),N)
    n=1
    while l0**n<=X:n+=1
    # Strictly upward-rounded square root (integral, no floating upper bounds).
    bound=max(2*ratio_num*maxtau(X//l0**j)*(isqrt(3**(j-1))+1)//ratio_den for j in range(1,n))
    print('p',p,'least NR',l0,'X',X,'max n',n-1,'k ceiling',bound,flush=True)
    count=(bound+1)//4;x0=(p+3)//4;rem=list(range(x0,x0+count));facts=[[] for _ in rem];phi=list(range(3,bound+1,4))
    for l in ps:
        if l*l>x0+count:break
        for i in range(-x0%l,count,l):
            b=0
            while rem[i]%l==0:rem[i]//=l;b+=1
            if b:facts[i].append((l,b))
    for i,r in enumerate(rem):
        if r>1:facts[i].append((r,1))
    for l in primerange(3,bound+1):
        for i in range(-3*pow(4,-1,l)%l,count,l):phi[i]=phi[i]//l*(l-1)
    possible=passes=0;least=0
    for i,axes in enumerate(facts):
        k=4*i+3;neg=sum(b for l,b in axes if jacobi(l,p)==-1);pos=[(l,b) for l,b in axes if jacobi(l,p)==1]
        if not neg or phi[i]**2>4*prod(2*b+1 for l,b in pos)**2*3**(neg-1):continue
        assert dict(axes)==factorint(x0+i) and phi[i]==totient(k)
        possible+=1;B={1}
        for l,b in pos:B={c*pow(l,j,k)%k for c in B for j in range(-b,b+1)}
        print('size survivor',k,'n',neg,'positive box',len(B),'axes',axes)
        # A paid subgroup need not stabilize B. Generate ALL subgroups contained
        # in B by adjoining one element at a time; missing an intermediate group
        # cannot lose a contained overgroup. Repeated-letter test only necessary.
        start=frozenset({1});seen={start};queue=[start]
        while queue:
            H=queue.pop();m=phi[i]//(2*len(H));assert m*2*len(H)==phi[i]
            if m%2 and m*m<=3**(neg-1) and not any(all((-pow(u,j,k))%k not in H for j in range(1,neg+1,2)) for u in range(1,k) if jacobi(u,k)==-1):
                passes+=1
                if not least:least=k
                print('survives necessary tests',k,'n',neg,'m',m,'H',len(H),flush=True);break
            for u in B-H:
                C=set(H);w=u
                while w not in H:
                    coset={w*h%k for h in H}
                    if not coset<=B:break
                    C|=coset;w=w*u%k
                else:
                    V=frozenset(C)
                    if V not in seen:seen.add(V);queue.append(V)
    print('initial-size survivors',possible,'final survivors',passes,'first',least)


if __name__=='__main__':run(3153419441929)
