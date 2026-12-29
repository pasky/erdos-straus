# Hostile cross-lab review: z131 MICRO at `cace352f9` (Opus)

Reviewer: Claude Opus (side agent z131-rmicro), independent of the Astra author.
Object: `git show cace352f9:notes/z131/MICRO.md` (the only lane file in `a0563abc2..cace352f9` besides TWO and COVER, which
are inputs). Inputs read at their pins: CORREL `48288297a` (all, §6 in full) plus the reviewed diff to `HEAD`; DENSE
`76f61b8d4` §§1–3; FLIP `56f6ae5e3` §3; COUNT `e3bf33684` §§2–3; DUAL `43e4c4382` §§2–3; COVER `d0f247406` (all) plus the
diff to `34d59edc1`; CHARGE `a0563abc2` §3; TWO `1f084f40f`.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the deductions. The required fixes concern pins, the
label's account of which statements are re-derived here, and the precise quantifiers of (M). **No CLAIMED proof of ES.** The
note does not claim one and does not imply one. **Triage: NULL** (pointwise partial descent; at most a WAVES line, plus
optionally one FRONTIER §7 clause on the scale). STATUS delta none, agreed.

## 1. What the note claims, restated

At fixed large p in the six classes, with `l=log X`:

* **(U)** For `exp(L^.95)≤X≤p^.05` there are at least `X l^−.41` values of b with three locked Type II minima
  `(1,H)→(H,b)→(bs,c)`. This is PROVED relative to GRH, Hughes via CORREL and the inputs.
* **(C)** For `L^1000≤X<exp(L^.95)` the same holds **if** (M) holds.

The main novelties relative to TWO are:

1. the twist `F=b²+4pg`, with g chosen from a fixed finite list. This avoids GRH for `(−p/r)` on medium primes `r≥l²⁰`,
   which can lie far below `log p`;
2. a ρ that varies with v in the CORREL tilt, instead of the fixed `.55`;
3. `a=.65`, with the conversion constant `.693`;
4. the explicit multiplicity `Q_b`, which is where the scale actually enters.

## 2. Line-by-line checks (substance)

**The three rows (§1, §2 end, §4 end): correct.**
* Integrality: `4g(p+4H²b²/g)≡F mod m` uses `4H≡1`; `4e(p+4(bs)²c²/e)≡c²+4pe mod n`. Also `gcd(m,4g)=1` and `gcd(n,e)=1`.
* Classes and sizes: k is 3 mod 4 and `0<k<p`.
* gcds:
  * `(H,x₀)` divides `(H,p(t+1)/4)=1` by the exclusions mod r for `r|(t+1)/4`. Here `(t+1)/4` is odd, `r=g` is
    impossible since `t≡1 mod g`, and `r|P` is automatic.
  * `x₁=HV` with `mV=p+(H/g)b²`, and `(Hb/g,HV/g)=(H/g)(b,V)=H/g`.
  * `(c,V₂)=1` because a common prime would divide p.
* Credits and debts are exactly `(1,H),(H,b),(bs,c)`, and the drops are strict (`H>8X>2X>b>X>2Y>c`).
* CHARGE §3 lock: I recomputed its (2) for each row. The largest left side is `64(x/k)²R²W⁴`, which is
  `≲X¹⁴·polylog≤p^{.7+o(1)}` against `k≥p^{.95−o(1)}`. W>1, g and e are squarefree, and `g|x₁`, `e|x₂`. The lock gives exact
  unrestricted minima. Upper bounds only are used, so smaller X is harmless.

**The g-selection (§2): correct.**
* The vectors `((g/r))` are near-orthonormal in each block with weight 1/r. The off-diagonal entries are fixed-modulus
  nonprincipal characters, `o(1)` after normalising by `hw→∞`, and the list is fixed.
* Bessel against the unit vector `((−p/r))` gives at most `16(1+o(1))/δ²` bad g per block.
* Overlap uniqueness: `r|1+64pgs²` and `r|1+64pg′s′²` force `gs²≡g′s′² mod r`. Both sides are `<r`, so they are equal and
  then `(g,s)=(g′,s′)`. Hence the deleted mass over all (g,s) is at most the block mass, and at most `8/δ` g lose more than
  `δhw/8`.
