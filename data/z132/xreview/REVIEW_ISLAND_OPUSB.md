# REVIEW_ISLAND_OPUSB — hostile cross-lab review of z132 ISLAND at `0cb4014ca`

Reviewer: Claude Opus (independent; Astra-authored work). Target: `git show 0cb4014ca:notes/z132/ISLAND.md`
(the only lane file in `471e59584..0cb4014ca` belonging to ISLAND; no scripts/data shipped). Upstream read, not rederived:
LAST §8 at `036f59453`, PUSH §§1,5–6 at `1a8d3708c`, SHOULDER §§2–3 at `6ae1bf278`.

**Verdict: ACCEPT-WITH-FIXES (minor: wording, label and scope; no mathematical error found).**
**Triage: BARRIER-SCOPED is acceptable; better merged into the existing LAST §8 FRONTIER §6 line (same root cause), or
NULL. STATUS delta none — agreed.** No CLAIMED proof, no major flaw.

## 1. What was checked line by line (all PASS)

Setup and (1). Rederived `k|v+αaz²` for both types (II: multiply `k|p+4Fa²z²` by v, use `4Fav≡p`; I: same with an
extra p) and the identity (1) by the common denominator `pFavc`: numerator `pc+v+αaz²=c(p+k)=4Favc`. Matches LAST (10).

Construction. `m≡11 (20)`, `m|5p+1` ⇒ `5∤m`, `p∤m`; `d≡2 (4)` since `5p+1≡2 (4)` (p≡1 (4) suffices) and m odd;
`G=(m+y²)/20` integral; `(y,5G)=1` from `y²≡9 (20)` and `(y,m)=1`. `k=4x−p=(1+dy²)/5=(py²+4G)/m`, `k≡3 (4)`
(checked mod 8: `k≡5(1+d)`). Lift data `T=p,F=G,a=d,v=1,z=y,c=5`: `a=(dy,d)=d` ✓, `5k=1+dy²` ✓, denominators
`x, 5px, 5pG/y²` ✓. All of (4) verified, including `d>5p/m≥50000m⁴U⁴/A` from (2).

§2 same x. Congruences `I: k|Av−4Gaz²`, `II: k|v+az²` (via `pA≡−4G`); equality in I impossible mod 4; the two
alternatives per type; `Fa²≤(x/v)²`; I: `1+4Fa²z²≤1+16C²A²U²<k`; II: `|Fa²z²A−G|<k` ⇒ `A|G` contradiction (needs
`y>1`, given). Other alternatives: `Fv≤x/a≤4CGU²` ⇒ `Fv²≤16C²G²U⁴`; `xA≡−G (k)`; dividends
`Fv²A²+4G²z²` (I, positive, `<k`) and `Fv²A−Gz²` (II) — sizes `≤m⁴U⁴/25+4G²U²<pA/m≤k` ✓. Equality ⇒ `y|z`,
`Fa²z²=Gd²A`, `Fac=(x+Fa²z²)/k=5Gd(1+dA)/(5k)=5x` ✓. Minimum exactly y ✓ (every z<y≤U is covered).

Two-unit criterion. Standard (`X=gt,Y=gr`, `(r,t)=1` ⇒ `rt|N`, `h|M(r+t)`, `(h,M)=1`); converse denominators
`N(r+t)/(th)`, `N(r+t)/(rh)` ✓. `(k,px)=1` (k<p; common factor of k and x divides p). Map of a split to a debt-one
lift: `F=x/(rt),u=r`, `4Fu²≡pr/t (k)`, so `k|r+t` ↔ II, `k|pr+t` ↔ I, `a=(r,rt)=r`, `z=1` ✓. Hence x in no ES
solution ⇔ no debt-one lift — **replayed numerically as an exact equivalence** (§3, 0 mismatches in 1194 cases incl. 22
where x is in a solution).

§2 second slot `5px`. `n=20Gd−1=5p+dA`, `p∤n`. I: `nv=p(c+az²)` impossible (`v≤x′<p`) ✓. II: `nv=pr+tz²`,
`rtw=5Gd`, `n|Adr−5tz²` ✓. (6): `5tz²=dj+i` and `(25Gz²−wrj)d=wri` ✓. `i=0` ⇒ `wt²z²=Gd²A` and
`k′=(p+4wt²z²)/n`; checked `n·(1+dA)/5=p+4Gd²A`, so `k′=k` ✓. `j=0` ⇒ `wt²z²=Ad/20` ✗ ✓. Case `i<0` (forces
`j>0`): `wr|i|≤25Gdz²/(20Gd−1)<2U²` and `d≤wr|i|` ✓. Case `i,j>0`: `wij<(5/4)AU²`, `d≤wri<25GU²·i/j≤50GAU⁴` ✓.
Case `j<0` (forces `i>0`): `Ar=(20Gd−1)|j|+100Gtz²`, `wt|j|<A`, identity `5Gd(A−4wt|j|)=(100Gtz²−|j|)wt` ✓,
odd left factor, `wt≤A` ⇒ `d≤20A²U²+A/(5G)≤21A²U²` ✓. All `≤100GA²U⁴<10m³U⁴<d` ✓. The five sign cases are
exhaustive. z=1 zero-i: `r=5r₀`, `t=Adr₀`, `G=Awr₀²` ✗ ✓. ES-solution reduction: `n/(5px)` reduced, `rt|5x` gives
`r+t≤5x+1<n`, so one factor carries p and one lands in (5) at z=1 with `w=5x/(r′t)` ✓.

