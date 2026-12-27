# z120 INVERSE — one-sided inverse tests for the Hardy exit

## §0

Result: Both peak branches of WINDSEMI §18 can be isolated by single-sided product inequalities on modular inverses, with no Hardy-sum truncation. Label: PROVED rel. `notes/z116/WINDSEMI.md` §18 (peak identification).
Scope: A fixed prime p≡1 (8); not forcing a hit, not a proof of ES. Early checkpoint.
Review: none
Triage: NULL pending the scale test
STATUS delta: none

|Screen|Application|
|---|---|
|F1 odd squares|At a peak the unit index has negative Jacobi sign by `WINDSEMI` §5, unavailable at odd squares.|
|F2 numerator eight|The threshold uses the 4-spaced lifts below, not the extra multiplier parity. 131 is outside the domain; 241 is in it.|
|F3 composite zeros|Neither the prime-field estimate nor a Type II conclusion from a Type I peak extends to 4545.|
|F4 restricted primes|Both peak branches retained, not just (★), a prime modulus or Type II alone.|

## 1. Removing the long costs exactly

Let x,y be integers in [1,p), `4xy≡1 mod p`. In each coordinate use disjoint strips indexed by positive integers t,w:

    0 < e=4ty−p < 2y,      0 < d=4wx−p < 2x.                       (1)

In particular x,y<p/2. Define `k=(de−4tw)/p`. This is integral and `k≡1 mod 4`. The peak test `H_p(y)=−1, j=J_y(p)>0, R=1` in `WINDSEMI` §18 is equivalent to (1) and the union

    I:   dy<2p;              II:   w=1 and de<5p+4t.               (2)

Indeed, at k=1 the integers

    u=(dy−w)/p=(d+1)/(4t),     v=(ex−t)/p=(e+1)/(4w)

are positive. Thus `d=4tu−1, e=4vw−1, y=ue−w, x=vd−t, p=4ty−e`, precisely K4 in the order `(t,u,v,w)`. Conversely every such K4 has (1) since `e>2w, d>2t` and `y≥e−w, x≥d−t`. Its core is `(u,v,w)` by multiplication as in `WINDSEMI` §18, so it peaks iff u=1 or w=1; the inverse representative x is already in range. There are no missed peaks at y≥p by the same formulas. In I the integer `(dy−w)/p` is at most one, nonnegative since w<p, and cannot be zero since d would then divide w and p while d≡3 (4). Thus `dy=p+w`. Since `d<2x`, `(2w−1)d<p`, so `y>2w−1`; now `e=(4t−d)y+w` forces `4t−d=1` and k=1. Conversely u=1 gives I. In II, `4t<p+2` since y≥1, giving −3<k<5, hence k=1. Conversely w=1 in K4 gives II. The two branches can overlap.
