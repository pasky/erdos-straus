# Hostile review B — `notes/z133/NONLOCAL.md` at `ecd953303`

Reviewer: Claude Opus (Pi side agent z133-rnonlocalb), cross-lab hostile review of Astra work.
Object: `git show ecd953303:notes/z133/NONLOCAL.md`; `git diff e8a64ac87..ecd953303` touches only that note
(+58/−4: §0 Result/Extension/Label, F4 screen row, new §3, new §4, Small controls, rewritten Gap). No scripts, no data.
§§1–2 were reviewed at `e8a64ac87` in `data/z133/xreview/REVIEW_NONLOCAL_OPUS.md` (ACCEPT-WITH-FIXES); here they are
re-read only where the diff touches them.

**Verdict: ACCEPT-WITH-FIXES.** No mathematical error found in §3 or §4; every identity and exponent was re-derived
by hand, and the small controls were replayed exactly. The fixes are about scope and form. The most substantive one is
F-N1: the payment corollary of §4 has a one-line elementary proof with a better exceptional set at every K.
**Triage: NULL agreed. STATUS delta: none agreed.** There is no CLAIMED proof, and no claim of ES for any family.

## 1. What the new text claims

* **§3** (PROVED rel. Weil/Burgess moment and the divisor bound). Take `p^{1/2+10ε}≤K≤p^{1−10ε}` and `H=⌈p^ε⌉`.
  Outside `O_ε(Kp^{−ε})` levels `k≡3 (4)`, the §2 supply (`≫H/log p` admissible z, both signs) holds simultaneously
  for every `b≤p^ε`, every `d≤p^{−8ε}min(K/√p, p^{3/4}/√K)` with `b|d|X` and `(b,x)=1`. Consequence:
  `W(⌈p²/K⌉)≫p^{1−ε}/K`.
* **§4** (PROVED rel. Erdős–Turán and the van der Corput A-process with the second-derivative test). Take
  `p^{10ε}≤K≤p^{1−10ε}`. Outside `O_ε(Kp^{−δ(ε)})` levels: for every `d|X` with `d≤kp^{−ε}`, no y has
  `0<ky−px≤d`. As a corollary, no Type I completion at X has `gcd(X,Y)≤kp^{−ε}`.
* **Gap** (Assessment). In §3's d-range the good levels essentially never pay. §2 still does not force `z|E`.

## 2. §3, line by line

All of the following were re-derived by hand.

* **Starts.** `r≡−px/b (k)` gives `k|px+br`, `y₀=(px+br)/k`, `0<y₀−px/k=br/k<b` ✓. `ky₀≡br (p)` gives
  `r/k≡y₀/b (p)` ✓. The sum `Σ_{j<J}χ(r+kj)=χ(k)Σ_{j<J}χ(u+j)` with `u=r/k`, so the "start" is a point of F_p ✓.
  `r+kj≤4Kp^ε<p`, so there are no zeros ✓.
* **m bound.** y₀ lies in a window of width `≍p²/(DK)` (plus b), so `|m|≪p/(DK)`. This needs `b≪p²/(DK)`, which
  holds ✓. When `p/(DK)<1/C` there is no nonzero m, so "≪p/(DK) nonzero m" is right in all cases.
* **j.** From `(px+br)k′−(px′+br′)k=mpkk′` we get `pj=b(r′k−rk′)` with `j:=xk′−x′k−mkk′`, so `|j|≤4bK²/p` ✓.
  Note that `K²>p` makes the count of j values `≪bK²/p` without a `+1`.
* **m≠0 determinant.** Substitute `x=(k+p)/(4d)`. Then `4dd′j=Akk′+pd′k′−pdk` with `A=d′−d−4mdd′`, and
  `(Ak+pd′)(Ak′−pd)=dd′(4Aj−p²)` ✓ (expanded by hand; also checked numerically, §4 below). `A≠0` because
  `4|m|dd′>|d′−d|` ✓. The right side is nonzero because p² is odd, so `4Aj≠p²`. The note says only "nonzero and of
  polynomial height"; the parity reason should be stated. The count `D²·p/(DK)·bK²/p=bDK` ✓.
