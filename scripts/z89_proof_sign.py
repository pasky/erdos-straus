import math, sys
def hj_len(n,A):
    r=0
    while A:
        b=-(-n//A); n,A=A,b*A-n; r+=1
    return r
def leg(a,p): 
    t=pow(a,(p-1)//2,p); return -1 if t==p-1 else t
def isprime(n): return n>1 and all(n%q for q in range(2,int(n**.5)+1))
def h_neg(D): # class number of disc D<0 (forms)
    D=-D; h=0
    for a in range(1,int(math.sqrt(D/3))+1):
        for b in range(-a+1,a+1):
            if (b*b+D)%(4*a): continue
            c=(b*b+D)//(4*a)
            if c<a: continue
            if c==a and b<0: continue
            if math.gcd(math.gcd(a,abs(b)),c)!=1: continue
            h+=1
    return h
for p in range(5,1500):
    if p%4!=1 or not isprime(p): continue
    D={}
    M1=M2=0
    for A in range(1,p):
        r=hj_len(p,A); s=leg(A,p)
        D.setdefault(r,[0,0]); D[r][0 if s==1 else 1]+=1
        M1+=s*r; M2+=s*r*r
    row=' '.join(f"{r}:{D[r][0]}-{D[r][1]}" for r in sorted(D) if r<=6)
    print(p, p%8, 'M1',M1,'M2',M2,'h(-4p)',h_neg(-4*p), row)
