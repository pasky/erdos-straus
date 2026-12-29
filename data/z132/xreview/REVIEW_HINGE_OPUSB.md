# Hostile cross-lab review B of z132 HINGE at `4a3e5c3b1` (Opus)

Object: `git show 4a3e5c3b1:notes/z132/HINGE.md` (the only file in `aaa59e166..4a3e5c3b1`; no lane scripts or data).
Base: `aaa59e166:notes/z132/EIGHTH.md` §5, `ISLAND.md` (1). Reviewer: Claude Opus, hostile, independent of the author.

**Verdict: ACCEPT-WITH-FIXES.** I re-derived §§1–4 by hand, every identity, inequality and arithmetic choice, and found
**no mathematical error**. The fixes concern presentation, scope pins (the asymptotic thresholds are astronomical) and
the F1 screen. **No CLAIMED proof of ES; nothing reaches STATUS.** Triage: NULL for STATUS. §1 is a scoped sharpening of
the EIGHTH §5 barrier (BARRIER-SCOPED: merge as one clause into EIGHTH's FRONTIER §6 line once EIGHTH is exported); §§3–4 NULL.

## 1. §1 classification vs EIGHTH §5 — checked

* **Retention data.** From `n/(pC)=1/x′+1/z` and `n x′=Cp+R′` (`x′=(p+k′)/4=(Cp+R′)/n=Ck′−R′`, checked) the third
  denominator is `pCx′/R′=pC²k′/R′−pC`, integral by `R′|C²`. The converse direction is right. The necessity direction
  is EIGHTH §5's "Reduction" (split criterion; `n/(pC)` reduced because `p∤n` and `(n,C)=1`; the split must use p since
  `C+1<n`). Because all representations of a given solution pass through that reduction, "off the exceptions of (9),
  every representation has `M=hk′−v≤0`" is exactly what the proof of the EIGHTH theorem gives (the `R′>R` and `M>0`
  cases are the counted exceptions; `R′=R` is impossible). So `N=v−hk′≥0` is legitimately imported. ✓
* **Identity (3).** `4R′=nk′−p` with `n=4hGd−1`, `k′=(v−N)/h`, `p=4Gdv−(v+dY)/h` gives
  `4hR′=−4hGdN+N+dY`. ✓ The rows: `N=0 ⇒ R′=dY/(4h)`. For `N>0` and `Y=4hGN`, `h|y²` together with `(y,h)=1`
  (which follows from `kh=v+dY` and `(v,y)=1`) forces `h=1` and `R′=N/4`. ✓ The trichotomy (N=0; N>0 with `Y=4hGN`;
  N>0 otherwise) is exhaustive.
* **Sparse remainder.** (a) `y>P^{1/6}`: from (3), `dY+N≡4CN (mod R′)`, so `R′|(dY+N)²` (nonzero, `≪hP`), and R′ has
  divisor-many choices. G is then fixed by (3) (the coefficient `4hdN≠0`) and p by (1). There are `≪hP^{5/6}` pairs
  (y,d), and `∑_{hv≤Z} h·#N ≤ ∑ hv ≪ Z² log Z`, giving `P^{5/6+o(1)}Z²`. ✓ This branch also counts strict-row
  instances with large y as exceptions, which is harmless. (b) `y≤P^{1/6}`: positivity of R′ gives `4hGN<Y` or
  `4hGN−Y<N/d`, so `G≤(Y+N)/(4hN)≪Y+1`. ✓ Multiplying `R′|h²G²d²` by `(Y−4hGN)²` gives `R′|h²G²N²`. ✓ d is
  fixed by (3) **only because `Y≠4hGN`**: true in this case, but the note leaves it implicit. The count is
  `P^{1/2+o(1)}Z²`. ✓ Both bounds sit inside EIGHTH (9) (`Z²≤Z^{7/3},Z^{5/2}`). ✓
* EIGHTH §5 itself was not re-proved here. It now has Opus reviews G (`e37b0957f`) and H (`8c141ee11`), both
  ACCEPT-WITH-FIXES with no mathematical gap. They landed one minute after `4a3e5c3b1`, so HINGE's "relative to EIGHTH
  §5" is sound but should cite them.