* **m=0.** `j=4axx′−px+px′` and `(4ax+p)(4ax′−p)=4aj−p²` ✓. For `a≠0`, x and x′ have `p^{o(1)}` choices. Then d
  lies in an interval of length `K/(4x)≍KD/p`, and `d′=d+a`, so the case costs `p^{o(1)}bD(K²/p)(1+KD/p)` ✓. For
  `a=0`, `j=p(x′−x)` with `|j|≪bK²/p≤p^{1−19ε}<p`, which forces `x=x′`, then `k=k′`: these are diagonal entries,
  `≤Kp^{o(1)}` ✓.
* **(7) second inequality.**
  * `KD≤K²p^{−1/2−7ε}` follows from `D≤p^{−7ε}K/√p` ✓.
  * `D²K³/p²≤K²p^{−1/2−7ε}` follows from `D≤p^{3/4−3.5ε}/√K` ✓.
  * The diagonal term `K≤bK²p^{−1/2−7ε}` holds because `K≥p^{1/2+10ε}` ✓.
  * The dyad range is nonempty, since `min(…)p^{−7ε}≥p^{3ε}` ✓.
* **Moment.** `Σ_u|Σ_{j<J}χ(u+j)|^{2s}≪_s pJ^s+√pJ^{2s}`. Threshold `Hp^{−c}`, `J≤2H`: the number of bad u is
  `≪p^{2sc}(pH^{−s}+√p)≪p^{1/2+2sc}` ✓. The note's "H^s≥p²" is more than needed (`H^s≥√p` suffices). Take the union
  S over the `≤2H` lengths: `|S|≪p^{1/2+2sc+ε}` ✓.
* **(8) Cauchy.** `Σ_{u∈S}N(u)≤|S|^{1/2}(ΣN(u)²)^{1/2}` ✓, which gives `b^{1/2}Kp^{sc−3ε+o(1)}`. Summed over
  `b≤p^ε` (`Σb^{1/2}≤p^{3ε/2}`) and over the dyads, this is `Kp^{−3ε/2+sc+o(1)}`, with `sc≤ε/50+ε²/100`. That is
  `≪Kp^{−ε}` ✓. The note does not show the `Σb^{1/2}` step; it is fine.
* **Sieve transfer.** By the same argument as REVIEW_NONLOCAL_OPUS §3, multiples of t in the block form the initial
  block of the class `r/t (k)`, and `tr_t≥r`. This is exactly the start of the entry `(k, dt, b)` with x/t. `dt|X`
  holds, `b|dt` holds, and `(b,x/t)=1` is not needed, which is why the extension drops it ✓. For `t≤p^ε`,
  `dt≤p^{−7ε}min(…)` ✓. Each `t>p^ε` contributes `≤1+H/t≤2` terms, so in total `τ(x)·O(1)=p^{o(1)}=o(H)` ✓.
* **W bound.** `d=b=1`, `z≤kH≪Kp^ε`, `y≤p²/(4K)+p/4+H≤⌈p²/K⌉`, so `W≫(p/4)/(2Kp^ε)` ✓. The claim "useful vs.
  z108's budget-p bound when Y is sufficiently above p^{5/4}" is right by monotonicity of W:
  `p^{1−ε}/K>p^{1/4}` exactly when `K<p^{3/4−ε}`. So §3's W statement is informative only for
  `K∈[p^{1/2+10ε},p^{3/4−ε}]`. The note should say this explicitly (F-N4).

**§3 verdict:** correct as stated.

## 3. §4, line by line

* **Reduction.** `d|X` holds exactly when `k≡−p (4d)`. This forces `k≡3 (4)` iff `p≡1 (4)`; the statement is vacuous
  otherwise, which is fine. A charge `0<ky−px≤d` means `{px/k}∈[1−d/k,1)⊂[1−d/K,1)` ✓.
  `f(k)=p²/(4dk)+p/(4d)` ✓.
* **Derivatives.** In progression units, `|g^{(r)}|≍_r hp²d^{r−1}/K^{r+1}=FN^{−r}` with `F=hp²/(4dK)` and `N=K/d`.
  The ratio is bounded by `2^{r+1}` over the range ✓. The choice `r=⌈log F/log N+1/2⌉` puts `FN^{−r}` in
  `(N^{−3/2},N^{−1/2}]` ✓. `F/N=hp²/(4K²)≥p^{20ε}/4` gives `r≥2` ✓. `F≤p^{2+ε}` and `N≥p^ε/2` give `r≪1/ε` ✓.
