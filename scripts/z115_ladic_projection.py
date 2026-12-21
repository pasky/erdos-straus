"""z115 LADIC: tests of the common-factor transfer, exact integer arithmetic."""
from math import gcd
from z115_ladic_gap import autocor
from z115_ladic_trace import hardy


def error_term(d, V):
    n = 4*d
    M = gcd(V-1,n)
    t = n//M
    z = ((V-1)//M)
    # z=0 with t=1 is harmless.
    a = pow(z,-1,t)
    err = 2*sum(((a+M)*j%t)-(a*j%t) for j in range(1,(t-1)//2+1))
    val, rem = divmod(d*(t%2)+err*t, t*t)
    assert rem == 0 and abs(err)*2 <= (t-1)**2
    return val


def check():
    count = 0
    for d in range(1,151):
        for V in range(1,4*d,4):
            if gcd(V,d)==1:
                assert error_term(d,V) == autocor(d,V)
                count += 1
    print('square-wave discrepancy checks',count)


def test(n, g, bound):
    B = next(x for x in range(3,g+4,2) if g%x)
    J = {i:hardy(n,i,4) for i in range(1,bound*g+1) if gcd(n,i)==1}
    wins = [[],[]]
    for u in range(1,bound+1):
        for v in range(u,bound+1):
            if gcd(u,v)>1 or gcd(n,g*u*v)>1:
                continue
            i,y = g*u,g*v
            S = J[i]+J[y]
            for k,(a,b) in enumerate(((n,1),(1,n))):
                d = (-a*pow(b,-1,4*i*y)*(i+y))%(4*i*y)
                if 2*g*B*B*abs(S) <= d*(2*g+B*B):
                    continue
                assert (a*(u+v)+b*(J[u]+J[v]))%(4*u*v)==0
                wins[k].append((i,y,S,d))
    print(n,g,bound,'I, II',list(map(len,wins)),'sample nonidentity',next((x for row in wins for x in row if x[2]!=x[3]),None))


if __name__ == '__main__':
    check()
    for n in (73,157,241,337,409,5569,114601):
        test(n,15,32)