* The block sums land in `hw(1±δ/2)`.
* No GRH at conductor p is used on M. The note says so, and it is true throughout §§2–3: (3), (4) and (6) use only CRT
  local densities `(1+(−pg/r))/r` and the M′ block masses, as upper bounds or as the lower bound in the no-hit factor.
* Purpose: M′ makes n-hits and counted F-hits disjoint for `s≤l`, which (6) needs, and σ<1 gives `S≤l`. Verified.

**Supply (2): correct.**
* The q-equidistribution error relative to the main term is `A L² l/√Q`, with `A≤P·L³²·O_g(1)=X^{o(1)}L^{32}` and
  `√Q=X^{1/2−o(1)}≥L^{500−o(1)}`. It is fine down to `L^1000`.
* Splitting for `−pg` is compatible with any unit class mod 4g. Reciprocity turns it into a condition `(q/p)=±1`, of
  density 1/2.
* The t-pool density is `(1/(8φ(g)))log 2` before the cutoffs.
* The ET cosine bound: `E cos²` over units is `≤1/2` since `i<l<r`.
* The exponent `−1+τa(1−log a+log(1−δ))=−.069992>−.07001` (replayed).
* `I_b≤Q_bW(b)` holds since for fixed q all P lie in a single dyad.

**(M) and the scale (the core point): correct and honestly scoped.**
* `ν(A)≥l^{−.07002−.053}` follows from `W≥I_b/Q_b`.
* For `X≥exp(L^.95)`: `Q_b≤(1+o(1))L/l≤(1+o(1))l^{1/19}`, and `1/19=.05263<.053`.
* The threshold `.95` is essentially forced by `.07002+(1/c−1)<.124`, i.e. `c>.9497`.
* At `X=L^1000`, `L/l≈e^{l/1000}`, so (M) is a genuine hypothesis.

I tried two obvious routes to (M) and both fail, which confirms §5:
* *First moment.* Each prime `q∈[X^{1−o(1)},64X]` divides F for at most `2(X/q+1)` b, so `∑_b Q_b=o(X)` is available.
  But converting a first-moment-sparse set to incidence weight costs either `Q_b≤L/l` or a `.693β` growth through (5).
  That is fatal at polylog X.
* *Second moment.* Pairs `q,q′` need modulus `Pqq′≫X`, so CRT gives only the `+1` terms. This is the "exceeds the CRT
  counting length" obstruction in §5.

So (M) is open, and the reduction to it is valid.

**Weight and profile bounds (§3): correct as adaptations.**
* The FLIP §3.1 F-only variant allows `α=.65∈[.5,1]`, mesh `h≈10⁻⁶≤ε/2=10⁻⁵`, `B=1≤l`. It needs only CRT upper bounds `∏2/r`
  and prime upper bounds, so M′ and the l-scale are fine.
* `H(z)−1≤.693D(z)` for `z≥.65`: numerically the maximum of the difference is `−.00030` at `z≈1.8598`, and the optimal
  constant is `.69198`. The derivative signs at 1.859/1.861 and the value at 1.86 are as stated.
* (5) follows from the min-of-two-bounds interpolation (as COUNT (7)).
* `D(.5)=.1534`, `D(1.6)=.1520`, both `>.14+.00004`.
* The second moment is `l^{6+o(1)}`, and the 100w discard is `≈l^{−250}`.

**Rank (6): correct.**
* Reciprocity gives `(r/n)=1` for `r|b`, and `(−p/n)=−(n/p)=1`.
* The bad-divisor construction (`f=min`, nonsquare, `≤√(8Xl)`) is as in DUAL.
* GRH for `(·/f)` from `l²⁰`: the error `√r·l²` is relative `l^{−8}`.
* The `j`-convolution gives `(2τw)^{m₀}/m₀!`. The outside-M Euler product is `l^{η+o(1)}`: primes below `l²⁰` give `O(w)`,
  primes above `exp(l^τ)` give `l^η`.
