# Independent replay of ANCHOR §5 (R2) construction at B=71 (and B=73,79 optional), exact big-int checks.
import sys, math, random
from math import gcd
def is_prp(n):
    if n<2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%q==0: return n==q
    d=n-1; r=0
    while d%2==0: d//=2; r+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(r-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def primes_upto(n): return [q for q in range(2,n+1) if all(q%r for r in range(2,int(q**.5)+1))]
def crt(pairs):
    x,m=0,1
    for a,n in pairs:
        g=gcd(m,n); assert (a-x)%g==0,(a,n,x,m)
        l=m//g*n
        k=((a-x)//g*pow(m//g,-1,n//g))%(n//g)
        x=(x+m*k)%l; m=l
    return x,m
B=int(sys.argv[1]) if len(sys.argv)>1 else 71
M=1
for q in primes_upto(B):
    if q>=5: M*=q
t,mod=crt([(151,576),(M-1,M)])
while t<=M: t+=mod
assert M<t<=577*M
u=(t-1)//3; v=3*t-1; s=u*v; h=s+t; assert (h+1)%32==0; L=(h+1)//32
chk=lambda c,msg: (print("FAIL",msg) if not c else None)
chk(u%4==2 and v%8==4 and h%64==31 and gcd(s,t)==1 and gcd(u,v)==2 and L%2==1,"parities")
chk(h-1==u*(v+3) and 3*h-1==t*v,"(2)")
Z0=(M//5)*(s//8)*t*(s-3*t); chk(Z0%2==1 and (s//8)%2==1,"odd zero modulus")
chk(gcd(Z0,h*L)==1,"zero modulus coprime to hL")
T,TM=crt([(0,Z0),(3,4),((-pow(s,-1,h*L))%(h*L),h*L)])
b=T*s-1; c=3*T*t-1
chk(b%2==1 and c%4==2,"b odd, 2||c")
chk(gcd(b,c)==1,"(b,c)=1")
chk(gcd(b,s*t)==1 and gcd(c//2,s*t)==1,"b,c no odd factor in st")
chk(gcd(b*c,h*L*M*3)==1,"b,c units mod hLM3")
print("B",B,"log10: M %.1f t %.1f s %.1f h %.1f T %.1f b %.1f c %.1f"%tuple(math.log10(x) for x in (M,t,s,h,T,b,c)))
# W1, W2: primes above all parameters
big=max(b,c,T,s,t,h,M,L)
def nextprime(n):
    n|=1
    while not is_prp(n): n+=2
    return n
W1=nextprime(big+1); W2=nextprime(W1+2)
m1=3*M*h*(h+1); m2=(u//2)*b*W1; m3=(v//4)*t*c*W2
chk(gcd(m1,m2)==1 and gcd(m2,m3)==1 and gcd(m1,m3)==2,"moduli gcds")
a0,Q=crt([(1,m1),(-1%m2,m2),(-3%m3,m3)])
chk(gcd(a0,Q)==1,"reduced class")
print("log10 Q %.1f"%math.log10(Q))
k=0; p=a0
while not is_prp(p): p+=Q; k+=1
print("found p after",k,"steps; log10 p %.1f"%math.log10(p))
U=(p+1)//2; V=(p+3)//2
chk(p%840==1 and p%32==1,"p mod 840, 32")
# least nonresidue > B
ln=next(q for q in range(2,10**6) if pow(q,(p-1)//2,p)!=1)
print("least nonresidue",ln, "log p", round(math.log(p)), "ratio", round(ln/math.log(p),4))
chk(U%b==0 and V%c==0 and U%(u//2)==0 and V%(t*(v//4))==0,"divisibilities")
R=U//b; S=V//c
from fractions import Fraction as F
row1=(U,p*R*T*s,p*U*T*s); row2=(V,p*S*T*t,p*V*T*t)
for r in (row1,row2):
    chk(sum(F(1,x) for x in r)==F(2,p),"2/p row"); chk(sum(x%2 for x in r)==1,"one-odd")
    chk(min(r)==r[0],"smallest")
chk((p*h+1)%4==0,"Y int"); Y=(p*h+1)//4
chk((p*T*s)%h==h-1 and (p*T*t)%h==1,"signs")
chk(Y%(s*t)==0,"st|Y"); D=Y//(s*t)
out=(p*Y,D*t,D*s); chk(sum(F(1,x) for x in out)==F(4,p),"output 4/p")
chk(F(row1[2],row1[0])/F(row2[2],row2[0])==F(s,t),"ratio s/t")
chk(Y%L==0 and gcd(L,2*p*U*V*T*s*t)==1,"L|Y, L off bank")
bank=math.lcm(*row1,*row2); chk(gcd(L,bank)==1,"L coprime to bank")
chk(gcd(M//5,2*p*Y)==1 and T%(M//5)==0,"M/5 common, off 2pY")
print("deltas: log t/log p %.4f  log h/log p %.4f  log(s/t)/log p %.4f  log L/log p %.4f log(M/5)/logp %.4f"%tuple(math.log(x)/math.log(p) for x in (t,h,s/t,L,M//5)))
# raw obstruction via coprime base + exact rational linear algebra
def coprime_base(nums):
    base=[]
    for n in nums:
        stack=[n]
        while stack:
            x=stack.pop()
            if x==1: continue
            new=[]; placed=False
            for i,y in enumerate(base):
                g=gcd(x,y)
                if g>1:
                    base.pop(i)
                    for z in (g, y//g, x//g):
                        if z>1: stack.append(z)
                    placed=True; break
            if not placed: base.append(x)
    # refine to make pairwise coprime (iterate)
    changed=True
    while changed:
        changed=False
        for i in range(len(base)):
            for j in range(i+1,len(base)):
                g=gcd(base[i],base[j])
                if g>1:
                    x,y=base[i],base[j]; base=[z for k,z in enumerate(base) if k not in (i,j)]
                    base+= [z for z in (g,x//g,y//g) if z>1]
                    base=list(set(base)); changed=True; break
            if changed: break
    return sorted(set(base))
def vec(fr,base):
    out=[]
    for part,sg in ((fr.numerator,1),(fr.denominator,-1)):
        pass
    n,d=fr.numerator,fr.denominator; e=[]
    for q in base:
        k=0
        while n%q==0: n//=q; k+=1
        while d%q==0: d//=q; k-=1
        e.append(k)
    assert n==1 and d==1, "base does not cover"
    return e
def in_lattice(gens,target):
    # solve sum x_i g_i = target over Q via fraction Gaussian elimination; report rational solvability and integrality
    import itertools
    rows=len(target); cols=len(gens)
    A=[[F(gens[j][i]) for j in range(cols)]+[F(target[i])] for i in range(rows)]
    piv=[];r=0
    for col in range(cols):
        pr=next((i for i in range(r,rows) if A[i][col]!=0),None)
        if pr is None: continue
        A[r],A[pr]=A[pr],A[r]
        A[r]=[x/A[r][col] for x in A[r]]
        for i in range(rows):
            if i!=r and A[i][col]!=0:
                f=A[i][col]; A[i]=[a-f*bb for a,bb in zip(A[i],A[r])]
        piv.append(col); r+=1
    if any(A[i][cols]!=0 for i in range(r,rows)): return "no rational solution"
    if len(piv)<cols: return "rational solution exists, kernel nontrivial (check manually)"
    sol=[A[i][cols] for i in range(len(piv))]
    return "integral solution" if all(x.denominator==1 for x in sol) else "rational only"
targets=[F(s,t),F(p*s),F(p*t)]
for name,r in (("row1",row1),("row2",row2)):
    gens=[F(r[i],r[j]) for i in range(3) for j in range(3) if i<j]+[F(2*x,p) for x in r]
    nums=[]
    for g in gens+targets: nums+=[g.numerator,g.denominator]
    base=coprime_base([n for n in nums if n>1])
    G=[vec(g,base) for g in gens]
    for tg in targets:
        res=in_lattice(G,vec(tg,base)); print(name,"target",("s/t","ps","pt")[targets.index(tg)],":",res)
        res=in_lattice(G,vec(1/tg,base)); print(name,"inverse:",res)
print("DONE")
