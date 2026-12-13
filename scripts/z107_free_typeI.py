# z107 FREE: Type I anchoring test. For n (odd, n≡1 mod 4), Type I solutions 4/n = 1/(jm)+1/(jw)+1/(jnmw), gcd(m,w)=1,
# <=> D=4jm-n >0, D | nm+1, D ≡ -n (mod 4m). Enumerate D in [1,n+1], D≡3 (4), m | (D+n)/4 with n*m ≡ -1 (mod D).
# Records: total count, min j, squarefree part t of j, Jacobi (t/n), least prime nonresidue q, whether some solution has t=q.
import sys, math
def sqfree(j):
    t=1; d=2
    while d*d<=j:
        e=0
        while j%d==0: j//=d; e+=1
        if e%2: t*=d
        d+=1
    return t*j
def jacobi(a,n):
    a%=n; r=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5): r=-r
        a,n=n,a
        if a%4==3 and n%4==3: r=-r
        a%=n
    return r if n==1 else 0
def divisors(x):
    ds=[1]
    d=2; y=x
    while d*d<=y:
        if y%d==0:
            e=0
            while y%d==0: y//=d; e+=1
            ds=[a*d**k for a in ds for k in range(e+1)]
        d+=1
    if y>1: ds=ds+[a*y for a in ds]
    return ds
def least_nonres(n):
    q=2
    while True:
        if all(q%r for r in range(2,int(q**.5)+1)) and jacobi(q,n)==-1: return q
        q+=1
        if q>10**6: return None
def typeI(n):
    sols=[]
    for D in range((-n)%4 or 4,n+2,4):   # D ≡ -n (mod 4), D>=1; D<=n+1 suffices (note §3 orientation)
        if math.gcd(D,n)!=1: continue
        M=(D+n)//4
        for m in divisors(M):
            if (n*m+1)%D==0:
                j=M//m; w=(n*m+1)//D
                assert 4*j*m*w==n*(m+w)+1  # audit R2: verify the slice identity
                if math.gcd(m,w)==1: sols.append((j,m,w,D))
    return sols
if __name__=="__main__":
    for n in map(int,sys.argv[1:]):
        s=typeI(n); q=least_nonres(n)
        ts=sorted(set(sqfree(j) for j,_,_,_ in s))
        bad=[t for t in ts if jacobi(t,n)!=-1]
        jmin=min((j for j,*_ in s),default=None)
        print(n, "count",len(s),"jmin",jmin,"t(jmin)",sqfree(jmin) if jmin else None,"q",q,
              "t=q present",q in ts,"#t",len(ts),"t_not_nonres",bad[:5], "ts",ts[:8])