§3 rational slot. Only the third slot can be nonintegral ✓; `4/p−y²/(5pG)=m/(5pG)` reduced ✓; `rt|5G` excluded by
`m>10G` ✓; `m|r−5t` from `5p≡−1 (m)` ✓; `r>5t`: `0<r−5t<m` ✓; `r<5t`: `i≤2`, `t>2G`, `r≤2`, `5G/t∈{1,2}` ⇒ `5|t`,
then `−r≡11i≡i (5)` impossible for `r,i∈{1,2}` ✓; `r=5t` ⇒ `(r,t)=(5,1)` ⇒ the split `(5px, x)` (I recomputed:
`N(R+T)/(Th)=5pGd`, `/(Rh)=Gd`) ✓. Genuinely no debt cutoff and no use of (2) — consistent with the replay (never failed,
even at tiny p). Cross-slot cases (x as second slot: p∤x; 5px as direct: too large; either as third: integral solution)
✓. **Theorem correct as stated.**

## 2. Independent replay (exact, complete for the stated claim at each instance)

Scratch `mktemp -d` (`/tmp/island_rev.AACOOq`), `uv run --offline --no-project --with sympy`, `ulimit -v 2000000`,
one process, each run <45 s. The checker does **not** follow the note's proof: at given `(p,m,y,U)` it enumerates
(a) every lift at the level `k` with `z≤U`, both types, `(z,v)=1`, (b) every two-unit split of `k/(px)`, (c) every split of
`n/(5px)` and every lift of either type with `Fac=5x`, `z≤U`, `0<k′<p`, `(z,v)=1`, (d) every split of `m/(5pG)`; it
asserts identity (1) by `Fraction` on each triple found. A vertex shares a denominator with another iff one of (a)–(d) is
nonempty beyond the original (third-slot coincidences of the integral denominators reduce to (b),(c)).

* **Within (2): 0 failures in 30 instances**, minimum debt exactly y in all: `(m,y,U)=(11,3,3)` at 4 p≈1.46e10;
  `(31,3,3)` 4 p≈2.7e12; `(31,3,5)` 4 p≈2.1e13; `(71,7,7)` 4 p≈8.9e14; `(131,7,11)` 4 p≈1.2e18; composite
  `m=231=3·7·11`, `y=13,U=13`, 4 p≈1.2e18 (tests that primality of m is not needed); and a PUSH-§5.1 tower instance
  `m=1091` (prime), hard classes 1 and 121 mod 840, `p≈2.1e24`, `11|d/6`, `U=⌊√m⌋=33`, **both** `y=3` and `y=33=3·11`
  isolated at the same p. (Also 4 instances outside (2), `(71,3,8)` at 4e15: still isolated.)
* **Sensitivity (outside (2)):** sweep of all `m≡11 (20)` below 400, all admissible y, `U∈{y,3y}`, primes `p≡1 (8)`
  below 6e4: 1194 cases, failures `samex` 132, `second` 7 (e.g. `p=16993,m=51,y=7,U=21`, shared `5px` at z=13),
  `x∈ES` 22, `5px∈ES` 0, `rational` 0. So the checker detects each integral-slot failure mode, and (2) is far from sharp.
* **Genericity probe (my addition, relevant to triage):** random direct levels at five `p≡1 (8)` near 1e7, `U=6`:
  138 levels with minimum debt in `[2,6]`; **78 (57%) were isolated** under the same strict test (third slot tested by
  "no other split at all", an over-count of edges). Isolation of an unpaid minimum is thus the typical behaviour of LAST's
  exact-equality graph, not a feature special to the PUSH/SHOULDER vertices; ISLAND's value is that it is *proved* for
  every member of those families.

Not checked: upstream supply (PUSH §§2–6, SHOULDER §§2–3 GRH/BV estimates) — taken as given per brief; no Lean; no
sweep beyond the listed instances; the genericity probe is a small sample at small p.

## 3. Applications (§4) and scope

* **PUSH §5.1 tower.** m prime gives `(y,m)=1`; `y=3a`, a odd, `a≡1 (5)` ⇒ `y²≡9 (20)`; `y<√m=U`; (2) becomes
  `m⁷≤9p/10⁴`, true for `m≤p^.124` at large p ✓. Also fine for §5.2 (`m≤Y^.12`) and §5.3 (`m≤Z₂`). The extension to the
  H vertex (PUSH §5.1 "if (4) also holds") holds pointwise too.
* **SHOULDER.** `H≡3 (10)` ⇒ `H²≡9 (20)`; `(H,m)=1` imposed; `H<17X<32X≤√m`; (2) at `U=H` is `m⁵H²≤p/10⁴`,
  exponent `.78+.10<1` ✓. U could be raised to about `p^{(1−.78+.1)/4}=p^{.08}` at the top of the m range — optional.
