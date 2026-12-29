# Review B of z126 TWINS (`notes/z126/TWINS.md` at `f5a4d1fe7`): independent hostile check (Opus)

Reviewer: Opus (Claude), the other lab from the Astra author. Scope as assigned: §§4–5 line by line (small and moderate slots, the long Type I variable); setup and algebraic uniformity; interfaces to §§2–3, 6–7; the §0 claims. §§2, 3 and 6 were taken as stated apart from the interface checks listed in §3 below. Diff `c284767f2..f5a4d1fe7` touches only the note (185 lines), with no scripts or data.

## Verdict: **ACCEPT-WITH-FIXES** (the fixes are minor; none is a proof gap)

I found no flaw in §§4–5. Every displayed identity in them is correct, the case analysis covers every ES triple that contains the slot, all the resultants and discriminants are nonzero for the stated reasons, and the bounds are uniform in `K,n,h,g,B,j`. No CLAIMED proof of ES. No major flaw. Triage **BARRIER-SCOPED / METHOD-CX** and **STATUS delta: none** are both agreed.

## 1. Line-by-line findings, §§4–5

**Setup (§2 (2)).** From OFFAXIS (1), `ph = 4Ksxr−4Kx²−r²`, so `F = 4Knxr−p = (4Kx²+r²)/h`. This holds at **every** point of an orbit, reduced or not, which is all that §§4–5 use. Checked symbolically.

**§4, the bound `x,r≤U`.** We have `4Kx²+r² = hF ≤ 4hX ≤ 4T^{1.1}h` and `h≤√N≤T^{ε/2}`. So `r≤2T^{.55+ε/4}` and `x` is smaller still. ✓ (generous).

**§4, (6).**
* *Type I.* `X=gAC` and `4gAB=pH+1`, `A+B=HC` give `FH=4gA²+1`, with `D=gA²|X²`. ✓
  - One unstated step: every Type I triple has this form, and WLOG the slot is the `gAC` entry. This is the ET parametrization; cite it.
* *Type II.* The note writes "`F|a+b` with `ab|X`". This is correct, but only because `gcd(F,X)=gcd(p,X)=1`. Without coprimality the criterion `ab|n, m|a+b` fails: for example `2/4=1/3+1/6`. The note says only "X is a p-unit"; the gcd step should be explicit. `D=bX/a` divides `X²`. ✓
* *Coverage of cases.* `X` is a p-unit, so the triple is either `(X,Y,pZ)` or `(X,pY,pZ)`. These are exhausted. ✓

**§4, the three-bin cover.** `r=t₀t₁t₂`, `D=d t₁t₂²`, `d|(Knx)²`.
* Prime by prime, put `e₂=max(0,f−k)` and `e₁=f−2e₂`. This realises every `D|X²`, **including when `gcd(r,n)>1`**. The note never asserts `(r,n)=1`, and the argument does not need it.
* It is a cover, not a bijection. That is harmless.
* Replayed on 300 random `(Knx, r)` pairs, all of whose divisors are covered, with `r` chosen to share primes with the other factor.

**§4, the resultants.** With `Q=c²z²+4Kx²` (the roots `±2i√K x/c` are nonzero and purely imaginary), the six cases give these nonzero integers (sympy):

|i|`4D+1`|`D+X`|
|---|---|---|
|0|`(4dt₁t₂²+1)²`|`c²(4K³n²x⁴+d²t₁²t₂⁴)`|
|1|`64Kd²t₂⁴x²+c²`|`4Kx²(Kcnx+dt₂²)²`|
|2|`(16Kdt₁x²−c²)²`|`4K²x⁴(Kc⁴n²+4d²t₁²)`|

The only one that can vanish is `i=2, 4D+1`. It vanishes iff `(t₀t₁)²=16Kx²dt₁`, which is excluded because `r` is odd, exactly as in the note. ✓
* The Bézout identity over `ℤ[z]` (no division by leading coefficients) is correctly invoked. Both factors `t_j,t_k` are fixed individually, so `D` is a polynomial in `z`. ✓
* The count `U·T^{o(1)}·U^{2/3}log U` gives `U^{5/3+o(1)}` and `≪T^{.92}`. ✓
* Wording nit: "the linear term is positive" should say "all coefficients are nonnegative, so every real root is ≤0".

