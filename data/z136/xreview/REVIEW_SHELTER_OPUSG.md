# REVIEW_SHELTER_OPUSG — hostile hand audit of SHELTER §7 at `ee5980d31`

Reviewer: Claude Opus (z136 side-agent `z136-rshelterg`). Author lane: Astra. Scope: **§7 only** ("Sharpness of the cubic
example for fixed odd denominator"), plus the proposed WAVES line. §§1–6 and THROAT §7 (surface threshold zero) were
not re-audited and are treated as inputs. I did not audit BP's proof.

**Verdict: ACCEPT-WITH-FIXES** (the fixes are minor and about form and context). I found no mathematical error in the
deductions or the degree lemma. One omission matters: nothing says *why* `4|m` is needed. I give an explicit curve
below showing that it is essential.

## 1. What I checked, line by line

**BP input.** I fetched BP 2612.02325v1; its sha256 `223322556dfa…` matches `data/z136/PRIORITY/sources.tsv`. Thm 1.3
(p. 2–3) says: for fixed `s, D, ε` there is a covering of `V(ℚ)` by at most C pieces `U_i ⊂ (Y_i)_sm`, with
`N_{U_i}(P) ≤ C P^{a⁺_log(Y_i)+ε}`. "The covering does not depend on P." Positive-threshold curves are exactly the
polynomial curves, with threshold `1/deg` (Lemma 2.3). §7's reading is correct: the covering is independent of the height
cutoff but may depend on ε, which the note allows ("cover and constants can depend on n and the slack"). Every
positive-threshold piece is a polynomial curve, and the degree lemma applies to *every* polynomial curve with a counted
smooth point, so the dependence on ε is harmless. Label: CONDITIONAL on BP Thm 1.3, i.e. on (V) plus BP's unrefereed
proof. Correct.

**Integrality of the dilation (verified by hand).**
* `Z|nX` holds because `R/Z=(mX−n)/(nX)`. This gives `n⁶J, n⁶L ∈ ℤ`.
* At `l^e∥n` with `k=v_l(x−1)>0`, the identity `v_l(mX−n)=k+e` forces `v_l(mX)=e`, hence `v_l(X)≤e`.
  * If `k>e`: `J+1=x³(w+1)−(x³−1)` gives `v_l(J+1)≥k−e`, so `v_l(G)≥−e`.
  * Otherwise `v_l(G)≥−6e−k≥−7e`.
* So the dilation by `n⁷` suffices.
* Heights: `x≤H`, `L≤H⁴`, `G≪_n H⁴`. These are polynomial.

**Curve parametrization and bounded denominators.** A polynomial curve over ℚ with a rational smooth point has a
smooth completion that is a conic with a rational point, and its unique point at infinity is rational. Its
normalization is therefore `𝔸¹_ℚ`, so rational smooth points correspond to rational t. The rational root theorem
applied to `N·n·x(t)−N·mX` bounds the denominator of t. Correct.

**From the counting to the exponent 1/12 (verified).**
* `J,L` are polynomials and `JL=x⁶`, which gives `P|x³` and `Q|x³`, hence `PQ|x³`.
* The roots of P and Q lie among the roots of x, which has none on the real line, and `w>0` there. So both can be
  taken positive. The note asserts this without the justification; see fix F3.
* `x−1|P+Q` because Q is invertible mod `x−1`, since `gcd(x,x−1)=1`.
* Bézout gives a bounded gcd at t with bounded denominator. Since `P,Q` are positive definite,
  `B(w)≫(1+|t|)^{U+V}`.
* That leaves `O(H^{1/(U+V)})` parameters on each curve, and `d(nx)` splittings for each point. Correct.

**Degree lemma (each case re-derived).**
* `U≥K` holds because `P+Q>0` has no cancellation of leading terms. All degrees are even.
* `K=2` is excluded because x is then ℚ-irreducible and `w ≡` a positive constant mod `x−1`.
* `P|D³` follows from comparing valuations. `D|F+Q` follows from `xF−P=F+Q`. `F+Q≠0` because otherwise `P=−xQ<0`.
* Together these give `U/3≤deg D≤max(U−K,V)`.
* Case enumeration under `U+V≤10`, `U≥V`. I checked it is exhaustive:

  | K | cases | outcome |
  |---|---|---|
  | 4 | all | quartic case |
  | 6 | `U=8` | fails `8/3≤2` |
  | 6 | `U=10, V=0` | needs `deg D=4`; treated |
  | 6 | `U=6, V∈{2,4}` | treated; `V=0` fails |
  | 8 | `U=8` | needs `V≥4` |
  | 8 | `U=10` | `max(2,0)<10/3` |
  | 10 | | needs `V≥4` |

* **`K=6, U=10, V=0`.** `P/D=h(cD−1)−c` checks out. `D` irreducible would force `U∈4ℤ`. Distinct factors would give
  exponents `{2,3}`, so `f₁f₂|h+c`, which has degree 2 — impossible. In the case `D=f²`, `h=bf−c` with `b>0`, and the
  expansion `bcf³−c²f²−bf` has linear coefficient `−b≠0`. ✔.
* **`U=K=6`, `deg D=4`.**
  * `Q ∝ (c+P/D)²`, and `c+P/D=x/D` is positive on ℝ, hence ℚ-irreducible.
  * `P/D` is ℚ-irreducible (positive quadratic) and divides D. So `P/D | D | 1+Q`, i.e. `Q≡−1` mod `P/D`, against
    `Q≡κc²>0`. ✔
  * The note's "impossible" leaves the chain `P/D|D|1+Q` implicit (F2).
* **`U=K=6`, `deg D=2`, `V=2`.** At the roots of Q, f is a positive real number, but `f³=−1` there. ✔
* **`U=K=6`, `deg D=2`, `V=4`, Q squarefree.** `fQ|x` with `deg 6=K`, so `x=κfQ` and `1+f³=Q(κf−1)`, which fails where
  `f=1/κ`. ✔
* **`U=K=6`, `deg D=2`, `Q=h²`.**
  * `h(ι)=±ι` gives `d=1` and `cb=±1`. `f(ζ)=−abζ` has `|ζ|=1` and real part `ab²/2`, and `f(ζ)³=−1`. Hence `a=c=|b|=1`.
  * The rationality of z (from the centre, `s²` and the linear coefficient `±2s` of Q) is correct.
  * The 2-adic values: `v₂(z)<0` gives `v₂(x)=6v₂(z)<0`. Odd z gives `x≡2 (4)`, since `f³≡0 (8)` and `h²≡1`. Even z gives
    `x≡3 (4)`. ✔
* **Quartic case.**
  * Reduction to `x−1|f^k+α^k`, `1≤k≤5`: ✔. `x−1` is squarefree because `f^k+α^k` has simple roots; `β=1` is
    impossible.
  * `|1+ζ²|²=(1−c)²+b²`: ✔.
  * A product of two values of modulus α that is a negative real forces `w₂=−w̄₁`, so `b₁=b₂` and `c=1±h`: ✔.
  * `b≠0`: ✔. The even map `z↦−z` would give equal f-values only when `b=0`, which is already excluded.
  * Admissible arguments `(2j+1)π/k` in `[0,π]` with distinct values and positive cosine sum:
    * k=3: `1/2−1<0`.
    * k=4: `cos π/4+cos 3π/4=0`, which is not >0.
    * k=5: only `{π/5,3π/5}`, sum `1/2`.

    So `b²=α/2` and `h=α√5/4`, hence `α=8/11`, `b²=4/11`, `h²=20/121`. This gives
    `x=(121(z²+bz+1)²+44)/64`: ✔.
  * The rationality of `u=11(1+z²+bz)` (`u²∈ℚ[t]`, `u(t₀)=11`) is correct. `v₂(u²+44)≤4` holds in all four 2-adic
    classes, so `v₂(x)≤−2`. ✔

**Lower side.** §6 at m=4 and `n=3k` satisfies every clause of the §7 count (`w≡−1 mod R`, `B(w)≤H`, `B(w)|Z³`,
`n<mX≤H`). The scaling `R→R/g, Z→(k/g)Z` keeps them. So the exponent `1/12` is sharp for fixed `3|n`, even at fixed m=4.
✔

## 2. Replays (one process, `ulimit -v ≤2 GB`, `timeout ≤45 s`, `mktemp -d` scratch `/tmp/tmp.1ukorfEr5P`)

* `chk.py`, using sympy:
  * On the equal-degree survivor `x=1+(1+z²)³+(z²+z+1)²`, the expressions `J=x³f³/h²`, `L`, `G` are all polynomials,
    and `x=fh(z²−z+3)` exactly.
  * In a sample of rationals `a/b` with `|a|≤200`, `b<40`, the maximum of `v₂(u²+44)` is 4.
  * On the survivor, no sampled rational z gives `4|x`.
  * §6 replay at n=3, m=4, t=3, 67, 131: all conditions pass.
* `chk2.py`: see §3 (83/83 hits for each listed n).

## 3. Omission found: `4|m` is essential, and the lemma is tight

The `Q=h²` survivor of the equal-degree case is a **genuine polynomial curve on V₃**, with `U+V=10`:

    w=(1+z²)³/(z²+z+1)²,   x=1+(1+z²)³+(z²+z+1)²=(1+z²)(z²+z+1)(z²−z+3).

Take odd n, `m=z²−z+3` (odd), and `X=n(1+z²)(z²+z+1)`. Then:
* `R=x−1=f³+h²`, so `w≡−1 mod R`, since h is coprime to `x−1`;
* `Z|nX`, and `B(w)=f³h²` divides `Z³`;
* `B(w)≍z¹⁰` and `mX≍z⁶`.

So for **every fixed odd n** (including primes) the cubic-budget count **without `4|m`** is `≫_n H^{1/10}`. The
`chk2.py` replay found 83/83 hits for `|z|≤41` at `n=1,3,5,9,15`. This conflicts with nothing: there `4∤a`, so neither
§1 nor §7 applies, and it is consistent with §6's "j≥3" negative side. But:
(i) The final 2-adic step (`x≡2,3 mod 4`) carries real weight. Without it, the exponent would be at least 1/10.
(ii) The phrase "Here require 4|m, unlike the squared bound of §6" needs this curve as its justification.
(iii) The exponent 1/12 is specific to `4|m`. Any WAVES or STATUS wording must not suggest it holds for the
     unrestricted-m problem.

## 4. Required fixes (by location)

* **F1 (§7, Theorem paragraph or after the degree lemma).** Add the curve of §3 above as the falsifier for dropping
  `4|m`, giving `≫_n H^{1/10}` at every fixed odd n with m odd. State that the degree lemma is tight: `U+V=10` is
  attained by a curve on the surface, and only 2-adic arithmetic excludes it.
* **F2 (degree lemma, first sentence).** "If x is a power of one irreducible polynomial up to a constant and has degree
  two" is garbled. For `x=cf^r` with `r>1` the claim "w ≡ constant" is false in general. Replace it with: "If x is
  ℚ-irreducible (in particular if K=2), then P and Q are powers of x, and w is a positive constant mod `x−1`."
* **F3 (where P and Q are chosen positive).** Add the reason: their roots are roots of x, which has no real roots,
  and `w>0` on ℝ.
* **F4 (equal-degree case, `deg D=4`).** Spell out "impossible" as `P/D | D | 1+Q`, so `Q≡−1` mod `P/D`.
* **F5 (WAVES line).** The proposed line omits the counted object, and "sharp" needs its scope. Suggested wording:
  "SHELTER §7: at fixed odd n the cubic-budget count (`4|m`, `B(w)≤H`, `B(w)|Z³`) is `≪_{n,ε}H^{1/12+ε}`, CONDITIONAL
  on BP Thm 1.3 plus an elementary degree lemma. The lower bound (§6, unconditional, m=4) makes this sharp for 3|n.
  `4|m` is essential: with m odd the count is `≫H^{1/10}` (xreview OPUSG)."

## 5. Triage, labels, scope

* Triage **BARRIER-SCOPED**, no STATUS delta: agreed. This is a count about the cubic budget, not ES.
* Labels: the upper bound is CONDITIONAL on BP Thm 1.3, i.e. on (V) and BP's unrefereed proof. The degree lemma is
  PROVED, elementary. The lower bound is PROVED, unconditional (§6). "No uniformity in n" is stated correctly.
* No CLAIMED proof of ES; no major flaw.

**Not checked:**
* THROAT §7 (surface threshold zero);
* BP's proof, (V), and BP Lemma 2.3's proof;
* §§1–6 beyond the §6 lower construction (spot-checked at three t);
* whether the §7 count itself has any ES consequence (none is claimed).
