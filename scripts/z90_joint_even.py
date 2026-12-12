"""Direct J orbits versus saturation and phase counts, including even Q."""
from collections import Counter
from math import gcd
from z90_joint_reflect import pairs, compare, triples, divisors, factorint


def theory(p,x,y):
    Q=4*x*y-p*(x+y)
    t=(Q & -Q).bit_length()-1
    S=1<<(t//2)
    R=Q>>t
    a=Counter()
    for g in divisors(gcd(x,y)):
        if g%S or Q%(g*g): continue
        D=Q//(g*g)
        X=x//g
        if D%2==0 and X%2: continue
        q=D//gcd(2,D)
        assert q>1
        if not all(pow(-2*(4*x-p),(l-1)//2,l)==1 for l in factorint(q)):continue
        cnt=2**(len(factorint(q))-1)
        a[(g,0 if not X%q else 1)]+=cnt
    return S,R,a


def test(p,x,y,show=False):
    Q=4*x*y-p*(x+y)
    S,R,a=theory(p,x,y)
    expected=Counter()
    classes=Counter()
    for u,v,r in pairs(p,x,y):
        if any((i-j)%2 for i,j in zip(u,v)):continue
        w=[(i-j)//2 for i,j in zip(u,v)]
        g=gcd(*(i*j-u[(l+1)%3]*w[l] for l,(i,j) in enumerate(zip(u,w[1:]+w[:1]))))
        signs=[]
        for b in range(R):
            c=tuple(-y*i-x*j+S*b*k for i,j,k in zip(u,v,r))
            if all((t-Q*i)%(2*Q)==0 for t,i in zip(c,u)):
                signs.append(b)
                expected[min(b,R-b)]+=1
        if signs:
            assert len(signs)==g//S and g%S==0
            classes[(g,int(0 not in signs))]+=1
    assert classes==Counter({k:16*v for k,v in a.items()}),(p,x,y,Q,classes,a)
    for b in range(R//2+1):
        s=compare(p,x,y,S*b)
        assert expected[b]==16*(s[2] if s else 0)
    assert sum(expected.values())%32==16*(sum(a.values())%2)
    if show: print('p,x,y,Q,S,R',p,x,y,Q,S,R,dict(a),sorted(k for k in expected if expected[k]%32))
    return bool(classes)


if __name__=='__main__':
    for p in (73,97,193,241):
        for x,y,z in triples(p,4):
            if y%p and not ((x+y)%2):
                Q=4*x*y-p*(x+y)
                if Q<=600: test(p,x,y,True)
    for p in (73,97):
        tests=hits=0
        for x in range(p//4+1, 3*p//4+1, 1):
            for y in range(x+1,12*p):
                Q=4*x*y-p*(x+y)
                if 0<Q<160 and y%p and x%2==y%2==0:
                    hits+=test(p,x,y)
                    tests+=1
        print('grid',p,tests,hits)
