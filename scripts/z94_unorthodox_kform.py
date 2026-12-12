# z94 UNORTHODOX: check the k-form of ES at primes p (Type II: N=(p+k)/4, Type I: N=(kp+1)/4;
# need coprime a,b with ab|N and k|a+b) against brute-force ES, for primes p<=P.
import sys, math
P=int(sys.argv[1]) if len(sys.argv)>1 else 3000
def primes(n):
    s=bytearray([1])*(n+1); s[0:2]=b'\x00\x00'
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
def divs(n):
    d=[];i=1
    while i*i<=n:
        if n%i==0: d.append(i); d.append(n//i) if i*i!=n else None
        i+=1
    return d
def Q(N,k):
    ds=divs(N)
    for a in ds:
        for b in ds:
            if (N//a)%b==0 and math.gcd(a,b)==1 and (a+b)%k==0: return (a,b)
    return None
def es_types(p):
    t1=t2=False
    # brute force: 4/p=1/x+1/y+1/z, x<=y<=z
    for x in range(p//4+1,3*p//4+2):
        num=4*x-p; den=p*x
        if num<=0: continue
        for y in range(max(x,den//num),2*den//num+2):
            n2=num*y-den; d2=den*y
            if n2>0 and d2%n2==0:
                z=d2//n2; s=[x%p==0,y%p==0,z%p==0]
                if sum(s)==1: t1=True
                elif sum(s)==2: t2=True
    return t1,t2
bad=0
for p in primes(P):
    if p%4!=1: continue
    k2=any(Q((p+k)//4,k) for k in range(3,p+1,4))
    k1=any(Q((k*p+1)//4,k) for k in range(3,4*p,4))
    t1,t2=es_types(p)
    if (k1,k2)!=(t1,t2): bad+=1; print("MISMATCH",p,(k1,k2),(t1,t2))
print("checked primes 1 mod 4 up to",P,"mismatches",bad)
