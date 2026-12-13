"""Forward adaptive-Q central exits. No target triples, root or Q list."""
from math import gcd, isqrt


def divisors(v):
    for i in range(1,isqrt(v)+1):
        if v%i == 0:
            yield i
            if i*i != v:
                yield v//i


def probe(p):
    count = [0,0,0]
    hits = []
    # p supplied > 3; 1/3 < D/p < 1/2, other endpoint larger.
    for m in range(1,2*(5+isqrt(3*p))):
        if m%4==2:
            continue
        for a in range(1,isqrt(3*p//m)+1):
            if a*m>=p:
                break
            for n in divisors(p+m*a*a):
                if n>2*a or m*n%4 or gcd(n,m)>1:
                    continue
                count[0] += 1
                t = (p+m*a*a)//n
                for b in range(3,5+isqrt(3*p//n)):
                    if 3*m>5*b or (t+b*b)%m or gcd(b*n,a*m)>1:
                        continue
                    for v in range(pow(n*b,-1,m*a) or m*a,2*a//n+1,m*a):
                        u = (n*b*v-1)//(m*a)
                        if not u or m*u>=3*b:
                            continue
                        count[1] += 1
                        x = a*v+b*u
                        H = (t+b*b)//m
                        h, rem = divmod(H,x)
                        if rem:
                            continue
                        c,d = m*h*u-b,n*h*v-a
                        if min(c,d)<1:
                            continue
                        count[2] += 1
                        assert b*d-a*c==h and a*d*m+b*c*n==p
                        E,D = a*a*m+b*b*n,d*d*m+c*c*n
                        if not (p<3*D and 2*D<p):
                            continue
                        Q = m*n//4
                        X,Y,Z = (p+E)//4,(p+D)//4,p*x*(d*v+c*u)*Q
                        assert E*D==p*p+4*Q*h*h and (p+D)%(4*Q*h)==0
                        assert 4*X*Y*Z==p*(X*Y+Y*Z+X*Z)
                        hits.append((a,b,c,d,m,n,h,Q,D,E,X,Y,Z))
    print(p,count,len(hits),hits[:4])


def prepaid(p):
    # Finite demonstration of §18. No n, a, d or answer supplied.
    for g in [11,19,23,31,43]:
        if pow(p,(g-1)//2,g)!=g-1:
            continue
        for u in range(g+1,2*g):
            if (4*p*u*u+1)%g:
                continue
            for c in range(6*u//5+1,(5*u+3)//4):
                b = 4*u-c
                if gcd(c,4*u)!=1 or b*c%g==0:
                    continue
                a0 = (-pow(c,-1,b))%b
                d0 = (1+c*a0)//b
                B = b*c
                t0 = (p-4*a0*d0)*pow(4*(a0*c+b*d0),-1,B)%B
                t0 += B*((-a0-d0-(b+c)*t0)*pow((b+c)*B,-1,g)%g)
                tmax = (isqrt(p*B)-(b*d0+a0*c))//(2*B)
                t = tmax-(tmax-t0)%(B*g)
                if t<0:
                    continue
                a,d = a0+b*t,d0+c*t
                n,rem = divmod(p-4*a*d,B)
                assert not rem and n>0 and n%g==(a+d)%g==0
                if (a+d)%n:
                    continue
                D,E = 4*d*d+n*c*c,4*a*a+n*b*b
                X,Y = (p+E)//4,(p+D)//4
                Z = p*X*Y//n
                assert D*E==p*p+4*n and (D+p)%(4*n)==0
                assert 4*X*Y*Z==p*(X*Y+Y*Z+X*Z)
                print('prepaid',p,g,u,b,c,a,d,n,(X,Y,Z))


if __name__ == '__main__':
    for target in [13441,709024801]:
        assert all(target%i for i in range(2,isqrt(target)+1))
        prepaid(target)
    for target in [3361,5569,9601,13441,35809,38329,56809,169369]:
        probe(target)
