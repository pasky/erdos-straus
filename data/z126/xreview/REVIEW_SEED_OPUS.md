# REVIEW_SEED_OPUS: hostile cross-model review of z126 SEED §§1–4

Reviewer: Claude Opus (Pi side agent z126-rseed). Author lab: GPT (Astra). Object: `notes/z126/SEED.md` at `6b43c64b7`
(diff `c284767f2..6b43c64b7`, which touches only that note: no scripts or data were committed). Scope of this review:
§0 as it bears on §§1–4, and §§1–4 line by line, including every uniformity and input hypothesis of Theorem D and whether
they cover D's use in §6. **§5 onward is not reviewed here** (it is reviewed separately), except for the check in §3 below
that §6's call of (3) satisfies D's hypotheses.

## 1. Verdict

**ACCEPT-WITH-FIXES** for §§1–4 (Theorem D, the Lemma, the large and small parameter counts). I found no mathematical
error and no gap that changes a statement. The fixes are wording, scope and a few missing lines (§4). Triage
**BARRIER-SCOPED** is right for §§1–4: the result is a positive-density no-go for the strategy of requiring a second
same-trace orbit (OFFAXIS §3) at every hard prime. It says nothing about ES at any prime. STATUS delta `none` is
appropriate. **No CLAIMED proof, no major flaw.** Label PROVED rel. (OFFAXIS §§1,3, reciprocity, divisor bound, upper-bound
sieve, Mertens, Siegel, fixed-AP PNT) is correct for §§1–4, but should say *ineffective* in §0 (F1).

## 2. Line-by-line check

**§1 setup.** (1)–(2) follow from OFFAXIS (1),(4): `Axy=A x(sr−x)=ph+r²` gives `h(4Knxr−p)=Ax²+r²`, so `F>0`, i.e.
`Knxr>p/4`, and `Knxr<p` is OFFAXIS (4). `K≥2`, `h≡3 (4)`, `(K/p)=−1`, one reduced point per orbit, and equal h
(hence n) at a fixed N are OFFAXIS §§1,3 part 1. Checked.

**Corollary to D.** If `p≡1 (8)` and `(p/ℓ)=1` for all odd `ℓ≤B`, reciprocity gives `(K/p)=1` for every squarefree K with
all prime factors `≤B`, so a double needs `K>B`. The six hard classes mod 840 are all `≡1 (8)` and squares mod 3, 5 and 7,
so compatible digits exist and `840 | L`. With fixed L, fixed-AP PNT and dyadic summation give relative upper density
`O_ε(B^{−1+ε})`. Taking B large gives positive lower relative density of nondoubles in a subclass of positive density.
Correct. But B, and so the density, is **ineffective** through Siegel (F1).

**Lemma, (4).** I checked these with sympy (`expand`):
* `Q(ξ₁,r₁)Q(ξ₂,r₂)=A M̃²+C̃²+As M̃ C̃` for `M̃=ξ₁r₂−ξ₂r₁` and `C̃=A(sr₁−ξ₁)ξ₂−r₁r₂`, identically;
* the flip `(M,C)→(M+sC,−C)` preserves (4);
* `p(M+sC)=As x₁x₂−x₁r₂−x₂r₁` in the mixed case.

Integrality mod p from the common slope, `M>0` from the ordering, `C≠0` from `A=4K` being a nonsquare (`K≥2` squarefree),
and `C>0` in the `(x,x)` case (`y₁≥sr₁/2`, `x₂≥2r₂/(As)`) all hold. So does `M+sC≥0` by `As x_i≥2r_i`, with the equality
case ruled out by homogeneity. Missing line: after ordering, the other mixed orientation `(ξ₁,ξ₂)=(x₁,y₂)` is impossible,
since `x₁/r₁≤s/2≤y₂/r₂` (F3).

**Descent and tree.**
* (+) step: `w>μuv`, and the new `w=(u²+v²)/w<max(u,v)` because `u≥√8`, `v≥1`, `μ>2`.
* (−) step: if `t≤(μ/2)bw` then `b²≥t²+w²`, a contradiction. So `t>max(b,w)` and `|t′|<max(b,w)`.
* Only the (+) step changes h, and it changes it by `−AnMC≡0 (4)`, so `h mod 4` is preserved. C stays odd, so only u can
  vanish. That happens exactly when `v=w`, which forces the predecessor `(μv²,v,v)` and, by the gcd, `v=1`.
