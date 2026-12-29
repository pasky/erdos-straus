# REVIEW_PRIMITIVE_OPUSB — hostile cross-lab review of `notes/z131/PRIMITIVE.md` at `a6531d9fb`

Reviewer: Claude Opus (side agent z131-rprimitiveb), independent of other PRIMITIVE reviews. Author: Astra.
Object: `git show a6531d9fb:notes/z131/PRIMITIVE.md` (63 lines). No scripts or data belong to it in
`a0563abc2..a6531d9fb`; the other files in that range are other lanes' notes and reviews and were not reviewed.
Interface read: `notes/z129/CHARGE.md` §§1, 3 (I did not re-prove it; earlier reviews cover it).

**Verdict: ACCEPT-WITH-FIXES.** The Lemma of §1 is correct as stated. I checked every step by hand (details in §1 below).
The deterministic algebra of "Use" is correct, and so is its plug-in to the CHARGE §3 unrestricted lock. The one
substantive problem is the label. "Use" holds only in a *complete CRT model* where the unit digits `n/r_i mod r_i`
are random. For an actual level n nothing is proved, and the §0 Label "§1 PROVED" does not say this. A second problem
is an interface constraint the note leaves unstated: D² has to sit inside b. Neither problem is an ES claim, and there
is no CLAIMED proof. **Triage NULL agreed, STATUS delta none agreed.**

## 1. Lemma (primitive arcs): line-by-line

| step | check | result |
|---|---|---|
| D, log D | `⌈10⁴Z⌉` primes ≤ 2Z²⁰ give `log D ≤ (10⁴Z+1)(20 log Z+log 2) ≤ 2.2·10⁵ Z log Z` | ✓ |
| discard primes of M | M ≤ e^Z and primes > Z²⁰, so at most `Z/(20 log Z)` are lost. At least `8000Z+2` remain for the 2m | ✓ |
| code 𝒜 | Ball of radius < m/4: `Σ_{j<m/4} C(m,j) ≤ 3^{m/4}(4/3)^m`. Greedy (GV) gives `|𝒜| ≥ exp(m(log2−log(4/3)−log3/4))`. Replayed constant: `4000·0.13081 = 523.25 > 500` | ✓ |
| μ(E_a) | At most one j per t since λ<1. Translating t by 1 moves j by a, and the gcd condition is invariant mod a. `j↦Mj+e` is a bijection mod a because (a,M)=1, so there are φ(a) good residues and the measure is `λφ(a)/a ≥ λ(1−m/Z²⁰)` | ✓ |
| Möbius | `1[(Mj+e,a)=1]=Σ_{d|a,d|Mj+e}μ(d)`, and `d|Mj+e ⇔ j≡j_d (d)`. With `j=j_d+dj'` the test becomes `(a/d)t ∈ (J+j_d)/d mod 1`, of measure λ/d. The product of the means expands the same way | ✓ |
| two-arc error | Condition on `Bt∈β`. Then `t=(y+k)/B` with k uniform mod B, and `At` runs over a uniform grid of `B/(A,B)` points with spacing `(A,B)/B`. The count in an arc of length ℓ is `ℓB/(A,B)±1`, so the error is `≤|β|(A,B)/B = λ(A,B)/b ≤ λ(a,b)/b`. The note's factor 2 is slack | ✓ (replayed, §3B) |
| code distance | a and b differ in ≥ m/4 pairs, so `b/(a,b)` has ≥ m/4 primes > Z²⁰ and `(a,b)/b < Z^{−5m}`. There are `τ(a)τ(b)=4^m` terms | ✓ |
| second moment | `P(S=0) ≤ Var/(ES)² ≤ 4/(|𝒜|λ) + 8·4^m Z^{−5m}/λ ≤ 4T^{−490}+exp(−(2·10⁴−o(1))Z log Z)` | ✓ (≤ T^{−400}) |
| components | The union has `≤ |𝒜|·D ≤ 2^m D ≤ D²` arcs. The complement has no more components | ✓ (O(D²) is generous) |
| grid count | Points of `x+h/r_i, 1≤h<r_i` in the complement: `≤ r_i T^{−400}+O(D²)`. Divided by `r_i−1` this is `≤ 2T^{−400}+O(D²/r_i)`. Needs `Z(log Z)³ > 4.4·10⁵ Z log Z + 200Z`, i.e. `log Z ≳ 664` | ✓, but see F5 |
| endpoint grid | I is open, I ⊂ [0,2] and `|I| ≥ T²λ ≥ 4λ`. Taking `h=⌈α/λ⌉+1` gives `(hλ−λ,(h+2)λ) ⊂ I`. There are ≤ 2/λ values of h. A shift of x by δ, `|δ| ≤ λ/(10D)`, moves `a(x+U)` by `≤ λ/10` since a ≤ D. An integer shift N of x is absorbed by `j→j+aN`, and the gcd is unchanged | ✓ |
| union bound | `O(D/λ)·O(1/λ)` pairs (grid x, h). For each pair the K miss events are independent, giving `T^{−200K}`. Total `exp(2.2·10⁵ Z log Z + 20Z − 2·10⁷ Z log Z) ≤ T^{−300}` | ✓ |

