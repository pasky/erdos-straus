"""R2 reviewer replay for notes/z108/ENERGY.md §§6,7,9 at ec8ea221e (ordinary arithmetic only)."""
from math import gcd
from sympy import n_order, factorint

# §9: deterministic M=9(2*floor(A/18)+3) for b=2; order-3 residue argument.
bad = 0
for A in range(9, 20000):
    M = 9*(2*(A//18)+3)
    assert A <= M <= 4*A+1 and M % 2 == 1
    c = next(c for c in range(M, 2*M) if (4*c - 5) % M == 0)
    assert (c-1) % 3 and (c-1) % 9 == 7
    g = pow(2, c-1, M)
    o = n_order(g, M)
    assert o % 3 == 0
    r = 32*pow(g, o//3, M) % M
    assert r != 32 and pow(r, 3, M) == pow(32, 3, M)
    # any t with M > t^3+32^3 has r > t
    t = round((M - 32**3)**(1/3)) - 1 if M > 32**3 else 0
    if t > 0:
        assert r > t
print('M=9(2|A/18|+3): A in [9,20000) checked: range, 3∤c-1, order-3 residue != 32')

# For comparison: canonical M=4A+1 (b=2): how often is 2^(c-1)=1 mod M (attack idea void)?
cnt = 0
for A in range(9, 20000):
    M = 4*A+1
    c = next(c for c in range(M, 2*M) if (4*c - 5) % M == 0)
    if pow(2, c-1, M) == 1:
        cnt += 1
print('canonical M=4A+1, A<20000: cases with 2^(c-1)≡1 mod M:', cnt)

# §6: onset bound log n >= (r-2) log 2 with r >= 5^32
from math import log
r = 5**32
print('5^32 = %.3e, (r-2)log2 = %.3e' % (r, (r-2)*log(2)))
