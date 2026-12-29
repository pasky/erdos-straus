# REVIEW_PRIMITIVE_OPUSC — hostile Opus review of PRIMITIVE at `02f332b17`

Reviewer: Claude Opus (side agent z131-rprimitivec). Author: Astra (z131-primitive).
Object: `git show 02f332b17:notes/z131/PRIMITIVE.md` and the diff `a6531d9fb..02f332b17`. The diff touches only that note; there are no new scripts or data.
Focus as requested: the §3 scale change, and whether Hughes (arXiv:2612.15815v1, local `h.txt`) and WIDE `643c46606` §§1–3 still apply
when **p and X tend to infinity jointly** with `log X = (log p)^{o(1)}`. I also checked §§1, 2, 4–6 line by line, though less exhaustively.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error and no gap I could not close at the level of rigour the note claims. I found no
CLAIMED proof of ES and no major flaw, so I sent no alert. All the required fixes concern explicitness, quantifiers, notation and the label.
**Triage:** NULL (partial descent input) is acceptable. **STATUS delta:** none, agreed. A WAVES line is warranted (§7).

## 1. What the note claims, in my words

At every sufficiently large prime p in the six Mordell classes, write `T=log p`, `Z=log T`, `l=log X`, `w=log l`, `S=⌊T²⌋`, `Y=X/T`. Uniformly for
`exp(exp(10²⁰√Z log Z)) ≤ X ≤ p^.05`, at least `X e^{−O(Z log²Z)}` integers `b∈(X,2X)` sit on a chain of three Type II lifts that attain the unrestricted
minima:

`(1,H) → (H,b) → (bs,c)`, with `H>4b` and `c∈(Y,2Y)`.

Here c is prescribable in any subinterval of length `Y/T`, and modulo any `M≤T` coprime to n. At least `X e^{−O(Z log Z(log Z+log(T/l)))}` of the
terminal c are distinct. The ingredients are as follows:

* (a) the §1 primitive-arc covering lemma, which uses K single CRT sign switches;
* (b) WIDE's marked sign theorem, re-run with `K=⌊.001w⌋` bands and `U=exp(10⁻¹⁰w²)` (§3);
* (c) a fixed bank `B=R₀Q₀`, `log B=O(Z log²Z)≤log U` (§4);
* (d) a divisor-multiplicity Cauchy argument for distinct debts (§6).

## 2. §3: the scale change and the applicability of Hughes and WIDE

### 2.1 Dictionary (the note does not give one; see fix R1)

