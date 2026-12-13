"""R2a. Change level by shrinking one column. No ES rows used."""
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n%d for d in range(2, isqrt(n)+1))


def divs(n):
    for t in range(1, isqrt(n)+1):
        if n%t == 0:
            yield t
            if t*t < n:
                yield n//t


def guard(p, B, f):
    if B*(B*f*f+1)%p == 0:
        return []
    roots = [s for s in range(1, min(p, (p*p//(4*B)+1)//f+1), 2)
             if (p*p-s*s)%(4*B) == 0 and f*s <= (p*p-s*s)//(4*B)+1]
    return [r for r in divs(B//2) if 2*r < p < 3*r and (prime(r) or roots == [p-2*r])]


def matrix(p, r, L, X, Y, Z):
    H = (2*r+1)//L
    assert L*H == 2*r+1 and r*L*X*X+p*Z*Z == 8*H*Y*Y
    U = 4*Y - L*X
    A,C = 2*Y,(X+H*U)//2
    assert U > 0 and 2*C == X+H*U
    P = 4*C-X
    assert A*P-C*U == p*Z*Z
    return A,C,U,P


def directions(M, Z, limit=None):
    A,C,U,P = M
    cap = 2*Z if limit is None else limit
    hits = []
    for i in range(-isqrt(cap),isqrt(cap)+1):
        if i*i > cap:
            continue
        for j in range(0,isqrt(cap-i*i)+1):
            if not (j or i>0):
                continue
            x,y = A*i+C*j,U*i+P*j
            if x%Z or y%Z:
                continue
            size = i*i+j*j
            if limit is None:
                if size > cap:
                    continue
                if size < cap:
                    cap = size
                    hits = []
                hits.append((i,j,x//Z,y//Z))
            else:
                yield i,j,x//Z,y//Z
    if limit is None:
        yield from hits


def receivers(p, Z, h):
    if h <= 0:
        return
    for e in divs(h):
        H = h//e
        t,rem = divmod(H+1, 2*e)
        if rem:
            continue
        u = 2*H+1
        for f in divs(t):
            a = t//f
            for z in range(1, Z):
                Y,rem = divmod(p*f*z*z+a, 2*u)
                if rem:
                    continue
                b = 2*Y
                s,rem = divmod(a+b,f)
                assert not rem
                r = (p*z*z-s)//2
                B = 2*e*r
                d,c = r*(2*e*f*b-1),2*h
                assert d*c == B*(B*f*f+1) and 4*c*Y*Y-d == p*z*z
                yield (z,e,f,a,b,B,d,c,guard(p,B,f))


def search(seed, cap):
    p,r,L,X,Y,Z = seed
    M = matrix(*seed)
    assert prime(p) and prime(r) and r in guard(p,2*r,1)
    print('start',seed, M, 'shortest', list(directions(M,Z)))
    print('old level norm check', (r*L)*X*X-8*((2*r+1)//L)*Y*Y)
    n = 0
    hits = []
    for i,j,x,y in directions(M,Z,cap):
        n += 1
        for row in receivers(p,Z,abs(x)):
            z,e,f,a,b,B,d,c,roots = row
            if z == 1:
                x0,y0,z0 = e*a*b,p*e*a*f,p*e*b*f
                assert 4*x0*y0*z0 == p*(x0*y0+y0*z0+x0*z0)
            hits.append((i*i+j*j,i,j,x,y,row))
    print('directions tested', n, 'all receivers', sorted(hits))


def unit_test(seed):
    p,r,L,X,Y,Z = seed
    M = matrix(*seed)
    H = (2*r+1)//L
    (i,j,x,y), = directions(M,Z)
    assert 2*x*x+4*r*x*y-r*y*y == p*(L*i*i+(4*r+2)*i*j+H*j*j)
    assert not list(receivers(p,Z,abs(x)))
    limit = p*p*(Z-1)**4
    for w in (x+2*r*y,(1+8*r)*x-2*r*y):
        u,v = x,w
        assert abs(v)>abs(u)
        checked = [x]
        while abs(v)<limit:
            checked.append(v)
            assert not list(receivers(p,Z,abs(v)))
            u,v = v,(8*r+2)*v-u
        print('unit miss', checked, 'first above bound', v, limit)


if __name__ == '__main__':
    search((3361,1123,21,549,2887,89),None)
    search((3361,1453,51,61,778,9),122)
    search((2521,1237,3,1,2,3),43265)
    unit_test((2521,1237,3,1,2,3))
    unit_test((3361,1453,51,61,778,9))
