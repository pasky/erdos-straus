"""Enumerate non-1 residue multisets avoiding the correct negative packet.
Subproducts, not magnitude constraints; separate arithmetic replay in check.py.
"""
from collections import Counter


def cores(q, B, cap):
    # Extend only target-avoiding supports (hereditary). Enumerate nondecreasing
    # letters (with multiplicity). A negative total is required at output only.
    bad={-pow(b,-1,q)%q for b in B}
    def walk(word,lo,R,total):
        if pow(total,(q-1)//2,q)==q-1: yield (total, word)
        if len(word)==cap:return
        for x in range(lo,q):
            X={x*r%q for r in R}
            if X.isdisjoint(bad):yield from walk(word+(x,),x,R|X,total*x%q)
    yield from walk((),2,{1},1)


def main():
    for q,B in [(11,[1,3,4]),(23,[1,2,3,4,6,8,12])]:
        rows=list(cores(q,B,q-1-2*len(B)-1))
        print('q B',q,B,'#cores',len(rows))
        for p in sorted({i for i,w in rows}):
            ws=[w for i,w in rows if i==p]
            print('pmod',p,'counts',sorted(Counter(map(len,ws)).items()),'longest',max(ws,key=len))
        print('all longest',[(p,w) for p,w in rows if len(w)==max(len(v) for i,v in rows)])
        if q==11:
            # At J=1 with a negative prime, remove one negative. What remains
            # is a negative-total missing core; restore the letter and retest.
            mid=set()
            for i,w in rows:
                x=pow(i,-1,11)
                word=tuple(sorted(w+(x,))); S={1}
                for t in word:S|={v*t%11 for v in S}
                if S.isdisjoint({-pow(b,-1,11)%11 for b in B}):mid.add(word)
            assert mid=={(2,6),(2,2,6,6),(2,2,3),(4,6,6)}
            print('non-all-QR middle-11 miss cores',sorted(mid))

if __name__=='__main__':main()