* The exponent bookkeeping `−D(v)−D(u)−(v−u)λ` is re-derived. "No column deletion" is fine (it is stronger than DUAL).
* The nonbad case gives e with `−pe` a unit square mod n, lifted by Hensel (n odd, `p∤n`, `(e,n)=1`).

**§4 margins: correct.**
* CORREL §6 hypotheses: `X≥L^100`; `log p≤x^{.011}`; A=B=1; `S⊂[1,l]` with `σ≤.618`; `μ=l^{−D_τ(ρ)}≥l^{−1}`;
  `𝓜⊂P₀=(l¹⁹,X^{1/w²}]`; the bands lie in M; `η=10⁻⁶≤5·10⁻⁶`.
* `D_τ(ρ)≤D(ρ)`, since `τD(z/τ)` has τ-derivative `1−z/τ>0`.
* ω_M(n) is exactly `⌊ρw⌋`: bands plus `P₀∩M` cover M.
* I replayed every numeric claim:
  * f is convex;
  * `f(.75)=.127280`, `f′(.75)=.000446`, `min f=.127279` on `[.5,1.6]`;
  * the cap gives `.18993`;
  * rounding costs `4.41·10⁻⁵`, net margin `.12535>.124`;
  * rank minimum `1−2^{−.45}−.2λ=.129328`;
  * `min(σ−D(ρ))=.151854>.15`, `max σ=.6178≤.63`;
  * `.307·.41−.00004=.12583>.125`;
  * `3η+101δ+.00003=3.30·10⁻⁵`.
* COVER at the l-scale: C=19 suffices (`2·.9λ+.62+2<4`); the list sums are `≪l²`; the moduli are `X^{o(1)}`; `σ<γ`;
  D and `D⁻¹` are in the multiplier list (stated explicitly at `34d59edc1`). The interval check
  `8Xl^{−.0045}<Xl^{−.0035}` is right.

**Small-scale compatibility of every p-dependence: checked.** This was the specific request. The p-dependences of the
inputs are:
* GRH for `(−p/r)` on M: replaced by g;
* GRH for q and t at conductor ~p: fine, because q is `X^{1−o(1)}` and `t≥L⁸`;
* GRH for `(·/f)`: no p;
* the CORREL bit: §6, valid from `L^100`;
* CRT moduli: `X^{o(1)}`;
* locks: upper bounds only;
* the multiplicity `Q_b`: this is (M).

I found no other hidden use of `X=p^.05`.

## 3. Required fixes (by location)

1. **§1 "Inputs", pins (form, required).**
   * The pinned commits DENSE `76f61b8d4`, FLIP `56f6ae5e3`, COUNT `e3bf33684`, DUAL `43e4c4382` and CORREL `48288297a`
     are **not ancestors** of `cace352f9`. At this commit `notes/z131/{DENSE,FLIP,COUNT,DUAL,CORREL}.md` do not exist, so
     the links dangle until merge.
   * All pins are pre-review versions. Main now has reviewed versions: COVER `34d59edc1`, DENSE `265005188`, COUNT
     `1aff9c7d1`, FLIP `a1ebe043f`, DUAL `dc66d2426`, CORREL `5b03c1cca`. Either repin, or state that the used passages
     are unchanged. I spot-checked the COVER diff, the CORREL §6 diff and the FLIP §3.1 variant: they are clarifications
     only, and the CORREL §6 range is unchanged.
   * Pin BIT §2.
2. **§0 Label (scope, required).** The pinned DENSE/FLIP/COUNT/DUAL/COVER statements are proved at `X=p^.05, L=log p`.
   The reviewed CORREL §6 says explicitly that COVER, or a combined descent, at smaller X "requires a separate check with
   `L=log X`". MICRO §§2–4 *are* that check, in compressed form. The label should say so ("PROVED relative to … and the
   l-scale re-derivations of DENSE §2, FLIP §3.1, COUNT §2, DUAL §§2–3 and COVER §§1–3 given here, not separately
   reviewed"). It should also give the conventional reading: conditional on Dirichlet GRH and the cited Hughes machinery.
