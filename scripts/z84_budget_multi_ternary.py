"""Independent F3 linear algebra vs direct signed-product DP (marks may be positive)."""
from itertools import combinations, product, combinations_with_replacement
from random import Random


def kernel(M,n):
    A=[list(row) for row in M];p=[];i=0
    for j in range(n):
        h=next((k for k in range(i,len(A)) if A[k][j]),None)
        if h is None:continue
        A[i],A[h]=A[h],A[i]
        v=A[i][j];A[i]=[(a*v)%3 for a in A[i]]
        for k,r in enumerate(A):
            if k!=i and r[j]:A[k]=[(a-r[j]*b)%3 for a,b in zip(r,A[i])]
        i+=1;p.append(j)
    basis=[]
    for k in range(n):
        if k not in p:
            u=[0]*n;u[k]=1
            for i,j in enumerate(p):u[j]=-A[i][k]%3
            basis.append(u)
    return basis


def linear(a,b):
    n=len(a);K=kernel(list(zip(*a)),n);d=len(K)
    f=[tuple(r[j] for r in K) for j in range(n)]
    odd=set()
    for v,z in zip(f,b):
        if z and any(v):odd.symmetric_difference_update([min(v,tuple(-u%3 for u in v))])
    if not odd:return None
    # Parametrize v.u=1 by an affine map f_j = const + slopes in free parameters.
    v=min(odd);i=next(j for j in range(d) if v[j]);iv=v[i]
    const=[(w[i]*iv)%3 for w in f]
    slopes=[[((w[j]-w[i]*iv*v[j])%3) for j in range(d) if i!=j] for w in f]
    for j in range(d-1):
        for x in range(3):
            new=[(h+w[j]*x)%3 for h,w in zip(const,slopes)]
            if sum(z for z,h,w in zip(b,new,slopes) if h and not any(w[j+1:]))%2:break
        else:raise AssertionError('parity lost')
        const=new
    assert sum(z for z,c in zip(b,const) if c)%2==1
    assert all(sum(x*y for x,y in zip(row,const))%3==0 for row in zip(*a))
    return tuple(-1 if x==2 else x for x in const)


def brute(a,b):
    r=len(a[0]);zero=(0,)*r;S={(0,zero)}
    for v,z in zip(a,b):
        S |= {(c^z,tuple((x+s*y)%3 for x,y in zip(w,v))) for c,w in S for s in (-1,1)}
        if (1,zero) in S:return True
    return False


def check(a,b):assert (linear(a,b) is not None)==brute(a,b)


if __name__=='__main__':
    dirs=[(0,0),(0,1),(1,0),(1,1),(1,2)]
    cnt=0;bad=0;good=0
    for n in range(1,7):
        for a in combinations_with_replacement(dirs,n):
            for b in product((0,1),repeat=n):check(a,b);cnt+=1
            if n==4 and not linear(a,(1,)*n):bad+=1
            if n==5:
                assert linear(a,(1,)*n)
                assert any(linear(t,(1,)*3) for t in combinations(a,3));good+=1
    print('rank-two multisets through length 6 x all sign lists:',cnt,'bad all-mark length-4 multisets',bad,'all length-5 rescued by <=3',good)
    rng=Random(840)
    for i in range(512):
        r=rng.randint(1,6);n=rng.randint(1,15);a=[[rng.randrange(3) for _ in range(r)] for _ in range(n)];b=[rng.randrange(2) for _ in a];check(a,b)
    print('512 mixed-sign random cases through rank 6 match, all reported words verified')