The CRT independence *inside the Lemma* is simply the hypothesis that the U_i are independent. The Lemma is uniform in x,
so x may depend on all the U_i. That uniformity is the right design, and it is used correctly.

## 2. "Use": algebra and lock interface

All of the following checks hold by hand. The toy replay is §3A.
* **(2) shift formula.** `z'−z ≡ 0 (n/r_i)` and `≡ −2z (r_i)`. So `M̄(z'−z)/n ≡ M̄w/r_i mod 1` with
  `w ≡ −2z_i(n/r_i)^{−1} (r_i)`. The numerator is a unit, hence the shift is nonzero ✓. Replayed: 315/315 (§3D).
* **The model law.** If the digits `n/r_i mod r_i` are independent uniform units, then the U_i are independent and
  uniform on the nonzero fractions. z_i, M and r_i are fixed, and `w ↦ −2z_iM̄w^{−1}` is a bijection on units ✓.
* **Translation to c.** `y=n(x+U_i) ≡ M̄z' (n)`. So `c=May−(Mj+e)n ≡ az' (n)`, which gives `c² ≡ −4pga²` ✓ and
  `c ≡ −en ≡ v (M)` ✓. Moreover `a(x+U_i)−j ∈ e/M+I₀/(Mn) ⇔ c ∈ I₀` ✓. Also `I ⊂ (0,2)`: `e/M<1` and `b/(Mn)<1` ✓.
  `(c,a)=(Mj+e,a)·…=1` uses `(n,a)=1`, from `a|D|F` and `n=4F−1` ✓. Union over the M values of e: `MT^{−300} ≤ T^{−299}` ✓.
* **The level.** `4Gu²=4Fdc² ≡ dc² ≡ −4pga²d = −4pF ≡ −p (n)`, so k is integral ✓.
  `p+k=4F(p+dc²)/n`, hence `x_k=FV` and `nV=p+dc²` ✓. From `n≡3 (4)` and `p≡1 (8)` in all six classes: `k≡3 (4)` ✓.
  `0<k<p` since `4Fdc² ≤ p^{.15+o(1)}` and n ≥ 3 ✓. `(c,V) | (c,p)=1` because `1<c<b<p` ✓.
* **Displayed lift.** `d'=(dc,FV/(ga²))=(dc,dV)=d`, so the credit is `Gd'=F` and the debt is c ✓.
  Squarefree reduction: `(au,x_k/g)=(adc,a²dV)=ad·(c,aV)=ad` ✓. In CHARGE §3 notation `R=g(au)²`, `D_CH=ad`,
  `W_CH=c>1` ✓. In (2), `x/k ≤ n ≤ p^{.05+o(1)}`, `R ≤ F²c² ≤ p^{.15+o(1)}` (the note says .2, which is fine) and
  `W=c`. The left sides are `≤ p^{.7+o(1)}` and `k ≥ p^{.95−o(1)}` ✓. Hence the minimum over both types and all
  credits is exactly c, every minimizer has credit a multiple of gad, and the displayed lift (credit F, a multiple
  of b) is one minimizer. "Pays b" is correct in that sense only (see F4).
* **Primitivity is necessary.** If `(c,a)=q>1` then `D_CH ≥ adq` and the minimum drops to at most c/q. Confirmed in
  the toy (§3A): all 9 non-primitive cases had a strictly smaller minimum.

## 3. Replays (scratch `mktemp -d`, one process, `ulimit -v 2000000`, under 60 s, `uv --with sympy`)

A. **Use algebra and brute-force unrestricted minimum.** 40 random cases with p ∈ (10²³,10²⁴) prime in the six
   classes, g ∈ {1,2,3,5,6,7}, a ∈ {3,5,7,11}, `F=ga²d₀` with d₀ ≤ 5, b=F, s=1 and `c=[az]_n ∈ (1,b)`. Every identity
   asserted in §2 holds. The minimum debt was brute-forced over all G|x_k, d|x_k/G with `(dh,x/G)=d`, h ≤ c, T∈{1,p}.
   * **Primitive cases: 31/31 had minimum exactly c.** Only 5 of them had CHARGE (2) actually satisfied at this size.
     In the other 26 the minimum was still c, so these are consistency checks, not tests of (2).
   * **Non-primitive cases: 9/9 had a smaller minimum.**
   * The minimizer found was the reduced Type II lift `(G=g, d=…a·d₀, T=p)`, consistent with CHARGE.