3. **§2, (M) quantifiers (required).** (M) depends on (p, X, the chosen g and M′, a, the t-pool and the definition of A).
   State the conditional theorem as: there is `p₀` such that for `p≥p₀` and every `X∈[L^1000,p^.05]` at which (M) holds
   for the g of §2, (1) follows. Say that the onset is uniform in X, and whether "some admissible g" suffices (it does:
   the argument works for any good g). Record that (M) is **open, with no heuristic or numerical evidence given**.
   Optionally add the heuristic: given q, the cofactor of size `~p/X` has a Poisson(o(1)) count of further primes in
   `[X^{1−o(1)},64X]`. Optionally also note that `∑_bQ_b=o(X)` is available but insufficient, and why.
4. **§4 (clarity, required).** Say explicitly that for each of the finitely many ρ, the Boolean test `F_ρ`, `S=[1,S]` and
   `ε_s=−1` are fixed **before** b varies, as CORREL's reviewed §1 demands. b enters only through choosing which `E_ρ`
   to delete on its v-profile.
5. **§2 g-selection (minor).** Write "per block" and give the total bound `N(16δ⁻²+8δ⁻¹)(1+o(1))` for the list size.
6. **Notation (minor).** t is used for three things: the split prime, the profile `t_i`, and the squarefree divisor of n in
   "Rank" (use d as in DUAL). H is both the debt and `H(z)`; D is both `D(z)` and the modulus; M is both the prime range
   and the hypothesis (M).
7. **Margins (optional).** Note that `.124` versus `.12302` (about `10⁻³`) and `1/19` versus `.053` are asymptotic only,
   in CORREL's style.

## 4. Falsifier screens, labels, scope

* **F1–F4.** Adequate:
  * F1: at an odd square `(−p/t)=(−1/t)=−1` for `t≡3 mod 4`, so the launch pool is empty. The g-twist does not interfere.
  * F2: numerator 4.
  * F3: primality in the locks and conductors.
  * F4: no integral triple.
* **Scope.** Accurate: jointly constructed levels, minimum per level and not over levels, noncompact, last debt
  `X^{1+o(1)}`, no third drop, no ES. The Result's "at any debt scale" means "for each X in the range". That is acceptable
  given the Scope line.
* **Triage.** NULL is agreed.

## 5. Replays and coverage

* **Numerics.** A Python script (uv, `ulimit -v 2e6`, under 90 s, scratch `/tmp/microrev.ELJ2Ag`) evaluated:
  * the supply exponent;
  * `max(H−1−.693D)` on a `10⁻⁵` grid of `[.65,10.65]` (the difference is concave, hence decreasing beyond);
  * the optimal constant;
  * f on `[.5,1.6]`, with the cap;
  * the rounding, rank and `σ−D(ρ)` minima using the actual floor-rounded ρ;
  * D(.5), D(1.6) and the other inequalities quoted in §2.

  All the claims hold.
* **Toy identities.** For 20 primes `p≡281 mod 840` near `10⁹` (which have p≡1 mod 4 but are not in the Mordell classes;
  the identities need only p≡1 mod 4), with `g∈{3,5,7,11}`:
  * 109 row-0/1 instances with an actual `t≡3 mod 8`, `t≡1 mod g` and `m|F`;
  * 819 row-2 instances over squarefree `e|b` and actual roots c.

  Each instance reproduced integrality, `k≡3 mod 4`, and the exact (credit, debt) values from `d=(u,x/G)`. There were 545
  checks of `(−p/n)=−(n/p)`. The asymptotic inequalities, the locks and the minimality were **not** toy-tested.
* **Not checked.**
  * The Hughes adaptation (CORREL §§2, 6 analytic content), taken as input.
  * The FLIP moment proof internals beyond the statement interface.
  * ET and GRH partial summation, at careful-sketch level only.
  * COVER §1's probabilistic proof, taken as reviewed.
  * Any asymptotic simulation, priority, or Lean.
