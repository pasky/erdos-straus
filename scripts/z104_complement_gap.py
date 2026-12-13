"""Forward gap test: no ES input/witness list, only the prescribed target p."""
from math import gcd, isqrt


def divisors(n):
    for i in range(1,isqrt(n)+1):
        if n%i == 0:
            yield i
            if i*i != n:
                yield n//i


def targets(p):
    # m,n >= 2, orientation m < n, with K>=2. T=n.
    count = 0
    for K in range(2,p):
        T = (p+2*K)//(2*K-1)
        if T*T < 4*K+1:
            break
        for B in range(1,T,2):
            A = B+4*K
            if A*B > T*T:
                break
            if gcd(K,B) != 1:
                continue
            for J in divisors(A*B):
                L = (A*B)//J
                if J >= T or L > T or gcd(J,L) != 1:
                    continue
                C,G = gcd(J,A),gcd(J,B)
                F,D = A//C,B//G
                for m in range(J if J>1 else 2,T,J):
                    for n in range((m//L+1)*L,T+1,L):
                        if gcd(m,n) != 1:
                            continue
                        count += 1
                        a = pow(n,-1,m)
                        d = (a*n-1)//m
                        c = m-a
                        rest = p-4*K*c*d+B
                        if rest < 0:
                            continue
                        P,Q = 4*K*n*c-B, 4*K*m*d-B
                        for h in range(rest//P+1):
                            l,r = divmod(rest-h*P,Q+4*K*m*n*h)
                            if r:
                                continue
                            U,V = Q+4*K*m*n*h, P+4*K*m*n*l
                            t = 1+h+l
                            i = (a+m*h,n-d+n*l,c+m*l,d+n*h)
                            E = K*m*n//(A*B)
                            X,Y = U//(F*G),V//(C*D)
                            assert X*Y == 4*p*E+1
                            yield (K,B,m,n,t,E,i,X,Y)
    print('bases',count)


def check(p):
    raw,pay = 0,0
    for row in targets(p):
        raw += 1
        K,B,m,n,t,E,i,X,Y = row
        for a in divisors(gcd(t,Y)):
            for b in divisors(gcd(t,X)):
                if gcd(a,b)>1:
                    continue
                Z,W = X*a//b,Y*b//a
                if (Z+1)**2 % (16*E):
                    continue
                q = gcd((Z+1)//4,E)
                e,f = q*q//E,E//q
                I,J = (Z+1)//(4*q),(W+1)//(4*q)
                x,y,z = e*I*J,p*q*I,p*q*J
                assert x*y*z*4 == p*(y*z+x*z+x*y)
                if pay<10:
                    print(row,'swap',a,b,'triple',x,y,z)
                pay += 1
    print('p, raw, pay',p,raw,pay)


def complementary(p,L=1):
    hits = []
    # d|r² via prime-power sieve, interleave factors of the two summands.
    primes = [[] for _ in range(L*p)]
    for i in range(2,L*p):
        if not primes[i]:
            for j in range(i,L*p,i):
                primes[j].append(i)
    for r in range(1,L*p):
        s = L*p-r
        ds = [1]
        w = r*r
        for q in primes[r]:
            power = 1
            end = len(ds)
            while w%q == 0:
                w //= q
                power *= q
                ds.extend(power*k for k in ds[:end])
        for d in ds:
            x,rem = divmod(r+d,L)
            if rem or 2*x<=p:
                continue
            y = p*x//(4*x-p)+1
            e = L*y-s
            if e<=0 or s*s%e or (x*y)%p==0:
                continue
            D = 4*x*y-p*(x+y)
            if (x+y)%D == 0 and ((x+y)//D)%4 == 3:
                z = p*x*y//D
                assert x*y*z*4 == p*(y*z+x*z+x*y)
                hits.append((r,s,d,e,x,y,z))
    print('complementary',p,L,hits)


if __name__ == '__main__':
    for target in [409,577,3361,5569,9601]:
        check(target)
        complementary(target)
    for target,multiplier in [(409,2),(577,5),(9601,7)]:
        complementary(target,multiplier)
