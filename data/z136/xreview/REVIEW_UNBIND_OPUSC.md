# Hostile cross-lab review C of z136 UNBIND (Opus), target `4d71b5b98`

Target: `git show 4d71b5b98:notes/z136/UNBIND.md` (234 lines). The commit touches only that note; there are no lane
scripts or data in `fe0055107..4d71b5b98` beyond it (the other files in that range are unrelated reviews and exports).
Reviewer: Claude (Opus), independent of the Astra author. This is an internal hostile review, not refereeing.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–6. I checked the core §§3–5 line by line, and
also §2 and the §6 certificate, which I replayed independently. The fixes concern labels, pointers, making the
"proofs, not statements" reuse of ALLOY/OFFSET explicit, constants, and notation. **No CLAIMED proof of ES** and no
major flaw. Proposed triage: **BARRIER-SCOPED** (agrees with the note); STATUS delta none (agrees).

## 1. What was checked, and how

### By hand (line by line)
* **(1) and §1 set-up.** For a Y doubled word, `4Ed²=(p+1/R)²(U+V)²/(4UV)=(p+1/R)²/(1−j²)`, so `D>p²j²`. The
  4/p identities on all three faces check out. So does the doubled-word ↔ funded-root split: the cost satisfies
  `|⌊k/2⌋|+|rem|≤n` when `|k|≤2n`. The "In particular" consequences check out too:
  * `D_min≤2H` gives `j<√2 P/(pK²)≤√2/K²`;
  * payment `D>P²/K²` gives a D ratio greater than `K²/2`;
  * the overlap remark holds because `j=tanh(|log w|/2)` and the log output is half the sum or difference of the log
    arms, so `j(out)≤max j(arms)`. This would allow the bound `1/K` in place of `1/(2K)`.
* **§2 Pell split.** I checked each of the following:
  * x is odd and y even;
  * C=1 gives a smaller unit;
  * the `C=De,F=f` case: the Jacobi product gives `(e/f)(f/e)=(−1/E)=−1`, which contradicts reciprocity since
    `ef≡3 (4)`;
  * the `C=e,F=Df` cut;
  * `Eu²−Dv²=1` forces u even and v odd;
  * a is odd because `D≡3 (8)`;
  * `(a/D)=+1` via `(q/D)=(−D/q)`, so `pa≡−1 (D)`;
  * R is integral, `R≡3 (4)`, `4Ev²=DR²−2pR−1`, `EUV=N²`, `(U,V)=1`, and `0<v<R`.

  For the small-label removal I checked `N=Eac`, `Ec(4a−pc)=pa²+1`, and `4a−pc | p³c²+16`. This costs
  `P^{3/2+o(1)}`, against `H/L²`, which is at least `P^{2−10⁻⁴−o(1)}`. The fields are distinct.
* **§3 (core twist).** I checked:
  * `‖T‖⁶=‖T*T‖³≤tr((T*T)³)`;
  * the path expansion gives `p₁²+p₂²+p₃²=q₁²+q₂²+q₃²`, with the six symbols evaluated at n₁ plus fixed shifts;
  * the tuple count is `P^{4+o(1)}`, and repeated tuples number `P^{3+o(1)}`, giving `P^{5+o(1)}`;
  * for distinct primes, CRT gives one shifted primitive real character modulo a squarefree `m≍P⁶`;
  * Burgess at r=4 gives `N^{3/4}m^{5/64+ε}=P^{3/2+15/32}=P^{2−1/32}` (nontrivial since `N=P²>m^{1/4}=P^{3/2}`). This
    yields (2).
  * For (3): `⟨g,Tf⟩=Σ c_p Cχ(p)`, with norms `√(HL)` and `P√L`, and the supports lie inside `[1,8P²]`. The needed
    inequality is `K²≤P^{1/192−.004}`, which holds in both regimes (under GRH, `K²=P^{.00005}`).