B. **Two-arc covariance bound.** 400 exact rational computations with A,B < 60 and random arcs. The worst
   `|μ(At∈α,Bt∈β)−|α||β|| / (|β|(A,B)/B)` was 0.83 ≤ 1, so the note's factor 2 is safe.
C. **GV constant:** 523.25.
D. **Formula (2):** 315 random checks, 3 primes each, random M, 0 mismatches.

Not checked: any numerical test of the Lemma at its true scale (impossible, since Z > e^{664}). I did not re-prove
CHARGE §3 (I only checked the interface and the brute-force toy). There is no priority audit, though the argument is a
standard GV code plus second moment and claims no novelty.

## 4. Findings and required fixes

**F1 (required, §0 Label/Result/Scope; "Use" ¶).** The Lemma is a statement about random U_i. In "Use" the U_i are
deterministic functions of the actual n, so the conclusion "there are i, a, j with (1)" is proved only in the
complete CRT model. The body says so ("In a complete CRT model…"). But §0 labels all of §1 PROVED, and the Result line
("covers short intervals…") reads as unconditional. Fix:
* label the Lemma PROVED;
* label the Use algebra plus the lock (given (1)) PROVED rel. CHARGE §3;
* label "(1) holds at an actual level n" as a CRT-model heuristic (EVIDENCE/Assessment at most), and state this in Scope.

**F2 (required, "Use"; falsifier-type).** State that the model cannot be realized by averaging over levels in the
intended setting. b ≥ |I₀| ≥ MnT^{−8} forces `s=F/b ≤ T⁸/M`. If b is prescribed (a debt to be paid), n = 4bs−1 then
has at most T⁸/M = e^{O(Z)} possibilities. The model's probability space has size about `∏r_i ≥ exp(10⁵Z(log Z)⁴)`,
so a T^{−300}-rare failure set cannot be excluded by counting levels. Even with b free, realizing independent digits
by letting `n'=n/∏r_i` run over residues mod ∏r_i needs joint equidistribution with the condition "−4pg is a square
mod n'", which is not proved.

**F3 (required, "Use").** Make the hidden constraints explicit:
* r_i ≥ exp(Z(log Z)³), K ≥ 10⁵ log Z and D²|F (restated from the Lemma). Together with F ≤ p^{.05+o(1)} these force
  `log p ≳ 2·10⁶ Z(log Z)⁴`, so `T=p^{O((log log p)^{−4})}`, and the windows have length `n·p^{−o(1)}`. The guaranteed
  debt is therefore only about MnT^{−8}, not small: this is spacing, not cheap debts.
* `s ≤ T⁸/M` together with `D²|bs` forces q²|b for all but ≤ 0.4Z/log Z of the ~10⁴Z primes q|D. So the multiplier
  bank must already sit in the square part of b. Any multistep use has to manufacture debts b divisible by about D².
  This is the most likely failure point downstream, and it should be stated.

**F4 (minor, last sentence).** "Thus c is the unrestricted minimum and the displayed … lift pays b". Add that the other
minimizers have credit only a multiple of `gad`, which need not be divisible by b. The payment of b is by the
displayed minimizer, not by every minimizer.

**F5 (minor, §0/Lemma).** "Z sufficiently large" means `log Z ≳ 664`, i.e. `log p ≳ 10^{300}`. Say "no effective onset".

**F6 (minor, proof).** "This step would not follow by discarding nonprimitive j at total cost O(m/Z²⁰)" is an unproved
negative. Write "does not obviously follow (the discarded j may concentrate on the covering arcs)". Also, "O(D²)
components" could be the sharper `≤2^mD`.

**F7 (form).** Define or cite "credit / debt / pays / displayed vs reduced lift" (CHARGE §1, SWAP (1)). The F1 screen's
"required negative unit bit in its intended use" refers to a use outside this note: cite it or drop it. "The large
counts concern unpaid states; the last tied divisor is not inferred" is opaque in a self-contained note. "Review: none"
should be updated after review.

## 5. Coverage pin
* Checked: every line of §1, i.e. the Lemma, its proof and Use, against CHARGE §3 (2) and its definitions, plus the
  §0 screens.
* Not checked: CHARGE §3's own proof (only the interface, plus the toy brute force), SWAP, and the other z131 notes in
  the diff range. The later commit 02f332b17 ("absorb launch multiplicity…") is after the reviewed hash and was not read.