* **Differencing.**
  * After `r−2` A-steps with shifts `q_i≤N^{1/(8r)}`, the iterated differenced phase has
    `G''≍(∏q_i)FN^{−r}∈[cN^{−3/2},CN^{−3/8}]` ✓.
  * The second-derivative test gives `Nλ^{1/2}+λ^{−1/2}≤N^{13/16}+N^{3/4}` ✓.
  * Weyl–vdC gives `(|S|/N)²≪N^{−1/(8r)}+max_q|S_q|/N` ✓.
  * Unwinding, `δ₀≈(8r·2^{r−2})^{−1}`. This is positive but super-exponentially small in 1/ε, with interval loss
    `rQ=o(N)` ✓.
  * For `r=2` no differencing is needed: the bound is `N^{3/4}` ✓.
* **Erdős–Turán.** The bound is `N·d/K+N/H′+Σ_{h≤H′}|S_h|/h` with `H′=p^ε`. The main term `Nd/K≈1/4` is
  `≤2Np^{−ε}` because `d≤2Kp^{−ε}` ✓. Summing `(K/d)^{1−δ₀}` over `d≤2Kp^{−ε}` gives `≪Kp^{−εδ₀}/δ₀`, so δ can be
  taken as `εδ₀/2` ✓.
* **Corollary.** Write `X=dx`, `Y=dy` with `d=gcd`. Then `n=ky−px`, and `(n,x)=1` because `(k,x)|p` and `p∤x`.
  Also `(n,y)=(p,y)=1` and `(n,p)=1`. Integrality of the third slot gives `n|pdxy`, hence `n|d`, hence `n≤d`, which
  contradicts (9) ✓.

**§4 verdict:** correct. It is a standard almost-all equidistribution argument for `p²/k` along progressions; I did
not search for priority, and the note says "No priority claim".

**Substantive critique (F-N1): the payment corollary does not need §4.** For any row,
`p²+4dn=k(4dy−p)`; this follows from `4dx=p+k` and `n=ky−px`. At payment, `d=ne`, so `k | p²+4n²e`. The number of
levels k (any K, any p) carrying a Type I completion with `gcd(X,Y)=ne≤G` is therefore at most
`Σ_{ne≤G} τ(p²+4n²e)≤G log G·p^{o(1)}`. With `G=2Kp^{−ε}` this is `Kp^{−ε+o(1)}`. That is better than §4's
`Kp^{−δ}` (δ tiny), holds for every K with no band, and uses only the divisor bound. The same identity bounds the
near-misses of (9) elementarily: for each d there are at most `d·p^{o(1)}` bad k, since `k | p²+4dn` with `n≤d`. So
the exponential-sum content of §4 is needed only for near-misses `n≤d`, `n∤d`, at `d≳K^{1/2}`.

The size statement (9) is therefore the genuine content, but it is a size (closeness) obstruction, and closeness is
known not to be the issue (z102 §1: "we need the divisibility, not closeness alone"). The §0 "Extension" sentence and
the Gap paragraph lean on §4 for the payment conclusion. They should cite the elementary bound for payment and
present (9) as the size refinement. A heuristic replay (§4 below) suggests that the true exceptional count in (9) is
`≍Kp^{−ε}`, so §4's `p^{−δ}` is very lossy.

(Possibly also relevant, not checked: Elsholtz–Tao's pointwise upper bound `f(p)≪p^{3/5+o(1)}`, if I recall it
correctly, already bounds the number of k with any Type I completion for `K≥p^{3/5+}`.)

## 4. Independent replay

Scratch dir: `mktemp -d` (`/tmp/tmp.kIvkjP0ZtX`). Run with `uv run --offline --no-project --with sympy`,
`ulimit -v 2000000`, `timeout ≤120`, one process. Each script takes a few seconds. Both scripts are in the appendix.