* The reserved `19 (20)` exit is just PUSH §6's classical payment; ISLAND correctly adds nothing to its supply.

## 4. Required fixes (by location)

1. **§4, sentence "need not use a single common-denominator move".** The theorem gives the stronger and clearer
   "cannot use any": at bound `U=√m` none of these vertices (including 3's) shares a denominator with any vertex, so
   the chain's moves and the final payment are not edges of the LAST graph. Say so, with the U.
2. **§0 Label, §4 applications.** "relative to the indicated supply results" must name the conditionality: the
   SHOULDER entry `(m,H)` and the PUSH §5.1 H-branch exist only under SHOULDER §0 / PUSH §2 inputs (Dirichlet GRH, GRH
   prime-character bounds, MESH …); §5.2–5.3 populations are BV-relative. Add: isolation itself is unconditional at any
   given admissible `(p,m,y,U)`.
3. **§0 Result.** "link by whole-credit transfers" invites reading as graph edges; write "are joined by PUSH's
   full-credit transfers, which are not edges here". "arbitrarily many" → "`(log p)^{log 2−o(1)}`" (PUSH §5).
4. **Theorem statement (§1).** Make the U-dependence explicit: isolated in LAST's graph at every bound U with
   `y≤U` and (2); note §3 needs neither (2) nor U.
5. **Priority/novelty (§0 or §2).** PUSH §5.1 already states "each such x is sterile by the debt-one test"; the
   two-unit-fraction criterion is classical. Credit both; the new content is the same-x rigidity for `z≤U`, the
   `5px` slot and the rational slot.
6. **Triage line/§4 last paragraph.** Add one sentence that exact-equality isolation is common for generic unpaid minima
   (cf. §2 genericity probe here), so ISLAND is a rigorous instance on these families, not evidence of special structure.
   Merge its FRONTIER §6 line into LAST §8's.
7. **Form.** Links `PUSH.md`, `LAST.md` do not resolve on this branch (files live on other lane branches); keep the
   commit pins and ensure they land together, or point to `git show <sha>:…`.

Optional: the `(6)` identity and the `i=0` ⇒ `k′=k` check deserve one displayed line each
(`n(1+dA)/5=p+4Gd²A`); "Equivalently a split as in (5) at z=1 … x′=x at i=0" is confusing right after showing i=0 is
impossible at z=1 — delete or reword.

## Appendix: core checker (`chk.py`, condensed from the version run; same logic, asserts trimmed)

```python
from sympy import factorint, isprime, divisors
from math import gcd
from fractions import Fraction as Fr
def splits(h, N):  # all {X,Y}: 1/X+1/Y=h/N, (h,N)=1
    out=set()
    for r in divisors(N):
        for t in divisors(N//r):
            if gcd(r,t)==1 and (r+t)%h==0:
                out.add(tuple(sorted((N*(r+t)//(t*h), N*(r+t)//(r*h)))))
    return out
def check(p,m,y,U):
    d=(5*p+1)//m; G=(m+y*y)//20; x=G*d; k=4*x-p; A=y*y
    tri=(Fr(x),Fr(5*p*x),Fr(5*p*G,A)); bad=[]; minz=None
    for F in divisors(x):                      # (a) same x, z<=U, both types
        for a in divisors(x//F):
            v=x//(F*a)
            for z in range(1,U+1):
                if gcd(z,v)!=1: continue
                for T,al in ((1,p),(p,1)):
                    if (T+4*F*a*a*z*z)%k==0:
                        c=(v+al*a*z*z)//k
                        t3=(Fr(x),Fr(p*F*a*c),Fr((p//al)*F*v*c,z*z))
                        assert sum(1/q for q in t3)==Fr(4,p)
                        minz=z if minz is None else min(minz,z)
                        if sorted(t3)!=sorted(tri): bad.append(('samex',F,a,z,T))
    if splits(k,p*x): bad.append(('x_in_ES',))  # (b)
    n=20*x-1
    if splits(n,5*p*x): bad.append(('5px_in_ES',))  # (c)
    for w in divisors(5*x):                    # (c') lifts with Fac=5x, z<=U
        for t in divisors(5*x//w):
            r=5*x//(w*t)
            for z in range(1,U+1):
                if (p*r+t*z*z)%n==0:
                    v=(p*r+t*z*z)//n; xp=w*t*v
                    if 0<4*xp-p<p and gcd(z,v)==1:
                        t3=(Fr(xp),Fr(5*p*x),Fr(p*w*v*r,z*z))
                        if sorted(t3)!=sorted(tri): bad.append(('second',w,t,r,z))
                if (p*(r+t*z*z))%n==0 and p*(r+t*z*z)//n<p: bad.append(('secondI',))
    other=[s for s in splits(m,5*p*G) if s!=tuple(sorted((x,5*p*x)))]  # (d)
    if other: bad.append(('rational',other[:3]))
    return dict(minz=minz,bad=bad,cond2=m**5*U**4*10000<=p*A)
```
