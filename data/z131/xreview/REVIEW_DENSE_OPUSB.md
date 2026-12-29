# REVIEW_DENSE_OPUSB — hostile cross-lab review of z131 DENSE at 76f61b8d4

Reviewer: Claude Opus (side agent z131-rdenseb). Author: Astra. Object: `git show 76f61b8d4:notes/z131/DENSE.md`.
`git diff a0563abc2..76f61b8d4` touches only that note (103 lines); there are no scripts or data to audit.
Inputs read at `a0563abc2`: CHARGE §§1,3,4, BIT §§1–2, SIGN §§1–2.

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL (partial descent input) is right, and STATUS delta none is right.
This is not a CLAIMED proof of anything about ES. I found no mathematical error in §§1–3. The fixes concern
**interpretation and scale**. The headline number `X/(B L^.10)` depends on the normalisation of W and on the
arbitrary choice a=.60. The note never compares it with the total W-mass, and that comparison is the only one that
gives the statement meaning.

## 1. Coverage

* I checked by hand, line by line: §0, the screens, §1 (definitions, the arrival definition, the exponent arithmetic),
  all of §2 (equidistribution, old locks, CRT Fourier and Erdős–Turán, the minima interface with CHARGE (2)), and
  §3 (multiplicity, the block sums, repeats, Stirling).
* Numerics: `D(.6)=.0935046`. The exponent at η=.005 is −.09804 (≥−.10 ✓); at η=.01 it is −.10257 (so ".10" really
  needs η≤.005, as stated). The cosine exponent is `a(1−η)log2/2 = .20586` at η=.01 and .20690 at η=.005, against the
  required .20 ✓ (margin .0059 absorbs the `log L·2^{N/2}` factor).
* Toy replay (scratch `mktemp -d`, uv, `ulimit -v 1e6`, timeout 90 s, one process; script reproduced in §5):
  * At random Mordell-class primes p∈(10⁷⁹,10⁸⁰), X=round(p^.05), I took squarefree `m∈(32X,64X]`, m≡3 mod 4, composite,
    largest factor prime, all factors split for −p. For each m I took the least prime `t≡3 mod 8` with `t|p+4H²`,
    `(H,(t+1)/4)=1`, and then roots `b∈(X,2X)` of `m|b²+4p`.
  * On **60 arrivals** I checked: `k₀,k₁` integral, ≡3 mod 4 and in (0,p); `(H,x₀)=1`; `x₁=HI`, `mI=p+Hb²`,
    `(b,I)=1`, `(Hb,x₁)=H`; and **both** CHARGE (2) inequalities at **both** levels, all in exact integers. All passed.
  * Control at p≈10⁴⁰: the identities held on all 27 arrivals, but the lock inequalities held on only 4/27. This is
    expected below onset, since the constant on the k₁ side is ≈2.7·10¹¹·p^.7 versus p^.95/64, so onset is near
    p≈10⁵³.
  * The toys do **not** use profiled P, t∈(L⁸,L¹⁶] or B>1, and they do not test the asymptotic sampling.
* **Not checked:**
  * the GRH inputs themselves, or the "external Lean check" wording that the label inherits;
  * brute-force minima (I rely on the CHARGE §3 proof, re-read in full, and its prior reviews);
  * any numerical test of the discrepancy or block-sum asymptotics;
  * priority or literature;
  * downstream use.

## 2. Line-by-line findings (substance)

**§1 arrival.**
* `k₁` is integral: `16H²≡1 (m)` gives `4H²b²≡b²/4`, and `p+b²/4≡0` since m is odd.
* Both levels are ≡3 mod 4: p≡1 mod 8 in all six classes, `t≡3 mod 8`, `m≡3 mod 4`.
* `H>8X>4b` gives the factor >4 ✓.
* The arrival definition requires the minima as a *property*. It does not derive them; that is fine, since §2 supplies
  them.

**§2 equidistribution.**
* `log P≤J L^{1−η}=O(L^{1−η}log L)=o(L)` ✓. Q is `p^{.05−o(1)}` (the note writes `+o(1)`, a cosmetic sign).
* Split q mod P: the modulus is `4pP`. Any twist of `(−4p/·)` by a character mod 4 or mod P keeps its p-part `(·/p)`,
  so it is nonprincipal ✓. This also covers the joint q mod 4 condition, because `(−p/q)` itself depends on q mod 4.
* Per-class relative error `φ(P)L³/√Q=p^{−.025+o(1)}`. The weight is nonnegative, so the mean transfers with factor
  1+o(1) ✓.

**Old locks.**
* The fraction `½·1/(t−1)·∏(1−1/(r−1))` is correct: r=3 gives the factor ½, and the C-cutoff bounds the product below.
* The reciprocal mass `(1/8)log2` is right. The GRH error at Y=L⁸ with modulus 4p is relative `L^{−2}` ✓.
* `r>L` costs ≤16/L pointwise. The `∑1/(r−1)²` tail and Markov in C are fine.
* The second moment: `∑_t 1/t` over `(L⁸,L¹⁶]` is O(1), so `E N²=O(1)`, and Paley–Zygmund/CS gives an absolute
  positive fraction ✓.
