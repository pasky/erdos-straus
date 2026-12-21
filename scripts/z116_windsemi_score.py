"""WINDSEMI §18: the one-index Hardy quadratic gap and positive exit."""
from collections import Counter
from itertools import combinations,product
from math import gcd

from z114_eisen_theta import syllables
from z116_windsemi_null import HARD,STAR
from z116_windsemi_parabolic import readings


def continuant(w):
    a,b=1,0
    for z in w:
        a,b=2*z*a-b,a
    return abs(a)


def small_checks():
    # For 5 syllables interpolate the exact quadratic in each excess separately.
    weights=((2,-3,1),(0,4,-2),(0,-1,1))
    for i,j in product(range(3),repeat=2):
        assert sum(t*j**r for r,t in enumerate(weights[i]))==2*(i==j)
    grid=list(product(range(3),repeat=5))
    for exceptional in range(5):
        val={}
        for point in grid:
            w=[(1-2*(l==exceptional))*(x+1) for l,x in enumerate(point)]
            a,b,c,d=1,0,0,1
            for l,z in enumerate(w):
                if l%2:
                    b+=2*z*a
                    d+=2*z*c
                else:
                    a-=2*z*b
                    c-=2*z*d
            y,j,v=c//2,sum(w[::2])-1,sum(w[1::2])
            assert c==continuant(w)
            E=4*y*(v-1)-a-d
            val[point]=(y+1)**2-2*j*(E+2*y-j)
        for l in range(5):
            def term(point):
                z=sum(weights[i][point[l]]*val[point[:l]+(i,)+point[l+1:]] for i in range(3))
                assert z%2==0
                return z//2
            val={point:term(point) for point in grid}
        assert min(val.values())>0
        print('five: positive syllable',exceptional+1,'minimum coefficient',min(val.values()))
    for n in (7,9):
        margins=[]
        for positions in combinations(range(n),(n-3)//2):
            w=[1-2*(l in positions) for l in range(n)]
            j,v=sum(w[::2])-1,sum(w[1::2])
            margins.append(continuant(w)//2-(8*v+4)*j)
            for k,z in enumerate(w):
                if z>0:
                    a=continuant(w[:k])*continuant(w[k+1:])
                    margins.append(a-(8*j if k%2 else 8*v+4))
        assert min(margins)>=0
        print(n,'sign test min margin',min(margins))


def core(y,p):
    # State depends only on p mod 4y. Recover E by normalizing the trace.
    n=p%(4*y)+4*y
    H,j,F=readings(n,y)
    if H!=-1 or j<=0:
        return None
    E,rem=divmod(4*y*F-n*n-1,n)
    assert rem==0
    word=list(syllables((n,-2*F,2*y,-n-E)))
    if word[0][0]=='b':
        word.pop(0)
    if word[-1][0]=='b':
        word.pop()
    w=tuple(-z for h,z in word)
    assert sum(1 if z>0 else -1 for z in w)==3
    assert sum(w[::2])==j+1 and continuant(w)==2*y
    top,bot=j*(E+2*y-j),(y+1)**2
    if len(w)>3:
        assert 2*top<bot
    else:
        u,v,t=w
        assert min(w)>0
        assert bot-top==16*v*v*u*t*(u-1)*(t-1)
    assert top==bot or 4*top<3*bot
    return w,top,bot


def decode(p,y,w):
    u,v,z=w
    t,rem=divmod(p+4*v*z-1,4*y)
    assert not rem and t>=1
    x=4*t*u*v-t-v
    assert 4*x*y==p*(4*u*v-1)+1
    if t*u%z==0 and u!=1:
        typ,N,e,k=2,t*y,4*v*z-1,z
    else:
        assert (z*(t+v))%u==0
        typ,N,e,k=1,x*y,4*u*v-1,u
    g=gcd(y,k)
    a,b=y//g,k//g
    c,D=(a+b)//e,N//(a*b)
    assert min(a,b,c,D)>0 and 4*D*a*b*c==(p*c+a+b if typ==2 else p*(a+b)+c)
    return typ,a,b,c,D


def atlas():
    counts=Counter()
    for y in range(2,201):
        for p in range(1,4*y,4):
            if gcd(p,y)>1:
                continue
            t=core(y,p)
            # a=1 either type, via all e | y+1.
            pays=any((y+1)%e==0 and ((p+e)%(4*y)==0 or (p*e+1)%(4*y)==0) for e in range(3,y+2,4))
            assert bool(t and t[1]==t[2])==pays
            if t:
                w,a,b=t
                counts['peak' if a==b else 'half' if 2*a>=b else 'below']+=1
    print('all unit classes 2<=y<=200',sorted(counts.items()))


if __name__=='__main__':
    small_checks()
    atlas()
    print('first peak and first half-only if any in scanned range: p y score numerator denominator then type a b c D')
    for p in dict.fromkeys(HARD+STAR+(66529,9,25,49,121,625,105,1105,4545)):
        assert p%8==1
        seen=set()
        for y in range(2,min(p,650) if p!=4545 else 300):
            if gcd(y,p)>1:
                continue
            row=core(y,p)
            if not row:
                continue
            w,top,bot=row
            if 2*top>=bot:
                out=decode(p,y,w)
                if (top==bot) not in seen:
                    print('hit',p,y,top,bot,*out)
                seen.add(top==bot)
                if p in (193,2521,66529) and top==bot:
                    assert out[0]==1
        if p in (9,25,49,121,625,105):
            assert not seen
            print('empty',p)
        else:
            assert True in seen