* So every node descends through `(μ,1,1)` to `(0,1,1)`, and `H≡h≡3 (4)` *for packet-derived h*.
* Plus-node bound: the parent minus node has maximum `≥μ` and other entry `≥1`, so `w≥μ²+1` and `h≥H(1+4Kn²H²)`.
* Weights: `(a,b)→(a+b,b)` or `(a,a+b)` is the Stern–Brocot/Calkin–Wilf tree, so the pair determines the node. The new
  largest entry exceeds `(μ/2)×` the product of the other two in both signs, which gives `w≥(μ/2)^{a+b−1}` and the
  `O(log²Y)` count.

All checked by hand. Two statement-level precisions are needed (F2):
* The count is of triples **with `gcd=H`**.
* `H≡3 (4)` is not a property of (4) itself: `(M,C,h)=(1,1,9)` solves (4) at `K=2,n=1` with `H=1`. It holds only because
  the packet supplies `h≡3 (4)`. The proof says this ("proving `H≡h≡3`"), but the Lemma statement reads as unconditional.

**(5).** If the two F's were equal, they would give equal `x r` and equal `Ax²+r²` (the same h), hence the same pair
`{Ax²,r²}` (A nonsquare excludes the cross match), hence the same packet. Both F's are `≡−p (4Kn)`, so `max F≥4Kn+1`. With
`x,r<p/(Kn)` this gives `h<(4K+1)p²/(4K³n³)`. Combined with the height bound, `K³n⁵H³≪p²`. Correct. ("At least 4Kn" is
really `>4Kn`; harmless.)

**§3.**
* The root condition is correct: `(Ax,h)=1` since `(r,h)=1`, and `≤2^{ω(h)}` choices of α because `(A,h)=1` with h odd.
* Dyadic boxes: `TR≍X/(Kn)`, and `x/r∈[2/(As),s/2]` spans a ratio of `Ks²`, hence `O(log 2Knh)` boxes.
* Determinant gap: `xr′−x′r≡0 (h)` and is nonzero for distinct primitive pairs. This gives (6): `p` is fixed by
  `(K,n,h,x,r)`.
* Bullet 1: `Σ_{Kn^{5/3}H≪X^{2/3}}1≪X^{2/3}log X`, times `log²X` (tree, `h≪X²`), boxes and `2^{ω(h)}`, gives
  `≪X^{2/3+ε}`.
* Bullet 2: dyadic h from `Kn²H³` gives `≪(K²n³H³)^{−t}log²` per `(K,n,H)`. This converges for `t>1/2`, with tail `B^{1−2t+δ}`.
* Large regime: `X Σ_{Knh>X^.01}(Knh)^{−1+ε}≤X^{1−.0025}Σ(Knh)^{−2/3}`.

All correct.

**§4.**
* `P=Q(x,αx+hj)/h` is integral by `α²≡−A (h)` and `h|s`. `disc P=disc Q=16K(Ks²−1)`. `Δ(nh)²=16N(N−1)` is a nonsquare.
* Sides: `x≤√(Xh)`, `r≤2√(Xh)`, and shear `αx/h≤x`, so the perimeter is `≪X^{.505}`.
* Local densities: `1−(1−1/ℓ)(1−χ/ℓ)` for zeros and `(ℓ−χ)/ℓ²` per unit value. Bad odd primes give `≤2ℓ` points (or 0).
  Then `φ(ℓ)·(ℓ−χ)/ℓ²=(1−1/ℓ)(1−χ/ℓ)` does restore exactly the omitted sieve factor, and it is `<1` for `ℓ≥z`. This is the
  device that makes the bound uniform in L without double counting the L-primes. Correct.
* Remainder: `Σ_{d≤X^{.05}}τ_k(d)((Ld)²+Ld·X^{.505})≪X^{.61}`, over `≪X^{.01+ε}` tuples, which is `≪X^{.998}`.
* Euler products: the comparison with `1/L(1+1/log z,χ₀)` uses only `Σ_{ℓ<z}log ℓ/(ℓ log z)=O(1)` and
  `Σ_{ℓ≥z}ℓ^{−σ}=O(1)`. Its correction term is `O(log log Δ)`, which is `Δ^δ`.
* `1/L(σ,χ₀)≪f^δ` by the case split (trivial `≪1/(σ−1)` versus Siegel plus `|L′|≪log²f` and the mean value theorem on
  real σ). This is the correct direction: an upper bound on `1/L` needs a lower bound on L.

(3) follows with `t=1−O(δ)`, `Δ≪(Knh)²`. The upper-bound sieve of dimension 2 is applied correctly: `1−g(ℓ)≥(1−1/ℓ)²`,
`ℓ≥3`, `D=X^{.05}`, `z=X^c`, and the only values sieved are prime values `>X>z`. I did **not** re-derive the
sieve inequality itself (standard).

## 3. Uniformity and input hypotheses of D, including its use in §6