* Primes of P exceed `L²⁰>t+1`, so P is a unit modulo `4t·rad((t+1)/4)` ✓.

**CRT discrepancy (attacked specifically).**
* With `c_ℓ=(m/ℓ)^{−1} mod ℓ`, `z/m≡∑ z_ℓc_ℓ/ℓ (mod 1)`. Uniform signs give `∏cos(2πj z_ℓ c_ℓ/ℓ)`, and the q-factor
  is dropped by |cos|≤1 ✓.
* For fixed P, `c_r=(P/r)^{−1}q^{−1}` is uniform on units mod r as q is uniform on units mod P, independently over r|P
  (CRT) ✓.
* `j≤L<L²⁰<r` and `r∤4p`, so `jz_r c_r` is a uniform unit, and `E cos²=½−1/(2(r−1))<½` ✓.
* Erdős–Turán at K=L gives `≪1/L+(1+log L)2^{−J/2}≪L^{−.20}` ✓. Markov at `L^{−.17}` excludes `O(L^{−.03})` of
  **all** split q, which is then intersected with the absolute-fraction old-lock set ✓. The average is taken before
  conditioning, as stated.
* The interval length `1/(64B)≥L^{−.15}/64≫L^{−.17}` ✓, and `2X/(Bm)<1` ✓.
* I see no gap. Unlike CHARGE §4 and BIT, no frequency union bound is needed, because the average is taken inside the
  Erdős–Turán sum.

**Minima.**
* Identities: `t x₀=p(t+1)/4+H²`; `4m x₁=4Hp+4H²b²`; `(H,m)=1` from `4H−m=1`; `(b,I)|p` ✓.
* CHARGE (2) applies at k₀ with `(U,R,W)=(H,H²,H)` (left sides ≤`p^{.4+o(1)}`).
* At k₁ the triple is `(Hb,H²b²,b)`, with D=H and larger left side `64(x/k)²R²W⁴≈p^{.7+o(1)}` versus `k≥p^{.95−o(1)}`
  ✓. The toy replay confirms this beyond p≈10⁵³.
* `W>1` and `g=1` hold, and the lock's t need not be prime ✓.

**§3 multiplicity.**
* q is a prime factor of `F(b)<5p` and `≥p^{.05−o(1)}`, so there are ≤20+o(1) of them ✓.
* For fixed (b,q), each counted P is a profiled divisor of F(b) in the single dyad `(32X/q,64X/q]`, so it contributes
  ≤W(b) ✓.
* Every profiled `P|F(b)` is automatically split, since `r≥L²⁰` cannot divide b and also 4p ✓. Distinct (P,q) can
  share b; that is exactly what the weight absorbs ✓.

**Block sums.**
* Mertens gives hw per block. The GRH character part, from L²⁰ on, is `≪L²/L¹⁰` ✓. The first block loses
  `log20+log w` ✓.
* The coincidence probability per pair is `≤2/(L²⁰S)` ✓.
* Stirling gives `j(1−log a)+O(log w)` per block, so the product is `L^{a(1−η)(1−log a)+o(1)}` ✓. Then
  `−1+(1−η)a(1−log a)=−η−(1−η)D(a)` ✓.

**Conclusion of §2:** Theorem (1) is correct as stated, at the level of rigour of BIT §2. This is relative to its listed
inputs; PNT/Mertens enter only via the main terms.

## 3. Substantive critique (the debate)

**C1. The exponent .10 is an artefact of a, not of the method.**
* Nothing in the proof needs a<1. `a(1−log a)` is maximised at a=1, where D=0. At a=1 the discrepancy is better
  (exponent .343), and the block Stirling step is unchanged (`S−j=O(log w)` costs `O(log w)`).
* So the same proof gives `∑W ≥ (X/B)L^{−η+o(1)}` for every fixed η>0.
* Conversely, W itself changes with a. The absolute scale of (1) therefore says little until it is compared with the
  total W-mass.
* The note gives no reason for a=.60, or for N blocks: N plays no role in the proof, and N=1 gives the same exponent.
  If these choices serve a downstream weight-compatible estimate, the note must say so. Otherwise the reader is being
  shown a tuned number.

**C2. The missing comparison is with the total W-mass.**
* Every profiled P is `≤exp(o(L))≤X/B`, so each residue class gives between `X/(BP)−1` and `2X/(BP)` values of b. This
  gives
  `(X/B)L^{−(1−η)D(a)−o(1)} ≤ ∑_{X<b<2X,B|b} W(b) ≤ (X/B)L^{(1−η)(1−D(a))+o(1)}`.
  The lower bound comes from dividing the incidences among the `≤JL^{1−η}` dyads; the upper bound is the full
  incidence count.
* Hence (1) says the arrivals carry at least `L^{−η}` of the **trivial lower bound** for the total weight, and at least
  `L^{−1−o(1)}` of the incidence count. The second is just the prime density of the cofactor q, as heuristics predict.
* The note's final sentence ("if all actual arrivals were bad … that bad set would have to support the left side of
  (1)") is true but uncalibrated. A reader cannot tell whether (1) is a large or small share of the available weight
  without these bounds.