**§5.**
* *Type II is excluded.* Type II forces `X≤p/2` at **every** T, not only "at large T". ✓
* `Y≤p/2`, `gC≤Y≤2T`, `j>0` (from `Y>p/4`), `F≪T²`. ✓
* `Hj=4gB²+1` and `Fj=p²+4gC²` were verified symbolically.
* *Identity (9).* `K(NF²−16X²)=[Kn(4Kx²−r²)]²` holds identically in `K,n,h,x,r`. ✓
  - Note: `f(C)` is never 0, because `4Kx²≠r²`. The "zero values cost at most four" caveat is therefore unnecessary, though harmless.
* *The quartic.* With `X=gC(HC−B)`, `p=4gBC−j` and `F=4gHC²−8gBC+j`, and since `H=(4gB²+1)/j∈ℤ`, the quartic `f∈ℤ[C]`.
  - Its leading coefficient is `16g²H²(N−1)≠0`.
  - The two factors `√NF±4X` have:
    - leading coefficients `4gH(√N±1)≠0`;
    - discriminants exactly `16g(gB²−N∓√N)`, which are nonzero because `√N∉ℚ` (`K>1` squarefree);
    - no common root: one would need `X=F=0`, hence `p=0`, but `p=−j` at `C=0` and `p=−1/H` at `C=B/H`.

  So `f` has four distinct roots, and for `q∤2·lc·disc` its reduction mod `q` is not a constant times a square. ✓
* *The square sieve.* Read as `#{C} · (π/2)² ≤ πL + π²·O(L^{2/3})`, it gives `≪L^{2/3+o(1)}`. ✓
  - Uniformity: there are `O(log T)` bad primes, and an `f(C)` of polynomial size has `O(1)` prime factors `q≍L^{1/3}≥T^{1/60}`. Both are uniform in the tuple, and both are `≤π/2` for large T. Weil's constant is absolute and CRT factorises the complete sum.
* *The totals.* `Σ_{gB≤2T^{19/20}} L^{2/3} ≤ T^{−1/60}·Σ 2T/(gB) ≪ T^{1−1/60}log²T`, times `T^{o(1)}` divisors `j`. ✓
  - The test is only a **necessary** condition, which is the right direction for an upper bound.
  - Unreduced packets are included, because nothing in §5 uses reduction. ✓
* **Observation (not a fix).** §§4–5 use `N≤T^ε` only through `h` in `U` and the `T^{3ε}` parameter count. The bottleneck that forces the tiny ε is §6.

## 2. §0, §1 and §7 claims

* **§1 numerics** (replayed).
  - `753001` is prime, with `K=11`, `b=10`, `3p=4·11·395·130−397`, `m=51341`, `C=17114`.
  - Both triples are exact: `(205364, 2259004, 425258067751)` and `(188254, 9665148614, 425258067751)`.
  - Their traces are `m(K+1)²=7393104` and `K(m+1)²=28996010604`. The CORNERS packets have `11·1191²=15603291`, so the §0 phrase "pays at a different trace" is **true but never shown**: the note does not compute any trace (fix R1).
  - The `m≡2 (3)` and `−p≡(4K+1)/3 (4K)` derivations check out.
  - I did not check the GEOM_LATTICE "(e,b)=(K,1)" reading.
* **§7 arithmetic.**
  - The pieces are `max(.92, 1−1/60=.98334, .982)+3ε`, which is `<.984`. ✓
  - The tail (5) with `Y=T^ε` gives `T^{1−ε/6+o(1)}`, and `1/600000>10⁻⁶`. ✓
  - The union of the two exceptional sets gives the §0 statement. ✓
* **Scope honesty** (fix R2).
  - Every inverse trace has `N≥9K≥18` (OFFAXIS §1). So for `T<18^{100000}≈10^{125527}` the small-trace class of §§4–6 is **empty**, and (5) with `Y<18` is the trivial bound.
  - The theorem therefore has no content in any range one could compute. It is effective in principle, but purely asymptotic, and the saving `10⁻⁶` is unoptimised.
  - §0 should say so, so that "power-sparse" is not read as a numerical statement.
* **The exceptional set is genuinely nonempty**. This is a positive control I suggest adding. At OFFAXIS §5's `p=16101961` (`K=11, n=6, h=42771`), the trace is a twin with `v=3` and `H=14257=1+4Kn²v²` (so `k=1`). Both orbits satisfy (4), with `x−nvr≡0 (H)`:
  - for `(x,r)=(11,5545)`, `11−99810=−7H`;
  - for the root-one orbit `(x,y,r)=(99817,156809,1)`, `99817−18=7H`.

  That second orbit is itself the Type I triple `(Knx,Kny,pKxy)`, which I verified exact. So both integral slots of a twin packet pay at this prime. This matches the note's statement that the result is not pointwise, and it also confirms the (3)–(4) interface on a real twin.
