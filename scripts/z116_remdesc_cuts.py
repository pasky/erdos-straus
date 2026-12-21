"""REMDESC §10. Exhaust all downward denominator/level cuts at a source plateau."""
import sys
from sympy import factorint, primerange
from z116_remdesc_gate import contact, ds, labels


def launch(p):
    q = next(q for q in primerange(3,p) if q%4 == 3 and pow(p,q//2,q) == q-1)
    r = next(r for r in range(1,(q+1)//2) if (p+4*r*r)%q == 0)
    for e in range(r):
        n = (p+q)//4 - e*q
        src = {(0,q,1,u,n//u,e) for u in ds(n) if u*u<n and u%q in (r,q-r)}
        if src:
            return e,src
    raise AssertionError(p)


def budgets(p,z):
    return z,(p+z)//4,(z+1)//4,(p*z+1)//4


def gate(p,verbose=False):
    E,src = launch(p)
    if not E:
        return 0
    active = {z for a in src for z in labels(p,a)}
    used,seen = set(),set()
    depth = 1
    if verbose:
        print('source',p,sorted(src))
    while active:
        cuts = set()
        for z in sorted(active):
            for m in budgets(p,z):
                cuts.update(d for d in ds(m) if d%4 == 3 and d<=2*p*p)
                if verbose:
                    print('budget',z,m,sorted(factorint(m).items()))
        if verbose:
            print('cuts',depth,sorted(cuts-seen))
        nxt = set()
        used.update(active)
        for z in sorted(cuts-seen):
            seen.add(z)
            for e in range(E+1):
                for a in contact(p,z,e):
                    if verbose:
                        print('contact',z,a,labels(p,a))
                    if e<E:
                        return depth
                    nxt.update(labels(p,a))
        active = nxt-used
        depth += 1
    print('closed',p,E,sorted(src),sorted(used),len(seen))
    return -1


if __name__ == '__main__':
    if sys.argv[1] == 'panel':
        for p in (193,9769,19441,14634481,16690129):
            print('depth',p,gate(p,True))
    else:
        stats = {}
        for p in primerange(1009,1+int(sys.argv[1])):
            if p%840 in (1,121,169,289,361,529):
                d = gate(p)
                stats[d] = stats.get(d,0)+1
                if d>=2:
                    print('depth',p,d)
        print('totals',sorted(stats.items()))
