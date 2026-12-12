"""Check both lattices and expand the repaired product, no polynomial libraries."""
from scripts.z91_amplify import prime


def check(p):
    assert 5 < p < 4000 and p % 8 == 1 and prime(p)
    polys = [[1], [1]]
    cells = []
    for x in range(1, p):
        if pow(x, (p-1)//2, p) != p-1:
            continue
        y = pow(x, -1, p)
        if x > y:
            continue
        g = (x*y-1)//p
        assert g > 1 and x < y
        pays = (x+1) % g == 0
        if pays:
            cells.append((x, y, g))
        for repair, poly in enumerate(polys):
            v = 2 if repair and pays else 1
            t = -(1+v*x)*pow(p, -1, g) % g
            b, a = divmod(p*t, x)
            assert (a == b == 0) == (pays and not repair)
            assert a+1 < x and b+v < y and (b+y*a) % p == 0
            j, r = divmod(a+1+x*(b+v), g)
            k, s = divmod(b+v+y*(a+1), g)
            assert r == s == 0 and 0 < j < p and 0 < k < p
            assert x*k-j == p*(a+1) and y*j-k == p*(b+v)
            for u, w in ((a, b), (b, a)):
                poly.append(0)
                for i in range(len(poly)-1, -1, -1):
                    poly[i] = (u*poly[i] + (w*poly[i-1] if i else 0)) % p
    assert not any(polys[0]) and cells
    c = polys[1][0]
    assert c and polys[1] == [c] + [0]*((p-1)//2-1) + [c]
    print(p, cells, c)


if __name__ == '__main__':
    for p in (1201, 2521, 3361):
        check(p)
