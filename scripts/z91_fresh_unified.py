# z91 FRESH: Type II(p) <-> exists delta,k>=1 and d | p+4*delta*k^2 with d ≡ -1 (mod 4*delta*k) (FRESH.md §3)
from z91_fresh_check import primes, typeII_m
for p in [q for q in primes(300) if q%4==1 and q>5]:
    F=set()
    for M in range(4, 4*p+8, 4):            # M = 4*delta*k = d+1 at least  => M <= 4u <= 4p+4
        for k in range(1, M//4+1):
            if (M//4)%k: continue
            n=p+k*M
            for d in range(M-1, n+1, M):
                if n%d==0:
                    delta=M//(4*k); c=(d+1)//M; m=c*c*delta; u=(d+1)//4
                    F.add((m,u,((4*p*m+1)//d+1)//4))
    nz=lambda S:{(m,min(u,v),max(u,v)) for (m,u,v) in S}
    if nz(F)!=nz(typeII_m(p)): print("mismatch",p)  # typeII_m truncates u<=p+1, so compare unordered
print("unified check done")