* **Small controls (`r.py`), exact replay of the note's loop.** Primes 409, 2521, 3361; all `k≡3 (4)`, `d|X`, `b|d`,
  the first five z of (3) with `z<p`, cuts `(b,x)=(x,z)=1` and `χ(Ez)=−1`.

  | p | admissible rows | paid rows `z|E` | distinct paid `(X,Y)` |
  |---|---|---|---|
  | 409 | 1668 | **12** | 9 |
  | 2521 | 15115 | **14** | 6 |
  | 3361 | 21142 | **20** | 13 |

  * The paid-row counts match the note.
  * On every admissible row, 0 failures of: (2); `4XY−p(X+Y)=b²Ez`; identity (4) by Fraction; the reduced numerator
    `z/(z,E)`; `(x,y)=1`; `(n,xy)=1`; `p∤y`; `χ(xy)=−1`.
  * On every paid row: the Type I triple sums to 4/p, and `k | p²+4dn` and `k | p²+4n²e` (F-N1's identity) ✓.
  * **Collisions before the cuts**, grouped by `(b, r/k mod p)`:

    | p | m=0 ordered pairs | m≠0 ordered pairs |
    |---|---|---|
    | 409 | 11162 | 218 |
    | 2521 | 469764 | 2462 |
    | 3361 | 840524 | 3296 |

    Both determinant identities of §3 hold on **all** of them. The `a=0` case holds trivially.
  * Caveat: 409 is not in the six Mordell classes (409 mod 840 = 409; 2521 and 3361 are ≡ 1). The 409 control is
    therefore outside §2's stated hypotheses. That is harmless for an identity check, but it should be said.
* **(9) heuristic sanity (`s.py`).** `p=1000000009` (a Mordell class), `K=50000`, threshold `d≤k/100`, 12500 levels.
  * 99 bad k and 121 bad pairs `(k,d)`, against the random-model expectation `Σd/k=124.8`. Only 3 k have a
    small-gcd payment.
  * This is consistent with (9)'s mechanism and with the exceptional set being `≍Kp^{−ε}`.
  * It is not an asymptotic test (`p^ε=100` is outside every band).

## 5. Form, scope, labels and falsifiers

* **Outstanding fixes from the previous review.** F1–F4 of REVIEW_NONLOCAL_OPUS §5 are still **not applied** at
  `ecd953303`, except that F1's coprimality clause was added:
  * §0 Result still says "just below the square root";
  * the Label does not name the Burgess moment lemma or rational reconstruction;
  * (5) still has no one-k baseline;
  * the Gap still says "one cannot infer";
  * `Review:` is still "none".
* **Label.** "§4 separately relative to Erdős–Turán and van der Corput" ✓. §3 should be listed as PROVED relative to
  the same Burgess/Weil moment plus Cauchy and the divisor bound; PNT is not used in §3.
* **Scope.** "Averages over levels at the same p" is honest. §3 explicitly does not cover all unit classes ✓. §3's
  d-range lies entirely inside §4's (and F-N1's) no-pay zone `d≤kp^{−ε}`. §3 is therefore a pure supply statement
  with essentially no payment potential, and the Gap paragraph should say so plainly rather than "nearly always fail".
* **F4 row.** The controls *do* exhibit Type I solutions at 409, 2521 and 3361. That is consistent with ES; these
  primes are zeros of restricted families, not of ES. Say so, so that a reader does not take "No asymptotic assertion
  is applied" for "no solution found".
* **Small controls.** Commit the script, or inline it with its exact loop. Report distinct `(X,Y)` next to the row
  counts.

## 6. Required fixes, by location

* **F-N1 (§4 "In particular", §0 Extension, Gap).** Add the elementary bound: from `p²+4dn=k(4dy−p)`, payment gives
  `k | p²+4n²e`, so there are at most `Kp^{−ε+o(1)}` such levels at every K. Present (9) as the size refinement,
  needed analytically only for `n∤d` at `d≳√K`. Note that the exceptional set in (9) is heuristically `≍Kp^{−ε}` and
  δ is very lossy.
* **F-N2 (§0).** Apply the outstanding F1–F4 of the previous review. Fill `Review:` with both review files.
* **F-N3 (§3 (7)).** State that `4Aj≠p²` and `4aj≠p²` because p is odd. Note that `H^s≥√p` suffices. Show the
  `Σ_b b^{1/2}` step and the final exponent `Kp^{−3ε/2+sc+o(1)}`.
* **F-N4 (§3 W sentence).** State the informative window `K<p^{3/4−ε}` explicitly.
* **F-N5 (Small controls, F4 row).** Commit or inline the script; give distinct `(X,Y)` counts (9/6/13); flag that 409
  is outside the Mordell classes; say that Type I solutions were found at those primes.
* **Optional.** Label §3's dependence correctly (no PNT there).

## 7. Coverage and what was not checked

**Checked:**
* every display and inequality of §3: starts, the m and j bounds, both determinant factorizations, the three
  collision cases, (7) and its second inequality, the moment, the Cauchy step, the exponent tally, the sieve
  extension and the W bound;
* the §4 chain: reduction, derivative sizes, choice of r, A-process with the second-derivative test, Erdős–Turán,
  d-summation, and the corollary's coprimality;