**Replay (s1).** Enumerated all unpaid Type II starts (EIGHTH (8)) with `hv≤40`, `G≤30`, `d≤80`, `2≤y≤20`, p prime
`≡1 mod 4`, `0<k<p` (96,182 starts), and **all** retaining solutions (every `R′|C²` with `n|p+4R′`, `k′≡3 mod 4`):

* Each of these 21,331 solutions satisfies identity (3) (0 failures) and the exact ES equation.
* Classification: N=0 (equality) 17,947, all with `4hR′=dY`; strict 1,208, all with `h=1` and `R′=N/4`; N>0 other
  1,275; N<0 901.
* For every "N>0 other" case, `R′|(dY+N)²`, `R′|h²G²N²` and the G bound held.

The last two classes are the small-p exceptions of EIGHTH and §1: they are nonempty at small sizes, as expected.
Nothing here tests the sparsity exponents.

## 2. §2 lock — checked line by line

* `pY≡−4Gv² (mod k)`: from `dY≡−v` and `4Gdv≡p`. ✓ `k≥dY≥d>p/(4Gv)≥p^{.88}/4`, `x/k≤Gv`, `x/k≤Gv/Y`. ✓
* I, exact equality `YV=4Gv²az²`: `(v,y)=1 ⇒ v²|V`, and `FaV=Gdv` gives `v|Gd`, so `v|d` by `(G,v)=1`. Then
  `v|p=4Gdv−v−dY` contradicts `1<v<p`. ✓ This is the **only** use of `(G,v)=1`.
