# Hostile cross-lab review of z122 FLOOR (Opus) at `00dd46bb3`

Object: `notes/z122/FLOOR.md` at `00dd46bb3`. This is the whole diff `b417d43b5..00dd46bb3`: the note only, with no
scripts or data committed. Author: Astra. Reviewer: Claude Opus, independent, with no access to the author's engine.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the decisive deductions (§1 (2) and the valuation
count, the §2 mechanism and its §2.2–2.3 analytic parameters, the §3 guard lemma, (8) and (9), the §4 E-extension and
the path). The fixes concern one unstated hypothesis, labels, triage wording and replayability. Nothing here is claimed as
a proof of ES, and I raise no CLAIMED or major flaw.

## 1. What was checked, line by line

**§1.**
* (2): all three rows were re-derived from `Z=U/H`, `V/(RH)` and `4UV/(RH)`, with `H'=4UV/(ZR)`.
* `ν₂(b)=ν₂(H)`, because r and R are odd. It rises by at least 2 in rows 1 and 2 and is fixed by row 3 or any
  H-preserving move. Hence `4^L | Dg²` at the terminal `b_end=4Dg²` (PIVOT §1).
* The almost-all count was re-derived:
  * the count of D is `≤X/(2jk4^{L−i})`;
  * the count of g with `2^i|g|n` is `τ(n/2^i)`;
  * `Σ_{j+k=n}1/(jk)=2H_{n−1}/n`;
  * `Σ_i 4^{i−L}2^{−i}≪2^{−L}`.

  This gives `O(X log³X/2^L)`, so L above `(4+ε)log₂log p` is impossible for almost all p. It is correct, and it
  averages over p as the note says.
* The remark on PIVOT (7) is correct: `w'=r/v≤r<√p/4` restores `p>16w²` after one step.