* exact replay of the small controls (12/14/20) and of the determinant identities on all collisions at 3 primes;
* one heuristic sanity run of (9).

**Not checked:**
* `notes/z132/SEAM.md` §3, the method cited by §4;
* explicit constants in the vdC chain (standard lemmas, assumed);
* priority (almost-all Burgess, and equidistribution of `p²/k` in progressions);
* the exact form of the Elsholtz–Tao bound;
* whether z102/z108 contain other W bounds at budgets `p^{5/4..3/2}`;
* §§1–2 beyond the edited sentences (covered by the previous review).

## Appendix: replay scripts

`r.py`:
```python
import math
from fractions import Fraction
from sympy import divisors, isprime
def chi(a,p):
    a%=p
    return 0 if a==0 else (1 if pow(a,(p-1)//2,p)==1 else -1)
for p in (409,2521,3361):
    pay=0; rows=0; bad=0; paid_set=set(); groups={}
    for k in range(3,p,4):
        X=(p+k)//4; assert 4*X==p+k
        for d in divisors(X):
            x=X//d
            for b in divisors(d):
                E=d//b
                r=(-p*x*pow(b,-1,k))%k if k>1 else 0
                # collision data before cuts
                y0=(p*x+b*r)//k; assert (p*x+b*r)%k==0 and 0<y0*k-p*x<b*k
                groups.setdefault((b,r*pow(k,-1,p)%p),[]).append((k,d,x,y0))
                if math.gcd(b,x)!=1: continue
                for j in range(5):
                    z=r+k*j
                    if z==0 or z>=p: continue
                    if math.gcd(x,z)!=1 or chi(E*z,p)!=-1: continue
                    rows+=1
                    y=(p*x+b*z)//k; assert (p*x+b*z)%k==0
                    Y=d*y; n=b*z
                    assert 4*d*x*y-p*(x+y)==n==k*y-p*x
                    assert 4*X*Y-p*(X+Y)==b*b*E*z
                    rem=Fraction(4,p)-Fraction(1,X)-Fraction(1,Y)
                    assert rem==Fraction(z,p*E*x*y)
                    assert rem.numerator==z//math.gcd(z,E)
                    assert math.gcd(x,y)==1 and math.gcd(n,x*y)==1 and y%p and chi(x*y,p)==-1
                    if E%z==0:
                        pay+=1; paid_set.add((X,Y))
                        Z=p*E*x*y//z
                        assert Fraction(1,X)+Fraction(1,Y)+Fraction(1,Z)==Fraction(4,p)
                        assert (p*p+4*d*n)%k==0 and n*(d//n)==d
                        e=d//n; assert (p*p+4*n*n*e)%k==0
    m0=mn=0; detok=0
    for key,L in groups.items():
        b=key[0]
        for i in range(len(L)):
            for i2 in range(len(L)):
                if i==i2: continue
                k,d,x,y0=L[i]; k2,d2,x2,y02=L[i2]
                assert (y0-y02)%p==0
                m=(y0-y02)//p
                j=x*k2-x2*k-m*k*k2
                if m==0:
                    m0+=1; a=d2-d
                    assert (4*a*x+p)*(4*a*x2-p)==4*a*j-p*p
                else:
                    mn+=1; A=d2-d-4*m*d*d2
                    assert (A*k+p*d2)*(A*k2-p*d)==d*d2*(4*A*j-p*p)
                detok+=1
    print(p, "rows",rows,"paid rows",pay,"distinct paid (X,Y)",len(paid_set),"collisions m=0",m0,"m!=0",mn)
```

`s.py`:
```python
from sympy import divisors, isprime
cls={1,121,169,289,361,529}
p=10**9
while not (isprime(p) and p%840 in cls): p+=1
K=50000; T=100
badk=0; badpairs=0; exp=0.0; payk=0
for k in range(K+(3-K)%4,2*K+1,4):
    X=(p+k)//4; hit=False; ph=False
    for d in divisors(X):
        if d>k//T: break
        x=X//d
        n=(-p*x)%k  # least positive ky-px
        if n==0: n=k
        exp+=d/k
        if n<=d:
            badpairs+=1; hit=True
            if d%n==0: ph=True
    badk+=hit; payk+=ph
print(p,"K",K,"levels",(K+1)//4,"bad k",badk,"bad pairs",badpairs,"heuristic sum d/k",round(exp,2),"k with small-gcd payment",payk)
```
