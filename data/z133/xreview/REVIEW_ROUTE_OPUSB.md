# REVIEW — z133 ROUTE §§4–7 (Opus B, hostile, cross-lab)

Target: `notes/z133/ROUTE.md` at `42246a4bc` (diff `cd5d25f0f..42246a4bc`: commits `8acdaf591`, `42246a4bc`; only the
note changed — no new scripts or data). Scope of this review: §0 as it concerns §§4–7, the F-screen table, and §§4–7. The
original §§1–3 were **not** re-reviewed (they are used only as citations: §3's box decomposition in §6).

**Verdict: ACCEPT-WITH-FIXES.** No mathematical error found in §§4–7. Every main deduction I checked by hand holds, and
the scopes are honest: §§4–6 are launch-supply / routing statements whose hypotheses (a payment) already solve ES at p,
which the note says (§0 Scope, §6 "Gap"). §7 is a correct scoped exceptional-set barrier. No CLAIMED proof, nothing
master-file-relevant beyond one FRONTIER §6 line. Required fixes are form/precision only.

**Triage agreed:** §§4–6 NULL (partial transfer, no master entry beyond the WAVES line); §7 BARRIER-SCOPED — one FRONTIER
§6 line, preferably **merged** with the BACKBANK §7 line (same root cause: a winning divisor of the rich CUT/BACKBANK
integer must carry a large prime factor generically). STATUS delta: none — agreed.

## 1. §4 dual lock — checked line by line

Setup `16g|b`, `B=b²/(4g)`, `N=p+B`. Since `b=16g a′`, `B=64g a′²`, so `N≡p≡1 mod 8` (all six Mordell classes are 1 mod 8),
hence `m=N/s≡−1 mod 4g` for `s≡−1 mod 4g` ✓.

* Identities: `4x₀=(m+1)v=ms+mB+s+B`, `p=ms−B`, so `k₀=mB+s+2B=v+db²` ✓; `4gv−b²=4gs`, so `p=(4gv−b²)d−v` ✓.
  Directness `k₀<p ⇔ m(s−B)>s+3B`, true as `m≥p^.88` and `s+3B≤4p^.12` ✓; `k₀≡3 mod 4` ✓. For `s<B` indeed `k₀>p`
  (s odd, B even, so `s≠B`) — the "threshold is real" remark is correct.
* `(v,b)=1` and `(v,d)=1` (a common prime would divide p), `(v,2)=1` for g=2 (s odd, B even) ✓. In FREESLOT (1)
  notation `a=d`, debt `h=b`, `c=1`: denominators `x₀`, `pgd=p(m+1)/4`, `pgv/b²` (nonintegral) ✓; `pb²≡−4gv² mod k₀` ✓.
* Lock (HINGE §2 adaptation): `C=x₀/k₀≤gv/b²`, `k₀≥db²≥pb²/(4gv)` ✓. I-test times Y: `k₀|YV−4gv²az²`, nonzero
  since `v²|V|gdv` would force `v|d` ✓. Case split `V≥k₀/(2Y)` or `a≥k₀/(8gv²b²)` covers both types (II gives the stronger
  `V≥k₀/2` or `a≥k₀/(2b²)`) ✓. Case 1: `Fa²≤(2YC)²≤4g²v²`; I excluded by size; II gives `YFa²z²=gv²`, so `b²|g` —
  impossible ✓. Case 2: `FV²≤(x₀/a)²≤64g⁴v⁶` ✓; multiplying by FV and using `x₀Y≡−gv²` gives exactly the displayed
  dividends ✓; I-dividend positive and `O(b⁴v⁶)`, and `b⁴v⁶≪pb²/v` iff `b²v⁷≪p`, true as `v⁷b²≤512p^.96` ✓. Equality
  `YFV²=gv²z²` gives `b²|gz²`, and for `g∈{1,2}` this forces `b|z` (2-adic valuation parity) ✓. So min debt = b.
* Slot check: paid p-slots are `p(n+1)/4` and `p·16gV′h′` with `16gV′h′≥4gp/b` (as `V′=x/b≥p/(4b)`), vs launch
  `(m+1)/4≤gp/b²+1/2` ✓; `m≠n⇔s≠k` ✓; `x₀<p` is not a p-multiple and is excluded as a paid x by the lock ✓.
  With `s=n` the launch label is `m=k`; still `k≠n` since `n≤p^.12<k` ✓.
* First bullet = FREESLOT (2) with `m=s`: `g|(s+1)/4`, `H≤p^.07`, `2p^.06≤p^.061` ✓ (inherited lock not re-proved).
* Minor: "cannot equal both k and n" is true but understated — for `s≤p^.07` one always has `s<k`, so the second bullet
  applies to every s in the overlap regardless of n.

## 2. §5 fixed-p progression theorem — checked

* §5.1: integrality via `4Gh²(p+4Gu²)≡4Gh²p+b²≡0 mod q` ✓; `4GdV=(q+1)k₀−(qk₀−p)` ✓; `qV=ph+db²` ✓; `(V,b)=1` from
  `(b,h)=1` ✓; CHARGE §3 (2) with `R=Gd²b²≤q²b²`, `x₀/k₀≤Q²`, `W=b`: left side `O(Q¹²b⁸)` vs `k₀≥p/Q²` ✓. Distinct q
  give distinct levels (the CHARGE equality case fixes `Gu²=R`, hence q) — the count is of genuinely different levels.
* §5.2: `(G/q)=1` for `q≡−1 mod 4G` by Jacobi reciprocity ✓ (also replayed); classes for different pairs disjoint as
  `Gh²<q` distinct integers ✓; GRH relative error `L²Q^.06/√Q≤L^−.2` for `Q≥L⁵` — this is exactly why the `L⁵` floor is
  needed ✓; twisted character ramified at p ✓; squarefree G-sum `≫log Q`; h Euler product with Markov on `E log h≤2η log Q`
  ✓ (needs `η≤.0075`; "sufficiently small" covers it). `μ≫(log Q)²/log l` ✓.
* §5.3: comparison error `(μ+ΣR_q)^r/Y` by binomial expansion ✓; `E e^{tZ}≤e^{μt²}` for `|t|≤1` (`e−2<1`) ✓; moment
  bound `r!e^r(μ/r)^{r/2}` for `r≤μ` ✓; Markov gives `(4e²r/μ)^{r/2}` ✓; with `r≤.4l/log Q`, `Q^{2.06r}≤X^.824<Y` ✓;
  `r/μ≲.4/(cK³)` ✓; both regimes (`r≥100 log l`; else `(log l)^4/l²` with `r≥80`) give `l^−70` ✓; `r≥80` at `Q=L⁵`
  from `l≥1000 log L` ✓. Bad hits `(b,h)>1`: mean `lμ/T+lQ^{2.06}/Y`, Markov gives `l^−99` ✓. Conclusion `≥μ/4` good
  hits ✓.
* CUT compatibility (rel. CUT §2 (5), correctly labelled): A = CUT's `B=RP=X^{o(1)}≤X^.1` ✓; the "≤17 values of b per q"
  count is right (b>X divides `(m+1)/4≤16X+1/4`, so cofactor ≤16) ✓; `X/(Pl)=|Ω|R/(2^J l)=o(|Ω|/l)` ✓. Not checked: that
  CUT (5) survives `R→4R` (asserted "constant factors"; plausible from CUT's normalized length `1/(64R)`).

## 3. §6 varying-p simultaneous transfer — checked

* Per progression `p=αj+β`: single class of j per pair once `q∤αb` ✓; BV with τ-multiplicities via Cauchy ✓ (moduli
  `4Q^.06≤√Q`); `r≤.02L/log Q` gives `Q^{2.06r}≤P^.0412`, so CRT error `P^{−.039}` on `≥P^.08` indices ✓; `r/μ≈.02/K³` ✓;
  exceptional fraction `exp(−c₂L^{2/3}/(log L)^{1/3})` ✓. Crucially, here `(h,b)=1` is imposed **a priori** (b fixed), so
  there is no polylog "bad hit" loss as in §5 — I checked this is what makes the exp-saving survive.
* Receivers: every Type II payment is `x=Guv`, `k|u+v`, reducible to `(u,v)=1` with `G→Ge²` since `(k,x)=1` ✓. Box
  case 1 (`b₀|uv`, `b₁|G`): multiplicity `τ(uv)τ(u+v)`, `L^{O(1)}` on average ✓. Last case: `(t,v)|(u,v)=1`, so `b₁|tw−u`
  is one class; slope `(4Gut−ε)b₁≤P^5`, nonconstant ✓; `W≫√V≫P^.2125` ✓. Type I (`v≥P^.15`): `Σ_{Gu=A}τ(1+4Gu²)` is
  dominated by SCARCITY (1)'s `w(A)` (take `b=1`), whose second moment is the cited EXTREME bound ✓ (cited, not re-proved).
  Total `P·L^{O(1)}·exp(−c₂…)` ✓. The note correctly insists on log-power, not `P^{o(1)}`, losses — `P^{o(1)}` would
  swamp `exp(−cL^{2/3}…)`. Why the restriction to `b|x` is essential: a union over all `b≤3P^.06` would cost `P^{1.06}`.
* Scope is honest: the receiver is given first; nothing about ES exceptional sets.

## 4. §7 size test — checked

* Smooth-divisor discard: prefix product `U<d≤UY`, `(d,az)=1` (else d's prime divides p), Brun–Titchmarsh with
  `d=P^{o(1)}`, Rankin `s=1/log Y` gives `exp(−l³+O_A(log l))`, absorbing `O(X)=e^l` values of z ✓.
* Main count: D squarefree and `(u,v)=1` give `gcd(D,uv)=ef`, `lcm(D,uv)=Dij | N` ✓ (i may share primes with e; the lcm
  identity still holds). `−pv` class: `(z,Dij)=1` since `(z,N)=1`, `Σ1/φ(z)` over `(X/100,4X)` bounded ✓. `−v` class:
  `(e,fj)=1` so each `d|ei+fj` with `d≪√(DI)` fixes one class of i; `√(DI)≪I` since `I≫X/D≫D` ✓; `O(log³U)` ✓.
  `Σ_D 3^J/D≤(3Σ1/r)^J/J!=exp(−(1+o(1))w(log w)²)` ✓, beating `l^{O(A)}=exp(O(Aw))` ✓.
* Application: `a=4g≤8`, `z=b/(4g)∈(X/8,X/2)`; CUT's planted primes `≤2(10w)^30≤w^40`, count `≫w log w` ✓; for `n≡−1`
  (resp. `−p`) mod b take `(u,v)=(n,1)`, and `N/n≡−p` (resp. `−1`) mod z since `N≡p mod z` ✓ — so both n and N/n carry a
  prime `>exp(l^A)`. The `g=3,7` variant sentence is vague ("signed ratios on x=N/4 at modulus gz²") but the reduction mod
  z makes it correct; not separately checked.

## 5. Required fixes (by location)

1. **§0 form.** Three separate "Result:"/"Label:"/"Scope:" stanzas (two added in this diff) violate the AGENTS §2 one-
   sentence template; condense into one Result sentence with per-section labels, or a labelled list.
2. **§0, §5 sentence:** "many **independent** prime-label launches" → "many **distinct** prime-label launches (distinct
   levels)". Nothing probabilistically independent is proved.
3. **F1 row** still only speaks of §2's launch prime t. Add §§4–5: at an odd square, `N=n₀²+64a′²` (g=1) or `n₀²+2(8a′)²`
   (g=2) has no prime factor `≡−1 mod 4g`, so no s exists; in §5 `(−p/q)=(−1/q)=−1` gives `R_q=0`. Both consistent; say so.
4. **§5 theorem:** "the independently specified class (4)" — (4) also constrains n; say "the b-class `16g|b` of (4)
   (A=16g)".
5. **§6 notation:** the payment's `G,u,v,k,T` (from §3) collide with the launch's `G,h,q` of (7) and with `T=L^100`; rename
   one set. Likewise `Y` (= b² in §4, interval length in §5.3, `exp(l^A)` in §7), `A` (modulus/product/exponent), `L`
   (log p vs log P), `(5)` (ROUTE's exception count vs CUT §2 (5)). Not errors, but they make line-by-line audit costly.
6. **§5 CUT compatibility:** "This last deletion preserves the preceding strict drop" — say which drop (the CUT k₁ lift) and why.
7. Optional: §0 for §6 should mention the Type I (`v≥P^.15`) extension and that Type I with `v<P^.15` is not covered; §4
   overlap remark (item at end of §1 above).

## 6. Independent replay (toy scale; evidence only)

Script (reproduced below; run in a `mktemp -d` scratch dir, `ulimit -v 1000000`, `timeout 45`, one process, <1 s):
* §4 second bullet: 60 random hard-class primes `p∈[8.4·10⁸,8.4·10¹⁰]`, `g∈{1,2}`, `b∈{16g,32g}`, first `s|N` with
  `s≡−1 mod 4g`, `B<s≤10⁵` (**the `s≤p^.12` bound is not enforced** — toy p are far too small for it). Checked all
  identities, `0<k₀<p`, `k₀≡3 mod 4`, II test, coprimalities, the exact `4/p` decomposition, nonintegrality, and by
  **exhaustive** enumeration (both types, all `G|x₀`, `d|x₀/G`, `z≤b`) that the minimum debt is exactly b: **60/60**.
* §5.1: 60 lifts, `G∈{1,3,5,7,15,21}`, `h∈{1,3,5,7}`, first split `q≡−1 mod 4Gh` above 50, least admissible `b≤60`:
  identities, `(V,b)=1` and exhaustive minimum debt = b: **60/60**.
* `(G/q)=1` for `q≡−1 mod 4G` prime, 9 odd squarefree G: 959/959.

Not checked numerically: any GRH/BV/Brun–Titchmarsh estimate, the moment-method constants, CUT §2 (5) and its `4R`
variant, the SCARCITY/EXTREME second moment, FREESLOT's inherited lock, §§1–3, and onset (none claimed). Asymptotic
ranges are astronomically beyond any replay. Priority not checked (none claimed).

<details><summary>replay script</summary>

```python
import random, math
random.seed(133)
def isprime(n):
    if n<2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%q==0: return n==q
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in(1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def factor(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1 if d==2 else 2
        if d>2_000_000: break
    if n>1:
        assert isprime(n) or n<4e12, n
        f[n]=f.get(n,0)+1
    return f
def divisors(n):
    ds=[1]
    for q,e in factor(n).items():
        ds=[d*q**i for d in ds for i in range(e+1)]
    return sorted(ds)
def mindebt(p,x,cap):
    """min debt over both types, all G|x, u with debt<=cap; return (debt,type,G,u) or None"""
    k=4*x-p; best=None
    for G in divisors(x):
        y=x//G
        for d in divisors(y):
            for z in range(1,cap+1):
                if math.gcd(z,y//d)!=1: continue
                u=d*z
                for T,ty in ((p,'II'),(1,'I')):
                    if (T+4*G*u*u)%k==0:
                        if best is None or z<best[0]: best=(z,ty,G,u)
                if best and best[0]<=z: break
    return best
hard=[1,121,169,289,361,529]
stats={'s4':0,'s4lockok':0,'s4fail':[], 's51':0,'s51ok':0,'s51fail':[],'recip':0}
# Section 4, second bullet (s>B), toy sizes (p^.12 bound not enforced)
tries=0
while stats['s4']<60 and tries<20000:
    tries+=1
    p=840*random.randrange(10**6,10**8)+random.choice(hard)
    if not isprime(p): continue
    g=random.choice((1,2)); b=16*g*random.randrange(1,3)
    B=b*b//(4*g); N=p+B
    assert (b*b)%(4*g)==0
    for s in divisors(N):
        if s<=B or s%(4*g)!=4*g-1 or s>10**5: continue
        m=N//s; assert m%(4*g)==4*g-1
        v=s+B; d=(m+1)//(4*g); x0=g*d*v; k0=4*x0-p
        assert k0==v+d*b*b and 0<k0<p and k0%4==3
        assert p==(4*g*v-b*b)*d-v
        assert (p+4*g*(d*b)**2)%k0==0  # II test
        assert math.gcd(v,g*b)==1 and math.gcd(v,d)==1
        assert (p*b*b+4*g*v*v)%k0==0
        assert (p*g*v)%(b*b)!=0
        # denominators: 4/p = 1/x0+1/(p g d c)+1/(p g v c / b^2)? check with c=1 rational
        from fractions import Fraction as F
        c=(v+d*b*b)//k0; assert c==1
        assert F(4,p)-F(1,x0)-F(1,p*g*d*c) == F(b*b,p*g*v*c)
        stats['s4']+=1
        md=mindebt(p,x0,b)
        if md and md[0]==b: stats['s4lockok']+=1
        else: stats['s4fail'].append((p,g,b,s,md))
        break
# Section 5.1 lifts
tries=0
while stats['s51']<60 and tries<200000:
    tries+=1
    p=840*random.randrange(10**6,10**8)+random.choice(hard)
    if not isprime(p): continue
    G=random.choice((1,3,5,15,7,21)); h=random.choice((1,1,3,5,7))
    q=None
    for t in range(1,400):
        qq=4*G*h*t-1
        if qq>50 and isprime(qq) and pow((-p)%qq,(qq-1)//2,qq)==1: q=qq;break
    if q is None: continue
    # pick b with q | b^2+4Gph^2, (b,h)=1, b>1
    r=None
    for bb in range(2,q):
        if (bb*bb+4*G*p*h*h)%q==0 and math.gcd(bb,h)==1: r=bb;break
    if r is None: continue
    b=r
    if b>60: continue
    d=(q+1)//(4*G*h); u=d*b; assert (p+4*G*u*u)%q==0
    k0=(p+4*G*u*u)//q; assert 0<k0<p and k0%4==3
    x0=(p+k0)//4; V=k0*h-d*b*b
    assert x0==G*d*V and q*V==p*h+d*b*b and math.gcd(V,b)==1
    stats['s51']+=1
    md=mindebt(p,x0,b)
    if md and md[0]==b: stats['s51ok']+=1
    else: stats['s51fail'].append((p,G,h,q,b,md))
# reciprocity (G/q)=1 for q=-1 mod 4G, G odd squarefree
def jac(a,n):
    a%=n;t=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in(3,5): t=-t
        a,n=n,a
        if a%4==3 and n%4==3: t=-t
        a%=n
    return t if n==1 else 0
for G in (3,5,7,15,21,35,105,11,33):
    for t in range(1,300):
        q=4*G*t-1
        if isprime(q): assert jac(G,q)==1; stats['recip']+=1
print({k:(v if not isinstance(v,list) else (len(v),v[:4])) for k,v in stats.items()})
```
</details>