| PRIMITIVE | WIDE `643c46606` | Hughes |
|---|---|---|
| `T=log p` | `L` | — |
| `Z=log T` | `w=log L` | — |
| `l=log X≈log x` | `l=log x≍L` | `L=log x` |
| `w=log l` (**not** WIDE's w) | — | — |
| `U=exp(10⁻¹⁰w²)` | `U=exp(w^{5/4})` | — |
| `K=⌊.001w⌋` | `K=⌊√w⌋` | `K` fixed |
| major-arc cutoff `U^1000` | `T=U^1000` | `L^{A₀}` |
| roughness `exp(l^.95)` | `Z` | `Z` |

So in the new regime, x is tiny against the conductor: `log x=l`, `log p=T`, `l=T^{o(1)}`, and l can be as small as `exp(10²⁰√Z log Z)`.

### 2.2 Where log p enters at all

I went through WIDE §§2–3 and the Hughes pages they adapt: (4.1)–(4.5), Lemmas 25–27, the proof of Thm 24 (pp. 23–28), Thm 28 and the
(U1)–(U5) ledger. χ's modulus enters **only** in the following places:

1. GRH prime sums on band primes, twisted by `χψ·n^{it}` with `q≤U^{1001}` and `|t|≤x²` (WIDE §2.3, CORREL §2.2). The loss is
   `log²(pq(|t|+2)y)≤(T+O(l))²=T^{O(1)}` against a saving of `(Y/d)^{−1/2}≤(f/4)^{−1/2}`, where `log f=l^.05/2≥e^{5·10¹⁸√Z log Z}/2`. This
   beats `T^A U^A` for every fixed A. ✔ (the note's bullet 2).
2. Nonprincipality of `χψ` requires `q<p`. ✔
3. `χ(n_s)≠0` requires `n_s<p`: we have `n_s≤8XT²<p`. ✔ (unstated; see fix R2.)
4. In §4, GRH prime counts for q in progressions modulo `Q₀·t²` with the `(−pg₀/·)` twist. The relative error is `≤Q₀^{1.5}T^{34}l X^{−1/2}=X^{−1/2+o(1)}`,
   because `log Q₀=O(Z log²Z)=o(l)`. ✔

The model moment (Thm 24 internals, Lemmas 25–27), the arithmetic transfer (Lemma 32, the cube/Lemma 35 step, (8.11)), and the Perron and CRT steps
do not see p. Everything else in WIDE is written in `l=log x`, so WIDE's opening hypothesis `log x≍L` is used only through items 1–4. **That
hypothesis can therefore be dropped.** The note should say this explicitly instead of only "for the dyadic sizes `log x=(1+o(1))l`" (R2).

### 2.3 The growing-K ledger at `K=.001w`, replayed

Each line below checks the bullet in note §3 against the Hughes text.

* **Band scale.** `16^K=exp(.002773w)=l^{.00277}` (replayed). Then `2w_K≤l^{.0528}`, `log Y′≤l^.07`, `log d₀≤2KJw_K≤l^{.11}`. Hughes (U1),
  (U2) and (U5) hold, with spacing `16=8c` and `c=2`. Unlike WIDE, `16^K` is **not** `l^{o(1)}`. Nothing needs that, only a small fixed exponent. ✔
* **Clean part (Lemma 26).** The diagonal multipliers cost `Y m(a)≤2^K`, and the Fourier bound is `U^{−1000}log Y+Y^{−.1}log Y`. With
  `log log Y≤.07w=o(w²)`, this is `U^{−1000+o(1)}`. The `a_i=b_i` correction is `O((1+U^{3000})/f)`. ✔
* **Dirty parts (Lemma 27, (7.3)).** The raw Schur product needs only one small factor, because `(S,I)≠(∅,∅)`. The comparison terms carry
  `B_*^K U^{3000}(f^{−1/2}+Y^{−.05})`, and `B_*^K=exp(.0003w²+o(w²))=f^{o(1)}`. The decisive term is
  `ε^{1/2}≈(B_*(J+1)^{−K})^{1/2}=exp(−.000025w²+O(w))=U^{−250000+o(1)}`, against the target `U^{−1100}`. The ratio is **fixed** (about 227), not tending to
  infinity as in WIDE. That is enough, because the target exponent is fixed. The note's "`.00005w²>4000 log U`" is true (`4·10⁻⁷w²`), but the
  constant 4000 is unexplained (R3). The `4^K` sum in (5.4) is `U^{o(1)}`. ✔
* **(8.5) goodness tests.** `(J+1)^{2K}·exp(4w_{i*}/15)≤exp(w_{i*}/3)`, since `.0001w²=o(l^.05)`. ✔
* **(8.6)/(8.9) transfer.** The path primes number at most `K(J+1+2R)`, with logs `≤l^.07`, so the joint modulus is `exp(l^{.37+o(1)})`. The path mass log
  `O(RK(J+1)l^.07+R log(URd₀Y′))=l^{.42+o(1)}+O(l^.3w²)=o(l)`. For the cube error, `x^{−1/4000}≪U^{−1900R}` holds because `l^.3w²=o(l)`. ✔
* **(8.11).** `(O(l))^{K(J+1)/(2R)}=exp(O(w²l^{−.25}))→1`, and `(d₀Y)^{1/(2R)}→1`. ✔
* **Sizes in (3).** `N′≥X^{.18}≥(4XT⁴)^{1/6}` holds since `X^{.013}≫T`. Also `k>exp(l^{.95})`, `|ν|≤T²≤U`, and `4suB≤4T⁴U<X^{.18}`. ✔
* **Unsigned transfer.** With `F=1`, the positions are the band primes and the Q-primes only. The expected hits are at most `2(K log2+.06)≤3w`.
  Truncation at `r=⌈w^{1.5}⌉` would **fail** here, because `(1+3^r)(3w)^r/r!` does not beat `U^{−20}=e^{−2·10⁻⁹w²}`: I replayed this at
  `w=10^{20},10^{30},10^{40}`, and the log is positive every time. At `r=⌈w³⌉` it holds by a wide margin, so the author's change is necessary and sufficient. The term and modulus logs are
  `≤w³·l^{.053}=o(l)`, plus `X^{.38}` from the Q-pairs. ✔
* **Diagonal constant.** This is the one place where WIDE's statement (1) is **not** usable as stated. Its `exp(O(K))` has an unspecified constant. At
  `K=.001w`, that is `T^{O(.001)}`, and the `T^{−1.98}` margin survives only if the constant is at most about 20. The note avoids this by recomputing `m₀`
  explicitly: the band factor is `→(log2)/2`, so `m₀≥e^{−1.06K}≥e^{−2K}≥T^{−.002}` (using `w≤Z`), and Chebyshev has absolute constants (from
  `W²≤6W`). Both are correct. The note should flag that it does **not** quote WIDE (1) (R4).
* **(5) arithmetic.** Exceptions `≤96|ℬ|/(|𝒮|m₀)≤|ℬ|T^{−1.998+o(1)}`. The count is `≥|𝒮|m₀/24≥T^{1.997}/50≥T^{1.9}`. ✔

**The joint limit.** Every "eventually" in §3 reduces to one of three conditions: `w²/Z→∞`, `l^.05/(Z+w²)→∞`, and `l→∞`. All three follow from
`w≥10²⁰√Z log Z`. The binding constraint is `B≤U`, that is `10⁻¹⁰w²≥4·10¹⁰Z log²Z`. Replayed at `Z=10⁵⁰`, `log U/log B≈3·10¹⁹`, so there is huge
slack. WIDE review B §5 (`afaaec18c:data/z131/xreview/REVIEW_WIDE_OPUSB.md`) had already guessed that "`exp(εw²)`-type U with `K=εw`" might work,
"not checked". PRIMITIVE §3 is that check, and I confirm it at ledger level.

**Caveat on depth.** My check is a parameter ledger against Hughes pp. 23–28 and the WIDE text. I did not re-derive Hughes §8 (Lemmas 31–35) in full.
For those I rely on the three WIDE §§1–3 audits at `2e93b544e`. I verified that the text of §§1–3 is identical at `643c46606`. Those audits'
required fixes (R1, quantifier order R2/F5) are **not yet applied** in WIDE `643c46606`, and PRIMITIVE inherits them (see fix R5).

## 3. §1: the primitive-arc lemma and its use (hand-check plus toy replay)

* **Hamming family.** `4000(ln2−ln(4/3)−ln3/4)=523.2>500`. ✔
* **Covariance.** I re-derived the grid argument. Given `Bt≡y`, the point `At` runs over a grid of mesh `(A,B)/B`, so the error is `≤(λ/f)(A,B)/B=λ(A,B)/b≤λ(a,b)/b`,
  and the code distance gives `(a,b)/b≤Z^{−5m}`. Toy exact-rational replay (`m=2`, random a,b,λ,M,e, 60 pairs): the maximum of `|cov|/(2λ4^m(a,b)/b)` was
  `0.022`. ✔
* **Second moment.** `P(miss)≤4/(|𝒜|λ)+8·4^mZ^{−5m}/λ≤T^{−400}`. ✔
* **Union bound.** The exponent is `(log D+20Z−200KZ)/(Z log Z)≈−2·10⁷`. ✔
* **Component count and grid count.** `D²/r_i→0` needs `(log Z)²>4.4·10⁵`. That holds eventually, and `r_i≥e^{w₁}` makes it trivial in the application. ✔
* **Switch identity (2).** Replayed on 200 random triples of primes in `[50,400]`. ✔
* **The Use algebra.** `4F≡1` gives integrality, `k≡3 mod 4`, `x_k=FV`, credit F and debt c. Replayed on 3585 small instances, with no failure.
  `(c,V)|p` holds by `nV=p+dc²`. The reduced gcd `(au,x_k/g)=ad(c,aV)=ad` I hand-checked. ✔
* **The quantifier on e.** The lemma holds for every x; e is a function of `n mod M`, and `n mod M` is independent of the digits at `r_i>M`. A union over e is fine. ✔

## 4. §§4–6

* **§4, E test (6).** `.51^{100Z}=T^{−67.3}` and `2^{−100Z}=T^{−69.3}` (replayed). `log E≈4000Z log Z<5000Z log Z`. With O(l) dyads, (6) holds by Markov. ✔
* **§4, constants.** `log R₀≈404000·Z log Z≤450000·Z log Z` and `log B≈3.0·10¹⁰Z log²Z<4·10¹⁰`. ✔ (replayed)
* **§4, lifts.** k₀ and k₁ are integral and `≡3 mod 4`, including the `g₀=2` parity, which uses `g₀|H`. `(H,x₀)=1` via the exclusions at `r|(t+1)/4`, and
  `(b,V)=1`. ✔
* **§4, discrepancy.** At most `O(Z)` primes of Q₀ divide a frequency `≤e^{2·10⁷Z log Z}`, and the mean of `|cos|` is `≤1/√2`, which gives `e^{−0.34·10⁹Z log Z}`
  against `1/R₀`. ✔
* **§4, distinct b.** There are `≫|Ω|/l` incidences, and the multiplicity is `O(T/l)`, since `q∼X/Q₀` and `q|b²+4pg₀≪p`. So `≫|Ω|/T` distinct b, and this is the stated
  "no gain on multiplicity". ✔
* **§5, hyperplane.** The column-sign computation gives `(r/n)=(−1/r)(−1)^{(r−1)/2}=1`. The target parity is `(−p/n)=−(n|p)=1`, and the extra-annihilator divisor f
  is a nonsquare by construction. The class `f|n` has relative mass `≤2/f` since `fB≤√(8X)TB≪X`. Summed over s, the cost is `2T^{−8}`. ✔
* **§5, CRT shifts.** `n/r_i mod r_i` is determined by `n mod P²`; it is independent and uniform on units given exact divisibility. Since `Σ_lists 1/P≤∏_i(log2+o(1))≤1`, the
  union over `s,g,M,e` costs `T^{74}·T^{−300}`. ✔
* **§5, interval size.** `MnT^{−8}≤8XT^{−5}<Y/T=XT^{−2}`. ✔
* **§6.** I checked the Rankin bound for the H₀-smooth part, giving `e^{−V/10}=e^{−10¹³Z log²Z}`. The large-ω tail gives about
  `e^{−10¹⁴Z log Z·log Z}`. Both beat `|Ω|/T³`, where `log(X/|Ω|)≤4·10¹⁰Z log²Z`. The Q count is `≤(2V·O(VT/l)+1)^t`, which gives the stated exponent. For
  `Σ_{c≤X}N_G(c)²`, the pairs with lcm d contribute `τ(d²)2^{ω(d)}(X/d+1)`, which is `X l^{O(1)}`. Cauchy then gives (4). ✔
* **§0 and the Theorem.** "Both counts `X^{1−o(1)}` uniformly" holds since `Z² log Z=o(l)`. ✔

## 5. Stress points I tried that did **not** break

1. **WIDE's `l≍L`.** It is used only through the GRH log factors (§2.2 above). It does not break.
2. **`(J+1)^K` or `B_*^K` losses multiplying a bound that saves only a U-power.** I checked every occurrence. Each multiplies `f^{−c}` or `Y^{−.05}`, never the
   clean `U^{−1000}`. They do not break.
3. **The dirty-part ratio is now fixed, not `→∞`.** That is sufficient, since the target exponent is fixed.
4. **The `exp(O(K))` in WIDE (1).** It would have been fatal if quoted; the note recomputes it.
5. **Old truncation order `w^{3/2}`.** It really fails at this scale, and the note correctly changed it to `w³`.
6. **Dependence of g, orientation or x on b in §5.** It is handled by "for every x" plus the union over g. It does not break.

## 6. Required fixes, by location

* **R1 (§3, start).** Add a notation dictionary like §2.1 above. PRIMITIVE's T, Z and w are WIDE's L, w and nothing respectively, while WIDE's T and Z
  are `U^1000` and `exp(l^.95)`. The bullets currently mix the two. Inside the note, rename the clashes too: t is the lock prime in §4, a divisor in §5
  and a count in §6; V is the cofactor in §1 and the exponent cap in §6; Q is the cofactor in §6 against WIDE's interval Q; and the shifts `U_i` clash with the modulus U.
* **R2 (§3, first bullet or a new one).** State explicitly that WIDE's hypothesis `log x≍L` is not needed. List where p enters (items 1–4 of §2.2 above),
  including GRH at heights `|t|≤x²` with `log(pq(|t|+2))≤T+O(l)`, and `n_s<p`.
* **R3 (§3, bullet 1).** Replace "`>4000 log U`" by the actual requirement: `½K log(J+1)−O(w)≥1100 log U`. Also note that the ratio is fixed
  (about `2.3·10²` after the square root), whereas WIDE had a ratio tending to infinity, and that a fixed ratio suffices.
* **R4 (§3, bullet 3).** Say explicitly that WIDE §1 (1) is **not** used as stated, because its `exp(O(K))` constant is unspecified and would cost `T^{O(.001)}`.
  The diagonal is recomputed with explicit `m₀≥e^{−2K}` and absolute Chebyshev constants.
* **R5 (§3 / label).** Import the quantifier order from the WIDE §§1–3 audits: B, v and `𝒮` (here `𝒮` depends on v only) are fixed before b varies. Cite those audits
  (`afaaec18c`: REVIEW_WIDE_OPUS, …B, …C at `2e93b544e`, with §§1–3 unchanged at `643c46606`). Also state that §3's extension to `l=T^{o(1)}`, `K=.001w`
  and `U=exp(10⁻¹⁰w²)` is reviewed only by the PRIMITIVE reviews.
* **R6 (§0 Scope).** Add that the X-range is nonempty only once `√Z≳10²⁰log Z` (`Z=log₂p≳10⁴⁴`). The result is purely asymptotic, as the note already
  says in §2, but §0 should make the absurd onset visible.

**Recommended, non-blocking:**

* (i) §1, "Z sufficiently large": the condition `D²<r_i T^{−200}` needs `(log Z)²≳4.4·10⁵` at the lemma's own minimum `r_i`. Say so, or note that it is moot in the application.
* (ii) §4: one sentence that the discrepancy exception is over **all** split q, so the positive-proportion lock subset survives it.
* (iii) §2: the "MICRO notation" paragraph is narrative. Move it after the Theorem's proof, or trim it.

## 7. Triage and propagation

NULL (partial descent input) is acceptable, and STATUS delta none is agreed: there is no third strict drop and no ES conclusion. There is a substantive
campaign-internal advance, though. Unconditional two locked strict drops (with a drop factor `≫log p` at the second) now hold for
`X≥exp(exp(10²⁰√(log₂p)·log₃p))`, against MICRO's unconditional `X≥exp(L^{.95})`. MICRO's (M)-conditional window is therefore narrowed, for this
form of the two-drop statement, to `L^{1000}≤X<exp(exp(10²⁰√Z log Z))`. I suggest that the WAVES line record this with the exact scope; it is not
"polylog". A FRONTIER §7 edit for (M) is optional, pending the other PRIMITIVE reviews.

## 8. Coverage, and what I did not check

* **Fully checked by hand:** note §§0–6, every displayed inequality and constant, and the §3 ledger against Hughes pp. 23–28 (eqs. (4.1)–(7.3), the proof of Thm 24) and Thm 28's
  (U1)–(U5).
* **Replayed** (`uv`, one process each, `ulimit -v 950000`, `timeout 90`, fresh `mktemp -d`; the scripts were not committed):
  * the numeric constants;
  * the truncation tails at `r=w^{1.5}` and `r=w³`;
  * the B/U, K and union exponents at `Z=10⁵⁰`;
  * switch identity (2) on 200 cases;
  * the Use algebra on 3585 cases;
  * the exact-rational covariance bound on toy pairs.
* **Not checked:**
  * Hughes §8 Lemmas 31–35 and the cube argument in detail; for these I rely on the WIDE and CORREL audits plus the ledger.
  * CORREL §§2–4 and §2.2's GRH derivation themselves.
  * CHARGE §3 (the lock interpretation).
  * DENSE §2's second moment for the old-lock t.
  * BIT §2.
  * The Lean GRH reference.
  * Any effective onset.