* **§4 (untwisted).**
  * The minor-arc set-up: Dirichlet approximation with `q≤⌈H/Q⌉`, and on minor arcs `Q<q≤H/Q` with `|β|≤1/q²`.
    Vaughan gives `H/√Q` (the `H^{4/5}` and `√(Hq)` terms are dominated).
  * `‖W‖₄⁴≤Σ r₂(n)²≪P²L³`.
  * Hölder (4,2,4) with `‖G1_m‖₄≤sup^{1/2}‖G‖₂^{1/2}` gives `P^{3/2}H^{3/4}Q^{−1/4}=PH·KQ^{−1/4}`. In the GRH regime
    `KQ^{−1/4}=P^{−.002475}`.
  * The major arcs are disjoint (`H≫Q³`). The F multiplier is `μ(q₀)/(2φ(q₀))` for both `q=q₀` and `q=2q₀` (I
    re-derived this by CRT), the G multiplier is `μ(q)/φ(q)`, and the a-sum `c_q(p²)=μ(q)` since `p>Q`. So each q
    contributes `μ(q₀)/(2φ(q₀)²)` (I re-checked the sign for `q=2q₀`). The singular series is
    `c=∏_{l≥3}(1−1/(l−1)²)=0.6601…` (the twin-prime constant), and this matches the local-density heuristic.
  * The Fourier integral `H/4` and the `H/Q` tail check out.
  * Error budgets: in the log case `Q³K⁸L^{1−B}→0`; under GRH `P^{1.0201}≤P^{1.022}`, and the relative major-arc error
    is `P^{−.948}`.
  * Markov over p, the removal of `p|D` and of prime powers, the division by `L²`, and `D≡11 (16)` from `p²≡1 (16)`
    and `E≡3 (4)` all check out.
