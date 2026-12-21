"""Square-wave identity and finite start of the 1/3 bound (z115 LADIC)."""
from math import gcd
from z115_ladic_trace import hardy


def autocor(d, V):
    n = 4*d
    assert V % 4 == 1 and gcd(d,V)==1
    a = sum(1-2*((k<2*d) != (k*V%n<2*d)) for k in range(n))
    assert a%4 == 0
    return a//4


def check_small():
    count = 0
    for d in range(2,200):
        vals = []
        for V in range(5,4*d,4):
            if gcd(V,d)>1:
                continue
            s = autocor(d,V)
            count += 1
            vals.append(s)
            assert 5*s <= d+4
            assert (5*s == d+4) == (d%5 == 1 and (V==5 or pow(V,-1,4*d)==5))
        if d<15:
            print('d, nonidentity count, min, max',d,len(vals),min(vals),max(vals))
        assert 3*max(map(abs,vals))<=d
    print('positive gap checked on d < 200:',count)


def check_pairs(n, limit):
    J = {i:hardy(n,i,4) for i in range(1,limit+1) if gcd(i,n)==1}
    for inverse in (0,1):
        hits = 0
        count = 0
        for i in J:
            for y in J:
                if y < i:
                    continue
                m = 4*i*y
                N = (pow(n,-1,m) if inverse else n) % m + m*(1+i+y)
                d = (-(i+y)*pow(N,-1,m))%m
                q = (N*d+i+y)//(i*y)
                V = (1-q*i)%(4*d)
                s = J[i]+J[y]
                assert s == autocor(d,V)
                assert (V==1) == (s==d) == (3*abs(s)>d)
                count += 1
                hits += (V==1)
        print('level, height, type, pairs, hits',n,limit,('II','I')[inverse],count,hits)


if __name__ == '__main__':
    check_small()
    for n in (17,41,73,241,409,625,4545):
        check_pairs(n,24)