* The alternatives (the note's constants are weaker than necessary but valid). Large V: `Fa≤2GvY`, so `Fa²≤4p^{.48}`.
  In I, `0<1+4Fa²z²=O(p^{.60})<k`. In II, `|YFa²z²−Gv²|=O(p^{.72})<k` forces equality, hence `Y|G`, which is
  impossible. ✓ Large a: `FV≤8G²v³`, so `FV²≤64p^{.60}`. The I and II congruences obtained after multiplying by
  `FV` (and by `Y²`, resp. Y) are correct, with `aFV=x`, `px≡4x²` and `xY≡−Gv²`. In I the dividend is positive and
  `O(p^{.84})`. In II, `YFV²=Gv²z² ⇒ Y|Gz²`. The valuation argument (`2v_q(z)≥2e−1 ⇒ v_q(z)≥e`) gives `y|z`
  using squarefreeness **of G only**: y need not be squarefree, and §4 uses `y=4G`. ✓
* "Sufficiently large": the binding inequality is `64p^{.84}+4p^{.48}<p^{.88}/4`, i.e. roughly `p^{.04}>257`,
  `p≳10^{60}`.

**Replay (s2).** 12 random §2 instances in the stated range: `log₁₀p∈{62,66,70}`, G squarefree, `(G,v)=(v,y)=1`,
`G,v<p^{.06}`, `y<400`, and d a smooth part times a large prime, so that x is fully factored. Brute force over every
`F|x`, `a|x/F` with `(az,x/F)=a` and `z<y`, both types, up to 2.9·10⁷ checks per instance, found **no lower-debt
lift** in any instance. ✓

**Replay (s3), outside the range.** At `p<10⁷` the lock **fails** in 216 of 563 §3-shape instances and in 129 of 598
§4-shape instances. For example, at `p=4909` (`y=3`, `m=41`, `t=10`) there is a Type I lift of debt 1. This is not a
counterexample, since §2 requires `p≳10^{60}`, but it shows that the threshold is real and that the "unrestricted
minimum" claims are purely asymptotic.

## 3. §3 equality construction and supply — checked

* **Algebra.** `p=4ytm−v` from (4). `k=v+4ty²≡3 (mod 4)`, `x=4ytv=(p+k)/4`, `C=4yt`, and the old lift (`F=y`,
  `u=4ty`, gcd `(4ty,4tv)=4t=d`) satisfies `k|p+4Gu²`. The third denominator `pv/y` is nonintegral. At `k′=v`:
  `x′=ytm`, `p+4ty²=v(16yt−1)`, quotient `c=(m+y)/v=4`, `Fac=4yt=C` (retained), and `R′=ty²|C²`, `x′=Ck′−R′`. (5)
  is equivalent to (4). ✓
* **Remark (form).** (5) is exactly the Elsholtz–Tao "Type I" identity `4abcd=an+b+c` with `(a,b,c,d)=(4,y,m,t)`.
  The new lift has **debt 1**: it is a complete payment, not a descent step. §0 Scope says this ("manufactured from
  data giving a classical two-divisor payment already"). The §0 **Result** sentence ("for almost every prime … a
  transfer …") does not, and a STATUS-only reader could misread it as an almost-all descent theorem.
* **Hypotheses of §2 and §1.** `G=y` is odd and squarefree, `(y,v)=(y,m)=1`, `v>1`, and
  `v≤P^{.04}/4+P^{.004}≤P^{.06}`. Also `k<p` (since `4yt(m−y)>(m+y)/2`), `0<k′=v<p`, and the price
  `hv=v≤P^{.06}`. ✓
* **Equivalence (7)⇔(4).** Use `(16y,m)=1` (m is a prime `>2y`) and `s=(4p+y)/m≡−1 (mod 16y)`; then `t>0`. Under
  `p≡1 (mod 4)` this gives `m+y≡12 (mod 16)` automatically. y must be odd, since otherwise v is not integral. ✓
* **Model.** For fixed p the class `−4p−y mod 16y` is a unit. For fixed m at most one y can hit, since
  `m|y−y′` is impossible. Conditional on p mod 4 and mod every y, the indicators for distinct m are independent
  Bernoulli variables with sum of means S(p), so the variance is at most S. ✓ Main term (8): `∑_{m∈(P^{.03},P^{.04}]}
  1/m≈log(4/3)`. BV applies with moduli `16y≤16P^{.004}≪U^{1/2}` for `U≥P^{.03}`, with the maximum over classes
  (so the bound is uniform in p), and dyadic partial summation makes the error `o(1)`. ✓
* **Transfer.** First-moment tests are single reduced classes mod `4ym`. Pairs are incompatible or single classes
  mod `4·lcm(y,y′)·lcm(m,m′)≤4P^{.088}<P^{1/2−ε}`, and the Li normalisation reproduces the model probabilities
  `1/(φ(y)φ(m))` exactly. ✓ Multiplicity is at most `τ(q)⁴`. The Cauchy–Schwarz step with `E(q)≪P/q` and
  `∑τ⁸/q≪(log P)^{256}` is correct (the main term `P/(φ(q)log P)≪P/q` as well). ✓ Chebyshev gives
  `O(P/(log P)²)` exceptions. ✓
* **Sizes (scope, not an error).** 𝒴 (odd squarefree y in `(P^{.002},P^{.004}]`) is **empty until `P≳3^{250}≈10^{119}`**.
  The weighted density of odd squarefree y under `1/φ` is 1/2, so `μ≈(log(4/3)/8)(.001 log P)≈3.6·10⁻⁵ log P`. "≫log P
  pairs" therefore becomes ≥1 pair for most p only when `log P≳10⁵`. The BV constant is ineffective (Siegel).
* **Scaled mechanics sanity check (s4).** This is not the theorem's ranges. Take `P=5·10⁶`, odd squarefree
  `y∈[3,45]` and primes `m∈[100,3000]`, over all 157,987 primes `p≡1 (mod 4)` in `(P,2P]`. Model mean 0.1151, actual
  mean 0.1157, actual variance 0.1155: Poisson-like, as the variance bound predicts. ✓
* "Brun–Titchmarsh" in the label is superseded by (8) and can be dropped or marked inessential.

## 4. §4 strict row — checked

* `p=4Gk′d−v` from `h=1`, `y=4G`, `v=k′+4G`. `(v,4Gk′)=1` (k′ is a prime `>4G`, so `k′≠G`), `−v≡1 (mod 4)` and
  `(N₀,4Gk′)=4`, so Dirichlet applies. ✓
* `k=v+16G²d<p` for `d>v/(2G(k′−4G))`. ✓ The start is unpaid since v is odd, so `16G²∤pGv`; the note does not say
  why. ✓
* `N=4G`, `Y=16G²=4GN`, `R′=G|G²d²`, `nk′=p+4G`, `x′=G(dk′−1)`, lift `F=G`, `u=1`, `c=d`, second denominator `pGd=pC`.
  The ES identity was verified. ✓ §2 applies with `y=4G`, which is not squarefree (fine, see §2 above), once
  `p≳10^{60}` and `G,v,4G≤p^{.06}`. That threshold depends on G and k′ and should be stated.

**Replay (s3).** All 563 §3 and 598 §4 instances (`p` up to ≈2.5·10⁷ for §3, ≈1.5·10⁶ for §4) passed every
asserted identity: (1), (3), (4), (5), the lift congruences, `R′|C²`, `x′=Ck′−R′`, `nk′=p+4R′`.

## 5. Screens

* **F1 (needs a fix).** The stated reason ("the variable prime m … has a signed congruence") is vague and points at
  the wrong factor. The real and clean obstruction is on the cofactor `D=16yt−1≡3 (mod 4)`. By reciprocity
  `(y/D)=(−1/y)(−1)^{(y−1)/2}=1`, so `(−y/D)=−1`, while `D|4n+y` at `n=s²` requires `(−y/D)=+1`
  (`(s,D)=1`, since a common prime would divide y and `16yt−1`). Hence **(4) never holds at any square n**.
  Replay (f1): odd `s≤1199`, odd `y<60`, 140,126 divisor checks, 0 hits. F1 passes for this reason.
* F2, F3 and F4 are adequate (distribution statement, primality used, no restricted-family claim).

## 6. Required fixes (by location)

1. **§0 Result.** Append that every §3 instance is already an ES solution by the classical identity (5)
   (Elsholtz–Tao Type I with `a=4`) and that the new lift has debt 1. This is a relabelled one-step payment, not a
   descent result.
2. **§0 Scope (or §3).** Pin the sizes:
   * 𝒴 is empty below `P≈10^{119}`;
   * `μ≈3.6·10⁻⁵ log P`;
   * the BV constant is ineffective;
   * the §2 lock needs `p≳10^{60}`, and fails often at accessible sizes (s3 counts above).
3. **§0 Review / label.** Cite EIGHTH §5's reviews G (`e37b0957f`) and H (`8c141ee11`). Say "Type II" explicitly in
   §1, since EIGHTH §5 covers Type II starts only. Drop Brun–Titchmarsh or mark it inessential.
4. **§1 proof.**
   * Spell out `dY+N≡4CN (mod R′)`.
   * State that the `y≤P^{1/6}` branch uses `Y≠4hGN` to fix d.
   * Replace "the order of exceptions in EIGHTH (9)" with the explicit union: (9) ∪ `P^{5/6+o(1)}Z²+P^{1/2+o(1)}Z²`.
   * Remark that strict-row cases with `y>P^{1/6}` are themselves exceptional.
5. **§2.**
   * State `y>1` (the case `y=1` is trivial).
   * Say "squarefreeness of G" (y may be non-squarefree, as in §4).
   * Give the explicit size condition (`p^{.04}>260` suffices).
6. **§4.** Say why the start is unpaid (v is odd), and that the threshold for §2 depends on G and k′.
7. **F1 row.** Replace it with the `D=16yt−1` Jacobi obstruction above.
8. **Triage line.** "NULL for STATUS" is right. Optionally add that §1 is BARRIER-SCOPED, to be merged into EIGHTH's
   eventual FRONTIER §6 line.

## 7. Coverage and what was not checked

* **By hand:** all of §§1–4 and the §0 claims, against EIGHTH §5's statement and Reduction. I did **not** re-prove the
  EIGHTH §5 sparsity counts, (10) or Rankin, which were taken as reviewed elsewhere.
* **Not verified:** BV, PNT in APs, and the precise `τ⁸` Euler-product exponent (only the qualitative step).
* **Numerical replays:** these cover the algebra and identities (s1, s3), the §2 lock in range (s2, 12 instances),
  the scaled moment mechanics (s4) and F1 (f1).
* **No numerical test is possible of** the §3 almost-all statement in its own ranges (𝒴 is empty below `10^{119}`), or
  of any exponent in §1.

Scripts were run in `mktemp -d` scratch (`/tmp/tmp.sJkET3ifNT`), with `ulimit -v ≤2 GB`, `timeout ≤120 s`, one process,
`uv run --offline --no-project`, each under 25 s.