**§2 mechanism.**
* I checked every identity:
  * `w=dt−u`, `p+4z=qd` and `4wW=p+rd`;
  * the old site `s=v=1`, `t=(q_i+1)/4`, `u=(p+d_i)/4`, `w=(q_i+r)/4`;
  * the new site, which is (1) with `Z=w`;
  * `u'=(p+βq_i)/(4c)` and `Q'c=p+βq_i−c`;
  * `R=4w'−m=m(βF_i−c)/c` and `H'=(1+1/m)/(βF_i−c)`.

  The condition `4c|p+βq_i` follows from `c|w` and `4c|m+1`. A cleaner form is `F_i=α(q_*−p/(n+α))`, which gives
  `βF_i=β(α²y+αz₀)+O(x^{−3})` (the note's `O(x^{−2})` is conservative).
* Congruences (4): they give
  * `q_i≡−1 mod 4·2^J`;
  * `d_i≡m≡3 mod 8`, so T is odd and `ν₂(b')=2`;
  * `c|w`, `c|m+1` and `h_i|d_i`;
  * `ℓ_i|m` with `ℓ_i∤q_iQ`, using `Q=p+d_i−1` and `ℓ_i∤p−1, α+1`.
* The real centres: `y=x²+O(x^{.5})` and `z₀=x^{.75}+O(x^{.5})`. In both j cases `βF_i−c≍x^{−.1}` and lies in `(0,1)`.
* Sign selection: one of `q_*, λq_*` and one of `d_i, d_i/h_i` is negative, with `p∤` either.
* The sizes `r≍√p x^{−.25}` and `R≍√p x^{−3.1}/(α³β²)`. These give `R=o(r)`, `16r²<p`, `r<4t`, `R<4T`, `H≍αx^{1.25}`
  and `H'≍x^{.1}`.

**§2.2.**
* The moduli are `N≈x^{17+o(1)}` and `M≈x^{14.1+o(1)}`, where the c-product is `x^{2+3+4+5}`.
* The list length is `K≈√p x^{−25}` and the window is `x^{−7}/M`, so the count exponent is `.5−46.1/2000>.476`.
* `f''≈N²x³/(M√p)=p^{−.4886±o(1)}`, inside the stated `[p^{−.51},p^{−.48}]`.
* At frequencies up to `p^{.03}`: `(hλ₂)^{1/2}≤p^{−.225}` and `1/(K√(hλ₂))≤p^{−.23}`. Erdős–Turán gives `O(p^{−.03})`,
  which is far below the window `p^{−.0106}`. Correct.

**§2.3 thinning (focus area).**
* (6) is correct, including the equivalence `(w,t)=1 ⇔ (t,u)=1` via `w=dt−u`, and its analogue at the new site.
* The exclusions, all verified:
  * c-primes on the old side, via `αp≢γθ`;
  * c-primes on a foreign new side, via the distinct products `1,h₀,λ,λh₁`;
  * c-primes on their own side: the unit steps `N/(4αβc)` and `αβM/(4c)` hold even if `l²|c`, because the c's are
    pairwise coprime;
  * the tags ℓ, via `ℓ∤α+1, p+αβ`;
  * the three exceptional primes, with cost `≤2/l`;
  * 2.
* Small l: with `K/l≥p^{.437}`, f'' in `[p^{−.56},p^{−.38}]`, saving `p^{.14}` at H=`p^{.08}`, and window `p^{−.061}`,
  each case costs `≤2/l²`. Summed over `l>1000` this is about `10^{−3}`.
* Intermediate l: `f''≍l p^{−.4985}` and length `p^{.4995}/l`. Both normalized terms are `≤p^{−.033}`. The total is
  `Σ_l p^{.4995}/l²+p^{.4695}/l = O(p^{.4695}log p)`.
* Large l: in both cases I re-derived g_a(l) and the second derivatives `αp/G³` and `p/G³`. The second summands are
  negligible since `aG≫p^{.4995}`. With `H=p^{.04}` the normalized terms are `≤p^{−.08}`, giving `≤Gp^{−.04}` per a and
  `p^{.461}log p` in total. There is at most one pair per (a,l).
* All three error totals are well below the main count `p^{.476}`. The injectivity of sites into (n,q_*) given (i,j)
  holds: the old site recovers them from `q_i,d_i`, and the new one from `d'=βq_i, d_i=βm`.

**§3 (focus area).**
* Guard lemma. The gcd structure `(r,b)=(q,v)(Q,t)` was checked prime by prime. So were `r=Ahk`, `4t₀v₀=B`,
  `q₀Q₀=Bp+A`, `h≤4t₀/A` and the unique h modulo `4t₀` with `(q₀,4t₀)=1`, then `k|q₀h+1`. Correct.
* Fresh-move recovery from q, z, rd and qQ:
  * `w<q` in both v cases;
  * the minimal v;
  * r is recovered from qQ modulo p because `r<p`.

  All correct.
* Row inequalities:
  * row 1: `T/w'=H`, `R<4w'≤4T` and `H'>Hv'≥H²`;
  * row 2: `BK|V`, `m≥K(4B−g₀)≥3HR`, which uses `B>A≥g₀`, i.e. `H>1`; then `H'≥3H²R` and the guard.

  All correct.
* The number of rows between fresh moves is at most `log₂(2/δ)+O(1)`, since `H≪p²` (t and v are `≪p`).
* The terminal count `p^{.4+o(1)}` (min of e and `(p/e)^{2/3}`) is correct.
* The reverse-count logic of (8) is sound. Ratio-preserving moves are free in H-space, and every non-free step's landing
  is guarded and determined by H' up to `p^{o(1)}`.
* (9): the cost factors were re-derived as `1+min(R/4T,R/4v')`, `1+(q+r)/(4q)`, `1+r/(4w)` and `1+z/m`.
* Conclusion: for most §2 outputs, `J=o(log log p)` requires cost `>p^{.06}`. Correct.

**§4 (focus area).**
* Appending `n≡q_*≡0 mod E` is compatible:
  * E's primes lie in `(log³p, x^{.1})`, so they are distinct from ℓ, λ, h, c and the primes ≤1000;
  * c lies in a unit class with `c≢p`;
  * the exponent is `.5−46.3/2000`;
  * t and u' are units at the primes of E.
* `k∤mQ'` holds because `m≡1/β` and `Q'≡(p−c)/c` modulo each prime of k.
* (10): `s''w''≡Z mod k`, so `r''<4k`.
* The lift step:
  * `d'''=d''+4i`;
  * the defect lies in `[4j,10kj)`;
  * activation holds when `40kj<√p`;
  * at `j=L`, `a=1` one gets `w''=1` and defect `4⌈L/4⌉−L=1`, which is ★.

  All verified.

## 2. Independent replays (author engine not used)

The scripts below are reviewer scratch, kept outside the repository. They use uv, `ulimit -v ≤1.5GB` and one process.
* **§4 path, exact integers.** All four rows satisfy:
  * `q=4st−1`, integral u, and `w=qu−pt`;
  * `r=4vw−q=qQ−4vtp`;
  * `p>16r²`, `(w,t)=1` and `χ(q)=−1` by Euler's criterion;
  * `m|p+4z` and `m∤qQ` at every step.

  Further:
  * the identical products 136591693;
  * `71|218714173724047=(p+576)/31`;
  * the alternative defect 9 at 31;
  * the payment `1/(2u)+1/(18p)+1/(18pu)=4/p` with `u=859454288295830`;
  * the primality of p, via the full factorization of `p−1` and the order of 29.

  All match. Note: row 3 (`r=41`, `t=v=1`) is **not guarded**. This is consistent with §4's "no lower bound on H",
  but worth stating.
* **§2 algebra on toy sizes.** I ran 5988 brute-forced instances, with p near 10⁷, `(α,β)∈{(1,1),(1,9),(17,1),(17,25)}`
  and `c≤13`, subject to (4)'s divisibilities. Every identity and congruence listed above held. Only the algebra was
  tested, not the asymptotic sizes or signs.
* **Guard lemma, brute force.** At p=409, 2521 and 3361 I enumerated **all** sites with `16r²<p` by factoring `p+rd`
  over all (s,u).
  * There were 40/68/116 sites, of which 38/62/100 are guarded, with 13/23/43 distinct H.
  * The lemma's reconstruction algorithm recovered **every** guarded site from its H, with 0 misses.
  * The r=1 sites number 20/10/8, matching the PIVOT §5 terminal counts.

## 3. Critique and required fixes

**F1 (§3 guard lemma, required).** The proof says "all entries are polynomially bounded", but it derives `su≪p`, `d≪p`
and `t,v≪p` from `r≪p`. The lemma as stated carries no hypothesis on r. It actually holds unconditionally, with cost
`exp(C log(pH)/log log(pH))`: all integers involved are bounded by `(Bp+A)B`. Fix: state either "for `16r²<p` (as in the
Theorem)" or the `log(pH)` form. Then make (9)'s claim that the entries are polynomially bounded explicitly rest on the
retained `16r²<p`.