* **§5 (removal of balanced payments, the arms, and the exceptional tuples).**
  * *Payments.* On X and S, a p-using payment has ratio at least 2, so `j>1/3`. On S, p-free payments are impossible
    (`U+V≤T+1<R`). The X p-free count is `PL²/K`. On Y: `GUd<(pR+1)/(2R)<p`, `R|GΔ²+1` (re-derived from
    `4GUV≡1`, `V≡−U`), and `(G,d,Δ,R)` determines `U,V,p`. The divisor-mean argument is a Landreau-type grouping on a
    dividend of size `O(W³)`, with one class (G linear) or at most `2^{ω(m)+1}` classes (Δ quadratic). It is sound.
  * *Small labels.* The prime-copy split `Σn_i=e`, `Σi n_i=k` exists for every `|k|≤2e`. The substitution `p→4N`
    keeps `v≡−1 (R)` because `(N,R)=1` on X and Y. `|v−1|≪1/K` holds since `T/P≪1/K`. Clearing denominators gives a
    variable of size at least `K^{1/10}` (the note's `1/20` is conservative). The interval count `O(1+W/K)` and the
    volume `PT` give `PT²L^CK^{−1/20}` with `T=K^{1/100}`.
  * *Large labels.* I read ALLOY §4 and OFFSET §§2–4 at `4d71b5b98`. In ALLOY §4 the only integers that can vanish
    are `4a²d⁴e²h+σc²`, both in the `M=pe/f` frame and in the `r=pa/b` frame. All other eliminated integers are
    `≥3` or nonzero by distinctness, and the proof discards no other tuple. In OFFSET the only possible zeros are the
    `a,e` table entry and `J=0` in §4. Both lead to the same family `h=v²,c=1,d=2vfb` up to swap or inversion. So
    "bound all non-zero tuples" is what those proofs deliver.
  * *Exceptional families.* I re-derived the arms:
    * On X with `M=pe/f`: arms `a²f/(pb²e)=4A₀/(pV²)` and `4A₀/p<2/V≤1/2` (since `V=2` forces `p≡5 (8)`).
    * On X with `r=pa/b`: arms `4A₀p²/V²` and `4A₀`, both at least 4 because `V≤x<p/2`.
    * On Y: arms `V²/(4A₀)` and `1/(4A₀)`. `R|V+1` follows from `V≡±1` and `V³≡−1`, and
      `p=j₀k₀R−j₀−k₀`. A balanced first arm forces `k₀≈j₀²R≫R>T`. The interval count is `P/(Kj₀R)` plus a rounding
      term `P/(Tj₀R)`.

    Equal roots and dual pairs give an arm equal to the paying output. On S, ALLOY §1's diagonal argument does not use
    `r≠1`.
  * *Exponent bookkeeping.* `c₀=2·10⁻⁶` comes from `T^{−.0002}` with `T=K^{1/100}`. With `K=P^{1/40000}`,
    `η≈5·10⁻¹¹`.
* **§1 non-vacuity example.** `V=(p+1)/11≡2 (4)`, `R=V+1≡3 (4)`, `N=V(p+11)/4`, and `4M=11R−1`, so
  `B(r)B(s)B(M)=N`. The arms `≈V/11` and `1/(p+11)` are unbalanced, consistent with part 2. The class `p≡1 (8)` is
  compatible with every hard class mod 840.
* **§6 proof steps.** I checked `(l/R)=(l/p)` for every prime `l|N` (and `R≡7 (8)` when `2|N`), so
  `(UV/p)=(UV/R)=−1`. That gives `p∤d`, `D≡3 (4)` and `(D/p)=−1`. I also checked `z=(DR−p)/(2E)`, `Ez²−Dv²=1`, the
  Pell lift `x=2Ez²−1`, and the paid-row reduction `k=4GUt−p=(4GU²+1)/R`, `kV=pU+t`, `0<k<p`.

### Independent replays (reviewer code, scratch `mktemp -d`, `ulimit -v 2000000`, single process, each run under 5 s)
1. **Author's §6 script, verbatim.** It reproduces `(48,471),(37,336),(23,43)` in 1.0 s.
2. **Reviewer §6 engine, written independently** (Miller–Rabin plus Pollard ρ factorisation and a brute-force coprime
   pair enumerator; script in the appendix):
   * `p,D,E` are prime, `p≡169 (840)`, and 43 is the only value `≡3 (4)` in `3..43` with `(D/p)=−1`;
     `E=10093115771≡3 (4)` and `D≡11 (16)`.
   * None of the first 200 convergents of `√(43E)` has norm +1. `x₈₄` has 49 digits, more than `p⁹`. At `R=p⁵`,
     `|z|≤85.99999p³` and `x≤0.0184p⁹`.
   * Extra fact found: the continued-fraction period is 52134 (even, so there is no norm −1, as `E≡3 (4)` requires).
     The log of the fundamental unit is about 6.31·10⁴. So the least label at `D=43` is about `exp(3.16·10⁴)`, far
     beyond `p⁵`.
   * **X and S rows by brute force over every `R≡3 (4)`, `R<p`:** 48 and 23 paid rows, matching the author's
     enumeration (which goes through the Type II/I parametrisation).
   * **Y rows:** 37 rows via the derived map. Each row was verified directly: `GUV=N`, `(U,V)=1`, `R|U+V`; the largest
     is `R=53979791≈0.0013p²`. Independently, brute force over **all** `R<40000` finds 25 Y rows, identical to the
     mapped set below 40000.
   * **Doubled words on all paid rows:** 471, 336 and 43, matching the author. The minimum j is 7949/1197625≈0.00664
     on X, exactly 1/143 on Y, and ≈0.0562 on S. All exceed `1/160=0.00625`; the X margin is thin but exact.
   * **The pair at `R=2831`:** `r≡−s`, `r²≡−M`, `B(r)B(s)B(M)|N`, and the row is in Y.
3. **F4 examples through the full §2 construction** (fundamental unit by continued fractions; 4.5 s in total). For
   `(409,331,41903)`, `(2521,1867,1589327)` and `(3361,331,2824163)`:
   * all are prime, with `D≡11 (16)` and `(D/p)=−1`;
   * the fundamental solution has x odd and y even, and **C=E, F=D** as §2 proves;
   * u is even, v is odd, and `pa≡−1 (D)`;
   * `R≡3 (4)`, `EUV=N²`, `(U,V)=1`, `D=4E−p²`.

   The resulting R have 221, 4545 and 4182 digits (all more than `p⁵`), with `pj≈√D` as (1) predicts.
4. **§4 main-term sanity (not a proof check).** At six primes `p≡1 (8)` in `[3000,3137]` with `H=p²/16`, I computed
   `C(p)/(cH/4)` and the twist ratio:

   | p | C(p)/(cH/4) | Cχ/C | pairs with `(D/p)=−1` |
   |---|---|---|---|
   | 3001 | 0.978 | −0.055 | 239 |
   | 3041 | 0.941 | 0.009 | 221 |
   | 3049 | 1.027 | −0.069 | 261 |
   | 3089 | 0.989 | −0.048 | 252 |
   | 3121 | 0.974 | −0.016 | 245 |
   | 3137 | 0.988 | −0.003 | 248 |

   This is consistent with the claimed constant `c/4`.

### Not checked
* The cited external theorems (Burgess for cube-free moduli, Vaughan, Siegel–Walfisz, GRH prime number theorem in
  progressions) were taken as stated.
* I did not re-derive ALLOY §4's or OFFSET §§2–4's box estimates, constants or log powers. I checked only their
  zero-structure and that no other tuple is discarded; both notes have their own reviews.
* PORCH §4's inequality was taken as stated. Its bound `4p²(p+1)<p⁵` was checked.
* There is no numerical test of part 2 asymptotically, no check of the size of `b₀(A)` or η, and no priority search.
* I did not replay the binary-problem literature (averaged shifted-prime correlations). The note makes no priority
  claim.

## 2. Challenges raised and how they resolve

1. *Is the barrier tautological?* Partly. Since `D>p²j²`, small D forces balance by definition. The note's content is
   (a) small-D launches **exist** at almost all p, which needs the twisted binary problem, and (b) balanced payments
   and arms are **rare**. Part (b) is elementary for payments and reuses ALLOY/OFFSET for arms. The scope sentence
   ("descent in this parameter, not in R, overspend or arbitrary height") is honest. The strength is modest: the gap
   is a polylog factor unconditionally, and only `P^{1/20000}` in D under GRH. BARRIER-SCOPED is right, not
   BARRIER-BROAD.
2. *Does part 2 silently use ALLOY outside its scope?* Yes, in two places, but harmlessly.
   * ALLOY's (1) forbids the root 1. The arguments of §1 (S diagonal) and §4 never use `r≠1`; when `r=1`, the large
     variable passes to the other root. I checked this.
   * ALLOY's theorem excludes (4) at R, whereas UNBIND needs the tuple-level version. The proof supplies it, as
     checked above.

   Both reuses should be stated in the note (fix F2).
3. *Could OFFSET discard rows wholesale?* OFFSET §2's sentence "since the escape depends only on N and R, this also
   covers the other vanishing entries" reads as if it might. However, the only other vanishing entries are the
   swapped or inverted images of the same `a,e` zero, and `J=0` reduces to it. So only zero tuples go uncounted.
   UNBIND treats every zero tuple (a superset), so there is no gap.
4. *Twist sign versus Burgess range.* The worry was that one modulus of size P⁶ and an interval of length P² might be
   outside Burgess's range. It is not: Burgess at r=4 needs `N≥m^{1/4+ε}`, here `P²>P^{3/2}`, and the modulus is
   squarefree. The saving 1/32, hence 1/192, is correct.
5. *Is the §6 margin at 1/160 robust?* It is exact: the minimum is 7949/1197625, which exceeds 1/160, and two engines
   agree on the counts. The Y row set relies on a hand-proved reduction plus the X enumeration. Brute force below
   `R<40000` agrees with it, but Y rows between 40000 and `p²+1` are covered only by the proof, not by brute force.

## 3. Required fixes (by location)

* **F1 §0 Label.**
  * Add PORCH §1: it supplies the launch that makes the minimum in (1) exist, and §1 cites it.
  * Add Mertens (used in the τ^J-mean in §5) and the fixed-progression PNT (used for the soluble-prime remark).
  * Label §6 **CERTIFIED**, with the engine named (integer Python) and independent coverage recorded as "reviewer
    engine C: X/S brute force, Y map plus brute force for R<40000, all doubled-word counts". Replace "author replay
    only".
  * Update `Review:` with this report.
* **F2 §5 "Large labels".** Add two sentences:
  * the zeros left uncounted are exactly ALLOY §4's `4a²d⁴e²h+σc²` (both p-placements) and OFFSET's `a,e` entry and
    `J=0`, and no other step discards a tuple or a row;
  * ALLOY's `r≠1` scope restriction is not used by its §§1,4 arguments, which is why the rational 1 is admitted here.
* **F3 §5 opening.** State `c₀=2·10⁻⁶`, from `T^{−.0002}` with `T=K^{1/100}`. Consequently
  `b₀(A)≍(A+C)/c₀` is huge, and the GRH-regime η is about `5·10⁻¹¹`. This is not an error, but readers should see how
  weak the quantitative form is.
* **F4 pointers.** The PORCH (`a02d66486`) and CONE (`21d84f90d`) pins are **not ancestors** of `4d71b5b98`, so
  `notes/z136/PORCH.md` and `CONE.md` dangle on this branch. They exist on current main, so this resolves on rebase;
  confirm at export.
* **F5 notation (recommended).**
  * The letter T denotes both the operator in §3 and the label cutoff in §5.
  * C denotes the Pell factor, the log exponent and C(p).
  * H clashes with CONE's reserve H.
  * The §6 code reuses P and Q for continued-fraction state.
  * a and D are reused locally.

  Rename or flag these.
* **F6 §0 form (recommended).** `Result:` should be one sentence (AGENTS §2); move the 200929 and GRH clauses to the
  body.
* **F7 optional strengthenings.**
  * The overlap remark holds with `1/K` in place of `1/(2K)`.
  * The small-label exponent `1/20` can be `1/10`.
  * §6 can add that the least label at D=43 is about `exp(3.16·10⁴)` (period 52134).

## 4. Triage

BARRIER-SCOPED, which goes to one FRONTIER §6 line, merged with the CONE/PORCH root cause ("minimum-D Y launches are
too balanced to pay") if one exists. STATUS delta: none. There is no claim about ES, an almost-all-p ES result, or a
relaxation record. ES remains open.

## Appendix: reviewer §6 engine (condensed from the script as run; same logic, loops folded)

```python
import math, random
from fractions import Fraction
random.seed(1)
p=200929; D=43; E=(p*p+D)//4
def mr(n):
    if n<2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%q==0: return n==q
    d=n-1; s=0
    while d%2==0: d//=2; s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def rho(n):
    if n%2==0: return 2
    while True:
        c=random.randrange(1,n); f=lambda x:(x*x+c)%n
        x=y=random.randrange(2,n); d=1
        while d==1: x=f(x); y=f(f(y)); d=math.gcd(abs(x-y),n)
        if d!=n: return d
def fac(n,out=None):
    out={} if out is None else out
    if n==1: return out
    for q in (2,3,5,7,11,13):
        while n%q==0: out[q]=out.get(q,0)+1; n//=q
    if n==1: return out
    if mr(n): out[n]=out.get(n,0)+1; return out
    d=rho(n); fac(d,out); fac(n//d,out); return out
def coprime_pairs(f,mult):
    pairs=[(1,1)]
    for q,e in f.items():
        pairs=[x for U,V in pairs for x in [(U,V)]+[(U*q**i,V) for i in range(1,mult*e+1)]+[(U,V*q**i) for i in range(1,mult*e+1)]]
    return pairs
def has_payment(R,f): return any(U<V and (U+V)%R==0 for U,V in coprime_pairs(f,1))
X=set(); S=set()
for R in range(3,p,4):
    fx=fac((p+R)//4); fx[p]=fx.get(p,0)+1
    if has_payment(R,fx): X.add(R)
    fT=fac((R+1)//4); fT[p]=fT.get(p,0)+1
    if has_payment(R,fT): S.add(R)
Ybf={R for R in range(3,40000,4) if has_payment(R,fac((p*R+1)//4))}
Y=set()
for k in X:
    x=(p+k)//4
    for G in (g for g in range(1,x+1) if x%g==0):
        y=x//G
        for U in (u for u in range(1,y+1) if y%u==0):
            t=y//U
            if (p*U+t)%k or (4*G*U*U+1)%k: continue
            R=(4*G*U*U+1)//k; V=t*R-U
            if V>U and (p*R+1)%4==0 and G*U*V==(p*R+1)//4 and math.gcd(U,V)==1 and (U+V)%R==0: Y.add(R)
# then: for each row, all coprime (U,V), U<V, UV|Z^2, R|U+V; count and min (V-U)/(V+U)
# output: X 48, S 23, Y 37 (brute<40000: 25, equal); words 471/336/43; min j 7949/1197625, 1/143, 21369/380489
```
