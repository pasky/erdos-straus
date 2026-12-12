# z91 FRESH: check Type II(p) <-> forms [D,2b,E], b^2-DE=-delta*p, b>0, 2delta|b, 2b|D+1 (notes/z91/FRESH.md §1 R1c)
from z91_fresh_check import primes, typeII_m
for p in [q for q in primes(300) if q%4==1 and q>5]:
    F=set()
    for D in range(3, 4*p+4, 4):          # D ≡ 3 mod 4, D=4u-1, u<=p+1
        for b in range(2, (D+1)//2+1, 2):
            if (D+1)%(2*b): continue
            for delta in range(1, b//2+1):
                if b%(2*delta): continue
                if (b*b+delta*p)%D==0:
                    c=(D+1)//(2*b); m=c*c*delta; u=(D+1)//4
                    v=((4*p*m+1)//D+1)//4
                    F.add((m,u,v))
    T=typeII_m(p)
    if F!=T: print("mismatch",p,len(F),len(T)); 
print("forms check done")