* The constant depends only on ε. It is uniform in `B≥2`, in the residue a and in `L≤X^{.001}`, `L=8·(odd squarefree)`.
  It is ineffective.
* Implicit hypothesis: `a≡1 (4)`, needed for compatibility with `p≡1 (4)`. Say so (F4).
* L being squarefree is used only to keep the local factors at primes; 8 contributes `O(1)`.
* The `X^{.998}` term is `o(X/(φ(L)log X))` exactly because `φ(L)≤X^{.001}`. So D is non-vacuous throughout its range.
* §6's call: `L≤U=X^{1/A₀}≤X^{.001}` (`A₀>1000`); L is 8 times distinct odd primes (`≤B` and q's in `(B,2B]`); `B=c log U→∞`.
  With `ε=1/2` the main term is `O(B^{−1/2})·X/(φ(L)log X)=o(·)`. D needs nothing about the size of B relative to X.
  The **lower** count of primes in the class comes from STEER §4, not from D, and I did not review it.

## 4. Required fixes, by location

* **F1 (§0 Result/Label, §1 corollary).** State that the density, and the B needed for it, are **ineffective** (Siegel).
  §4 says so, §0 does not.
* **F2 (§2 Lemma statement).** Make the tree count "triples of (4) with `gcd(h,M,C)=H`". State `H≡3 (4)` as a consequence of
  `h≡3 (4)` (OFFAXIS), not of (4): `(M,C,h)=(1,1,9)` at `K=2,n=1` has `H=1`.
* **F3 (§2 proof).** Add the line excluding the orientation `(x₁,y₂)` after ordering: `x₁/r₁≤s/2≤y₂/r₂`.
* **F4 (§1 Theorem D).** Add `a≡1 (4)`. Say explicitly that the sieve runs over all lattice points of the parallelogram,
  not only reduced ones, which is harmless for an upper bound. Say that the dimension-2 sieve constant is absolute.
* **F5 (Screening, wording).** "Disprove a uniform strategy" should name the strategy: "rule out any strategy requiring a
  double trace at every hard prime (positive-density exceptional set, ineffective)".
* **F6 (optional).** `A=4K` clashes with OFFAXIS's matrix A. "Maximum at least 4Kn" should read `>4Kn`. Cite classical
  Markov-type tree counting (e.g. Zagier's Markoff-number count) for the `log²` tree bound. This is not a priority issue:
  no priority is claimed.
* Update `Review:` in §0 once the §5+ review lands.

## 5. Independent replay (scripts in /tmp, not committed; all single process, <100 MB, <15 s)

* **Exhaustive reduced-packet enumeration** (C). The script enumerates all `(K,n,x,r)`: K squarefree, `(K/p)=−1`,
  `Knxr∈(p/4,p)`, `h=(Ax²+r²)/F` integral, `(h,r)=1`, `x≤y`, `2r≤Asx`. It covers all 2085 primes `p≡1 (4)` with
  `p≤40000`, giving 243350 reduced packets.
* **Doubles.** There are **52 double traces at 52 distinct primes**, and the maximum orbit count is 2. Every double
  satisfies all of the following:
  * same h on the trace;
  * (4) with `M,C>0` from the stated recipe, including 17 cases needing the mixed flip;
  * `H≡3 (4)` (`H=3`: 48, `H=7`: 2, `H=11`: 2);
  * the height bound, tight `h=H(1+4Kn²H²)` in 50 of 52;
  * integer descent to `(0,H,H)`;
  * F's distinct, with `max F>4Kn`;
  * (5) with the explicit constant `(4K+1)/(4K³n³)`.
* **Kernels.** K is 2 (41), 5 (6), 3 (2), 11 (2) and 14 (1). Among the 108 hard-class primes there is one double,
  `p=23041≡361 (840)`, with `K=11` (as reciprocity forces: `K` must have a prime factor `≥11`), `h=1191=3·397`, tight.
  OFFAXIS's `p=733`, `h=219=3·73` pair is reproduced, and it is tight too.
* **Tree versus brute force.** All solutions of (4) with `h≤3·10⁵`, at `(K,n)=(2,1),(3,1),(5,2),(2,3)` and all H, are
  exactly the plus nodes of the tree (60/49/19/20 solutions).
* **Local densities.** Zero and unit-value counts of P mod `ℓ≤23`, at 40 random packets, match the stated formulas (268
  cases, 0 mismatches).

**Not checked:**
* §§5–6 substance (separate review);
* the STEER §4 input;
* the classical sieve, Siegel and PNT statements themselves;
* any asymptotic constant (finite data cannot test (3));
* literature priority.