* **Required:** state both bounds (they are two lines). In §0, say that (1) is a lower bound for an `L^{−1−o(1)}` share
  of profiled incidences, and not a density.

**C3. An unweighted corollary is available and stronger than the note admits.**
* F(b) has at most `L/(20 log L)` distinct prime factors ≥L²⁰, so `W(b)≤(L/(20log L))^J=exp((a(1−η)+o(1))(log L)²)`.
* So (1) already gives **at least `(X/B)exp(−(a(1−η)+o(1))(log log p)²)` distinct arrivals**. This is my derivation,
  hand-checked and not in the note.
* That unweighted density is quasi-polylogarithmic. It is far better than BIT's `2^J/P=p^{−.005+o(1)}` and SIGN's
  `exp(−L^{.6+o(1)})`. The comparison is for first-drop arrivals only: SIGN/BIT arrivals carry extra structure (a
  common t, classes mod P for the sign test) that DENSE does not.
* Scope's "Not an unweighted count of this order" is accurate. But the note should record what unweighted count it
  *does* give, so that the weighted form is not undersold or misread.
* The trade-off is that a smaller a reduces the `exp(a w²)` loss but must keep `a(1−η)log2/2>.15+`, i.e.
  a≳.44 at B=L^.15.

**C4. Is the pooling genuinely new?** Partly.
* The arrival construction, the lock and the CRT-cosine argument are CHARGE §4 and BIT §2 verbatim, at small J. The new
  element is summing over profiled P with weight W, so that the `2^J/P` loss of a fixed P is replaced by
  `∑_P2^J/P=L^{O(1)}`.
* This is legitimate. The cost is that the arrivals are no longer confined to a fixed root set mod P, which was what
  SIGN §3 and BIT §3 needed for their sign tests. Any downstream second drop must therefore be re-proved without (3) of
  SIGN.
* The note's phrase "without a prescribed P" hints at this; it should say it explicitly.

**C5. Quantifiers.**
* (1) holds for fixed (η,N), uniformly in B≤L^.15, for p≥p₀(η,N) (and the absolute C). There is no effective onset.
  The toy analysis shows that even the *lock* inequalities need p≳10⁵³ with these exponents. The sampling needs vastly
  more, since `w=log log p` must make `2^{−J/2}log L≤L^{−.2}`.
* The step "for some H and primes q,t and profiled P" in the arrival definition is existential, and (1) counts b, not
  witnesses. That is consistent.

## 4. Required fixes (by location)

1. **§0 Result / Scope:**
   * Say "weighted by W, which counts profiled divisors of `b²+4p` in one dyad".
   * State the general exponent `−η−(1−η)D(a)`, and that X/(B L^.10) needs η≤.005 (the Result sentence omits it).
   * Add the C2 calibration: (1) is ≥`L^{−1−o(1)}` of the incidence mass. Total W-mass is between
     `(X/B)L^{−(1−η)D(a)−o(1)}` and `(X/B)L^{(1−η)(1−D(a))+o(1)}`.
2. **§1, after the definitions:**
   * Justify a=.60 and N, or say they are free. Note (C1) that the proof gives `L^{−η+o(1)}` at a=1, and that W depends
     on a, so cross-a comparisons are meaningless.
3. **§3 end:**
   * Replace or augment the closing paragraph with the C2 bounds.
   * Optionally record the unweighted corollary of C3, with its exact exponent and the comparison to BIT/SIGN densities
     restricted to first-drop arrivals.
4. **§2, cosmetic:**
   * `Q=p^{.05−o(1)}`.
   * "Use all split primes q".
   * In the Old-locks paragraph, say that the joint q mod 4 condition also uses ramification at p, because `(−p/q)`
     depends on q mod 4.
5. **Label:** Mertens (the block main terms) could be listed alongside PNT. This is optional.
6. **Review line:** after the fixes, cite this review. It is a single Opus review; the parent asked for B, and A is
   presumably separate.

None of the fixes changes the theorem, the triage or STATUS.

## 5. Toy script (as run)

```python
# p random in Mordell classes mod 840, p∈(1e79,1e80); X=round(p**.05)
# m in (32X,64X], m≡3 mod 4, squarefree composite, max factor prime, all factors split for −p
# t: prime ≡3 mod 8 in [11,20000) with t|p+4H^2 and gcd(H,(t+1)/4)=1, H=(m+1)/4
# b in (X,2X) with m|b^2+4p; check:
#   k0=(p+4H^2)/t, k1=(p+4H^2b^2)/m integral ≡3 mod 4 in (0,p); gcd(H,x0)=1;
#   x1=H*I, mI=p+Hb^2, gcd(b,I)=1, gcd(Hb,x1)=H;
#   CHARGE (2) both inequalities at (k0,x0,R=H^2,W=H) and (k1,x1,R=H^2b^2,W=b), exact integer arithmetic.
# Result: 60/60 pass. At p∈(1e39,1e40): identities 27/27, lock inequalities 4/27 (below onset ≈1e53).
```
