"""Exact partial Fermat-table stress. No search over all assignments."""
from collections import defaultdict
from .z91_amplify import prime


def basis(rows, p):
    pivots = {}
    for row in rows:
        v = list(row)
        for i in range(len(v)):
            if not v[i]:
                continue
            if i not in pivots:
                c = pow(v[i], -1, p)
                pivots[i] = [w*c % p for w in v]
                break
            v = [(u-v[i]*w) % p for u,w in zip(v,pivots[i])]
    return pivots


def origin(p, H):
    # Fix Q(2) from the doubling cycle at 1, using reflection above p/2.
    x, add = 1, 0
    for length in range(1, p):
        x = 2*x % p
        if x % 2:
            add += pow(x,-1,p)
        if x == 1:
            break
    lam = -add*pow(length,-1,p) % p
    C = [None]*p
    rep = [0]*p
    for r in range(1,p):
        if C[r] is not None:
            continue
        x, v = r, 0
        for _ in range(len(H)):
            C[x], C[p-x] = v, (v+pow(x,-1,p)) % p
            rep[x] = rep[p-x] = r
            x = 2*x % p
            v = (v+lam+(pow(x,-1,p) if x%2 else 0)) % p
            if x == r:
                break
    shift = {1:0}
    for x in range(1,p):
        y = pow(x,-1,p)
        if 8*min(x,y) < p:
            continue
        a,b = rep[x],rep[y]
        total = (-(x*y-1)//p-C[x]-C[y]) % p
        if a==b:
            shift[a] = total*pow(2,-1,p) % p
        elif a not in shift:
            shift[a],shift[b] = 0,total
        assert (shift[a]+shift[b])%p == total
    Q = [0]+[(C[x]+shift[rep[x]])%p for x in range(1,p)]
    assert Q[1]==0 and all((Q[p-x]-Q[x]-pow(x,-1,p))%p==0 for x in range(1,p))
    assert all((Q[2*x]-Q[x]-Q[2])%p==0 for x in range(1,p//2+1))
    return Q


def stress(p):
    assert p % 24 == 1 and p < 5000 and prime(p)
    H = set()
    v = 1
    for _ in range(p):
        if v in H:
            break
        H.update((v,p-v))
        v = 2*v % p
    idx = {}
    n = 0
    for x in range(1,p):
        if x in idx:
            continue
        y = pow(x,-1,p)
        if x*x % p in H:
            label = 0
        else:
            n += 1
            label = n
        for h in H:
            idx[x*h % p] = label
            idx[y*h % p] = -label
    Q = origin(p,H)
    groups = defaultdict(list)
    targets = []
    for x in range(1,p):
        if pow(x,(p-1)//2,p) != p-1:
            continue
        y = pow(x,-1,p)
        if x>y:
            continue
        g = (-Q[x]-Q[y]) % p
        j = (x+1)*pow(g,-1,p) % p
        k = (y+1)*pow(g,-1,p) % p
        z = (Q[j]-Q[k]+(Q[y]-x*Q[x])*pow(x+1,-1,p)) % p
        row = [0]*n
        for i in (idx[j],-idx[k],-idx[x]):
            if i:
                row[abs(i)-1] += 1 if i>0 else -1
        assert (not any(row)) == bool({j,k,x} & H)
        targets.append((x,j,k,tuple(row),z))
        if 8*x < p or not any(row):
            continue
        scale = next(e for e in row if e)
        line = tuple(e*pow(scale,-1,p)%p for e in row)
        groups[line].append((g,x,y,j,k,z,scale))

    forced = []
    for line, records in groups.items():
        live = set(range(p))
        for g,x,y,j,k,z,scale in sorted(records):
            live = {s for s in live if (z+scale*s)*j % p <= x-2
                    and -(z+scale*s)*k % p <= y-2}
            assert live
            if len(live)==1:
                forced.append(line+(next(iter(live)),))
                break
    r = len(basis(forced,p))
    print('p, |H|, dim, forced directions, rank:',p,len(H),n,len(forced),r)
    pivots = basis(forced,p)
    assert set(pivots)==set(range(n))
    v = [0]*n
    for i in reversed(range(n)):
        v[i]=(pivots[i][-1]-sum(w*u for w,u in zip(pivots[i],v)))%p
    for x,j,k,line,z in targets:
        result=(z+sum(w*u for w,u in zip(line,v)))%p
        if not result:
            print('forced zero',x,j,k,'fixed by H',not any(line))
        assert result*j%p == (x*k-j)//p-1


if __name__ == '__main__':
    for p in (1201,2521,3361):
        stress(p)