* **Label.**
  - "PROVED rel." is appropriate, but the rel-list should name the ET Type I/II parametrisation of **all** solutions explicitly. It is used in (6) and (8), not only "as in GEOM_LATTICE".
  - The `Review:` line must be updated.

## 3. Independent replay and coverage

The replay used uv with sympy 1.14, `ulimit -v 4 GB`, one process each, each under 90 s, from scripts in `/tmp` that were not committed (as the brief requires).

1. **Symbolic** (sympy): (2), (9), the three (8) identities, the §5 leading coefficients and discriminants for both signs, the values of `p` at the roots of `X`, and the six §4 resultants. **All pass.**
2. **Exhaustive test of the necessity of (6).** For all primes `p≡1 (4)`, `5<p<260`, and all p-units `X` with `p/4<X<6p`:
   - this is 17020 slots, of which 292 pay;
   - "pays" was decided exactly by `∃a,b|pX: F|a+b` (cross-checked by brute force at `p=5,13,17,29`, `X<4p`);
   - every paying slot satisfies (6).

   For the large-X regime, with `p∈{13,17,29,37,41,53,61}` and `6p≤X<3p²`, there are 30420 slots, of which 1 pays, and that one satisfies (6).
3. **The three-bin cover**: see §1.
4. **§1 numerics and the p=16101961 control**: see §2.

**Not checked:**
* the proof of the §2 compression lemma (word, sign and shear growth) beyond the one-instance interface check above;
* the per-tuple lattice count of §3, which I only skimmed: the `k=1` and `k≥2` tuple bounds and the `N^{1/6}` majorant were rechecked by hand, but the slope separation and the `2^{ω(h)}` root count were not re-derived;
* §6's curvature estimate (12), van der Corput and Erdős–Turán, of which only the exponent arithmetic was checked;
* the upstream OFFAXIS §§1–3, the GEOM_LATTICE equivalence in §1, and priority.

## 4. Required fixes, by location

* **R1 (§0 first sentence, §1).** Display the traces of the two paid readings (`m(K+1)²`, `K(m+1)²`; `7393104`, `28996010604` at 753001) against the CORNERS trace `Kh²` (`15603291`). Either state the general inequality or restrict the claim to the example.
* **R2 (§0 Scope).** Add the following:
  - the result is asymptotic only;
  - it is vacuous below `T≈18^{10⁵}`, because inverse traces have `N≥18`;
  - `10⁻⁶` is not optimised;
  - the exceptional set is nonempty, citing `p=16101961` as above (recommended as a §7 control).
* **R3 (§4, (6)).**
  - In Type II, state `gcd(F,X)=1`. This is what makes `ab|X, F|a+b` necessary, and the general criterion fails without it.
  - In Type I, state that ET's parametrisation covers every Type I triple, and that WLOG the slot is `gAC`.
* **R4 (§0 Label and Review).**
  - Add the ET parametrisation of all Type I/II solutions to the rel-list.
  - Replace "none (author self-check)" with the cross-reviews.
* **R5 (wording, optional).**
  - §4: "linear term is positive" → "all coefficients are nonnegative".
  - §5: "At large T this rules out Type II" → "Type II forces `X≤p/2`".
  - §5: drop or justify "zero values cost at most four" (`f≠0` since `r` is odd).
  - §4: optionally note that `(r,n)` may exceed 1 and that the cover still works.

## 5. Debate and challenge points (no change required)

* **Usefulness.** The theorem bounds a *transfer method*, one that retains an old integral denominator of a twin packet, and not ES. Because it is non-pointwise, the 16101961 control shows that it cannot forbid any particular transfer. Its value is as a FRONTIER §6 METHOD-CX line. Where possible it should be merged with the existing OFFAXIS/CORNERS same-trace transfer line, since the root cause is the same: an inventory at one trace.
* **Robustness.** §§4–5 are not the bottleneck: including the `T^{3ε}` parameter cost, they tolerate, for example, `ε=10⁻³` (`.9834+.003<1`, `U^{5/3}≈T^{.92}`). Strengthening the theorem means improving §6, not §§4–5.