**F2 (§3 Theorem wording, minor).** C_δ includes the row bound `log₂(2/δ)`, so "sufficiently small absolute c" means
small in terms of the fixed δ=.00003. Say "c depending only on δ".

**F3 (§0 labels, review line and replay, required).**
* The §4 path is an exact finite computation, so label it **CERTIFIED** (author replay plus this independent replay),
  keeping "EVIDENCE for the prospects of iteration".
* Add this review to `Review:`.
* No script was committed for "one author replay"; per AGENTS §2, add one to `scripts/` or cite this review's replay.

**F4 (§0 Result and §4 framing, required wording).** "A second jump beyond that bound can reach a whole prescribed
family of small signed diagonals" oversells §4. The sites (10) are computable from p and k alone, and REM §4 already gives
short-defect signed launches directly. The jump keeps only `k|p+4Z`, losing `Z/k≫√p`. The note's own "Remaining gap"
says this. §0 should state that §4 adds **no new coverage or payment**: it shows only that the (9) cost wall is the
binding constraint.

**F5 (triage and nature of §3, required wording).** (8) and (9) are a pure **counting** barrier: at most `p^{.4+o(1)}`
terminals, times `p^{o(1)}` in-degree per H-change for guarded or low-cost steps. They therefore apply to **any** family of
`≫p^{.4+ε}` distinct start ratios, not just to §2's. They are the multi-step analogue of PIVOT §4's incidence loss. They
say nothing about a single selected start, and nothing about walks with `≫log log p` fresh moves or with unguarded,
unrelated-level jumps; the note says the latter. Triage:
* **BARRIER-SCOPED**, merged into the existing PIVOT/REM reset line in FRONTIER §6 (same root cause: supply ≫ terminal
  incidence);
* §1's almost-all valuation bound: DATA/NULL-level;
* §2 and §4: scoped positive constructions (WAVES only), like PIVOT §7.

STATUS delta: none. Agreed.

**F6 (cosmetic).**
* §2.2: the error `O(x^{−2})` could be `O(x^{−3})`, and the formula `F_i=α(q_*−p/(n+α))` would help readers.
* §2.3 large l, new case: in fact `G≤p^{.4995}`.
* In the §2 theorem, note that `ν₂(b)≥J+2` at the old site is what makes the §1 valuation obstruction bite (the old
  site would need `2^J|Dg²` at any row-only terminal). The current text leaves this implicit.

**Falsifier screens F1–F4.** Adequate. The signs need a nonprincipal χ at a prime; there is no even multiplier and no
restricted-line claim. The F4 statement "both levels are free" is accurate.

## 4. Not checked

* Dirichlet GRH: taken as cited, under the campaign convention "Lean-checked, unrefereed".
* REM §4 activation and PIVOT §1/§4: taken as cited.
* The inclusion–exclusion for choosing the c's: checked at sketch level only (density `≥1/τ(P)` against error
  `O(τ(P))` on intervals of length `≥x^{.4}`).
* The implied constants in van der Corput and Erdős–Turán: not checked.
* The "Bridge" paragraph: speculative Assessment, not graded.
* The asymptotic regime (`x=p^{1/2000}`): computationally unreachable, so §2 sizes and signs were verified only by hand.
