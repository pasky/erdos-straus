"""Join to the sibling's *pinned* zero census, never infer emptiness from a cap.
Exhaust the contractible I_q words on that list by their 4*q*g^2 denominator.
"""
from collections import Counter
from math import isqrt
from pathlib import Path
from hashlib import sha256
from z83_jug_dyadic import divisors
from z84_word_sign_check import at_outer,negative,check_es
from sympy import primerange

CENSUS='8054f790d027deaa7ae5d430df8dadecef2110f44057da6f9cd35581abc09099'

def middle(p,m):
    n=m*p+1
    for a in divisors(n):
        b=n//a
        if min(a,b)<2*m-1 or a%m!=m-1:continue
        r=(a+1)//m;t=(b+1)//m
        if negative(m,r,t):
            check_es(p,m,r,t);return m,r,t


def leastneg(p):return next(l for l in primerange(2,p) if pow(l,(p-1)//2,p)==p-1)

def Iword(p,q):
    for g in range(1,isqrt((p-1)//(4*q))+1):
        a=4*q*g*g;r=(-p)%a
        if r<2 or (a+1)%r or (p+r)%a:continue
        m=(a+1)//r;t=(p+r)//a
        if min(m,t)<2:continue
        assert m*r*t==p+r+t and negative(m,r,t)
        check_es(p,m,r,t);return (m,r,t)

def IIword(p):
    # only intended for the short independent tuple examples
    for g in range(1,isqrt(p//4)+1):
        if m:=middle(p,4*g*g):return m
        if w:=at_outer(p,4*g*g):return w[0]


def main():
    raw=Path('data/z84/word_sign/geom_union_input.txt').read_bytes()
    assert sha256(raw).hexdigest()==CENSUS
    linefile=raw.decode('ascii')
    rows=[(int(w[1]),int(w[2][2:]),int(w[3][4:]),int(w[4][4:])) for w in map(str.split,linefile.splitlines()) if w and w[0]=='Z1']
    assert len(rows)==231 and sum(r[2] for r in rows)==26
    rows.append((11119687681,13,1,1))
    c=Counter(); M=[2,3,4,6,8,12,24]; best=[]
    for p,q,inM,ihit in rows:
        assert leastneg(p)==q
        iw=Iword(p,q);ow=at_outer(p,q);mw=middle(p,q)
        known=any(middle(p,m) for m in M)
        old11_23=any(at_outer(p,l) for l in (11,23)) or middle(p,11)
        # independent re-evaluation of the middle and outer small-level guards
        for label,hit in [('I-face',iw),('q-letter',ow or mw),('small',known),('joined',iw or ow or mw or known or old11_23)]:
            if not hit:c['all' if p<=10**9 else 'extra',label]+=1
            if inM and not hit:c['M',label]+=1
        assert not iw or ihit
        adaptive=None
        for l in primerange(2,601):
            if pow(l,(p-1)//2,p)!=p-1:continue
            if t:=at_outer(p,l): adaptive=(l,t[0]);break
        if inM:print('M',p,q,'Iword',iw,'qletters',next(iter(ow),mw),'small',int(known),'11/23',int(bool(old11_23)),'adaptive',adaptive)
        best.append((adaptive[0] if adaptive else 0,p,inM))
    print('miss counts among II1 misses (M includes the extra prime)',sorted(c.items()))
    for sub in (best,[row for row in best if row[2]]):
        print('adaptive outer only: misses; max least, p, M; count', [p for l,p,_ in sub if not l],max(sub),len(sub))
    # Only small input square and restricted-zero checks; bounded private-letter
    # search never certifies global failure. The distinct-residue test uses
    # just the private factors and p, not necessarily every divisor of px.
    from z83_jug_dyadic import factors
    from z84_word_sign_private import box
    star=[int(s) for s in Path('data/z58/screens/star_prime_zeros.txt').read_text().splitlines() if s and s[0].isdigit()]
    for p in [25,49,121,169,289,361,529,105,1465,3865,4545,10305,12145,39361,67425,11,17,131,241,1590284203561,6955940568721,17401609]+star+[2521,3361,21841,76441,113035442521,183783601,2238327841,4367159449,3153419441929,3189177846574333650961,87481,944329,1915201,5410441,4071162211201,152790772681]:
        from sympy import jacobi_symbol,totient
        w=pc=both=None
        for l in primerange(11,101):
            k=l*((3*l)%8)
            if p%8!=1 or k>p or jacobi_symbol(k,p)!=-1:continue
            x=(p+k)//4;ls=[b for b,e in factors(x).items() if b>4*k and e==1]
            B=box(k,ls);seen={a%k for a in B};seen|={p*a%k for a in seen}
            c=(2*len(seen)>totient(k)); D=next((d for a,d in B.items() if a%k==k-1 and a%4==1),None)
            if c and pc is None:pc=k
            if D:
                m=(D+1)//k;t=(p+k)//D
                assert m%4==2 and t%8==4 and m*k*t==p+k+t
                check_es(p,m,k,t)
                if w is None:w=k
                if c and both is None:both=k
        print('private <=100 (q), first k for slot/PC/both',p,w,pc,both)
    # The published sample point, prime versus word conversion.
    for p in (13,3361,7681):print('direct faces',p,IIword(p),Iword(p,leastneg(p)))

if __name__=='__main__':main()
