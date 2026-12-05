"""Finite controls for §9: exact Gaussian split matrix and line coverage over prime fields."""
from fractions import Fraction
from itertools import combinations
from math import isqrt
from sympy import Matrix, Rational


def matrix(l,j,t):
    # Coordinates a,b,c,d; each congruence is bottom - t*top.
    return [[-t,-t*j,-1,j],[1,-j,-t,-t*j]]


def basis(l,j,t):
    A=matrix(l,j,t)
    for i,k in combinations(range(4),2):
        det=(A[0][i]*A[1][k]-A[0][k]*A[1][i])%l
        if det: break
    else: raise AssertionError('missing pivot')
    inv=pow(det,-1,l)
    # Rows as lattice basis for SymPy LLL.
    rows=[]
    for idx in range(4):
        row=[0]*4
        if idx in (i,k): row[idx]=l
        else:
            row[idx]=1
            row[i]=(A[0][k]*A[1][idx]-A[1][k]*A[0][idx])*inv%l
            row[k]=(A[1][i]*A[0][idx]-A[0][i]*A[1][idx])*inv%l
        rows.append(row)
    return Matrix(rows)


def dot(x,y): return sum(a*b for a,b in zip(x,y))


def check_lll(B,U,R):
    assert U*B==R and abs(U.det())==1
    orth=[]; hs=[]
    for row in R.tolist():
        v=list(map(Fraction,row)); coeff=[]
        for w,h in zip(orth,hs):
            mu=dot(v,w)/h; coeff.append(mu)
            v=[x-mu*y for x,y in zip(v,w)]
        h=dot(v,v)
        assert all(abs(mu)<=Fraction(1,2) for mu in coeff)
        if hs: assert h/hs[-1]+coeff[-1]**2>=Fraction(3,4)
        orth.append(v); hs.append(h)


if __name__=='__main__':
    ns=(5,13,17,29,37,41,53,61,73,89,97)
    total=0; mults={}
    for l in ns:
        assert all(l%k for k in range(2,isqrt(l)+1))
        j=next(a for a in range(l) if a*a%l==l-1)
        # Exhaust norm l itself by the two-pair decomposition.
        ps={}
        for a in range(-isqrt(l),isqrt(l)+1):
            for b in range(-isqrt(l-a*a),isqrt(l-a*a)+1):
                ps.setdefault(a*a+b*b,[]).append((a,b))
        lines=set()
        for n,pairs in ps.items():
            for a,b in pairs:
                for c,d in ps.get(l-n,[]):
                    cols=[((a+j*b)%l,(-c+j*d)%l),((c+j*d)%l,(a-j*b)%l)]
                    assert (cols[0][0]*cols[1][1]-cols[0][1]*cols[1][0])%l==0
                    top,bot=next(col for col in cols if col!=(0,0))
                    lines.add((bot*pow(top,-1,l))%l if top else 'inf')
        assert len(lines)==l+1
        for t in range(l):
            B=basis(l,j,t); assert abs(B.det())==l*l
            R,U=B.lll_transform(delta=Rational(3,4)); check_lll(B,U,R)
            v=list(R.row(0)); N=dot(v,v)
            assert all(dot(row,v)%l==0 for row in matrix(l,j,t))
            assert N in (l,2*l) and N*N<=8*l*l
            mults[int(N//l)]=1+mults.get(int(N//l),0); total+=1
        print(l,'sqrt(-1)',j,'norm-l lines',len(lines))
    print('LLL lattices',total,'norm multipliers',sorted(mults.items()))
