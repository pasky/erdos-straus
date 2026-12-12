"""Small exact projection tests; masks indicate *opposite* residues on prime-power blocks."""
from itertools import combinations
from math import gcd, prod
from collections import Counter
from sympy import divisors, factorint, primerange, jacobi_symbol


def moments(a):
    m = a.copy()
    b = 1
    while b < len(m):
        for i in range(len(m)):
            if not (i & b):
                m[i] += m[i+b]
        b *= 2
    return m


def recover(m, t):
    # Only coordinates of order <= t are accessed. Input is a list of integer moments.
    if m[0]==0 or len(m)==1:
        return [m[0]]+[0]*(len(m)-1)
    assert t>0 and m[0]<2**t
    n = len(m)//2
    one = m[n] <= m[0]//2
    sub = [(m[n+i] if one else m[i]-m[n+i]) if i.bit_count()<t else None for i in range(n)]
    small = recover(sub,t-1)
    w = moments(small)
    large = recover([m[i]-w[i] if i.bit_count()<=t else None for i in range(n)],t)
    return large+small if one else small+large


def independent(masks, t, n):
    # True if the full point can be separated by a degree <= t polynomial over F2.
    bits = [i for i in range(1<<n) if i.bit_count()<=t]
    basis = {}
    for mask in masks:
        col = sum(1<<j for j,b in enumerate(bits) if (b&mask)==b)
        while col:
            k=col.bit_length()
            if k not in basis:
                basis[k] = col
                break
            col ^= basis[k]
    full = (1<<len(bits))-1
    while full:
        k=full.bit_length()
        if k not in basis:
            return True
        full ^= basis[k]
    return False


def row(p,k):
    n = (p+k)//4
    blocks = [int(l**a) for l,a in factorint(k).items()]
    ds = list(map(int,divisors(n)))
    width = len(blocks)
    hist = [0]*(1<<width)
    tagged = [0]*(1<<width)
    signs = {a:int(jacobi_symbol(a,p)) for a in ds}
    for a,b in combinations(ds,2):
        mask = sum(1<<i for i,d in enumerate(blocks) if (a+b)%d==0)
        hist[mask]+=1
        if signs[a]!=signs[b]:
            same = sum(1<<i for i,d in enumerate(blocks) if (a-b)%d==0)
            tagged[same]+=1
            tagged[mask]-=1
    assert tagged[-1] == -hist[-1]
    mt = moments(tagged)
    m = moments(hist)
    assert m[-1] == sum((a+b)%k==0 for a,b in combinations(ds,2))
    # Compute marginal moments independently from projected frequencies.
    for mask,num in enumerate(m):
        d=prod(b for i,b in enumerate(blocks) if mask>>i & 1)
        if d==1:
            continue
        counts=Counter(a%d for a in ds)
        assert num*2==sum(v*counts[-x%d] for x,v in counts.items())
        plus=Counter(a%d for a in ds if signs[a]==1)
        minus=Counter(a%d for a in ds if signs[a]==-1)
        assert mt[mask]==sum(v*(minus[x]-minus[-x%d]) for x,v in plus.items())
    t = m[0].bit_length()
    data = [v if i.bit_count()<=t else None for i,v in enumerate(m)]
    assert recover(data,t)==hist
    z = min((i.bit_count() for i,v in enumerate(m) if not v), default=-1)
    active = [i for i,v in enumerate(hist) if v]
    sep = next((j for j in range(width+1) if independent(active,j,width)), -1)
    assert (sep==-1)==(z==-1)==(m[-1]>0)
    if sep!=-1:
        assert sep <= (len(active)+1).bit_length()-1
    if m[-1]:
        # Degree-two tests at order-one anchors etc.; minimize the anchor size.
        tests = []
        for anchor in range(1<<width):
            gap = (width-anchor.bit_count()-1)*m[anchor]
            extra = [i for i in range(width) if not (anchor>>i & 1)]
            gap -= sum(m[anchor | (1<<i)] for i in extra)
            if gap<0:
                assert -gap<=m[-1]
                tests.append((anchor.bit_count(),prod(blocks[i] for i in range(width) if anchor>>i & 1),gap))
        print('negative diagonal', p,k,min(tests))
    return (len(ds), len(active), t, z, sep, m[-1], int(jacobi_symbol(p,k)))


def panel(p,ks):
    rows=[(k,row(p,k)) for k in ks if k<p and gcd(p,k)==1 and k%4==3]
    print('panel', p, 'eligible',len(rows),'forced',sum(v[-1]==-1 for k,v in rows),
          'cheap',sum(v[2]<len(factorint(k)) for k,v in rows),
          'z/sep',sorted(Counter(v[3:5] for k,v in rows).items()))
    examples = [(k,v) for k,v in rows if v[3]>v[4]]
    if examples:
        print('multi',min(examples,key=lambda t:t[0]),max(examples,key=lambda t:t[1][3]-t[1][4]))
    for k,v in rows:
        if v[5]:
            print('hit',k,v)


if __name__=='__main__':
    base=prod([3,5,7,11,13,17,19])
    ks=[base*q for q in primerange(23,320) if q%4==3]
    short=[prod(x) for x in combinations([3,5,7,11,13,17,19,23,29,31],4)]
    for p in (3153419441929,3153426572521,280636280569):
        panel(p,ks)
    for p in (8813281,11119687681,3153419441929,3153426572521):
        panel(p,short)
