# Hostile review D of z129 BRIDGE at `f14f0984b` (Opus; focus §§4–5)

Reviewer: Claude Opus (side agent z129-rbridged). Author: Astra. Object: `git show f14f0984b:notes/z129/BRIDGE.md`; the
d4b891c39..f14f0984b diff touches only that note (§0 second Result/Label, new §§4–5; no scripts or data). Context:
`git show 397dfcfb6:notes/z129/RELAY.md`. §§1–3 got a full line-by-line pass too, because §§4–5 reuse them.

**Verdict: ACCEPT-WITH-FIXES.** There is no CLAIMED proof of ES and no major flaw. I found no mathematical gap in §4
(pruning) or §5 (progressions). The fixes concern the label, the definitions, one wrong term ("squarefree kernel") and the
scope wording of §5's resonance exclusion. **Triage: BARRIER-SCOPED (agree).** STATUS delta: none (agree). It deserves one
FRONTIER §6 line, not a §3 barrier, because it covers only bounded-degree algebraic readings of the RELAY terminal tables.

## 1. Main deductions checked

**§1 setup.**
* (1) gives `4/q=1/x+1/y+1/z`. The cleared form `4GdCj=qj+C+d` is equivalent to `C=jk−d`, which I checked by hand.
  *Replay R1:* 0 failures in 20 000 random free tuples, using exact `Fraction` arithmetic.
* The size ranges match RELAY §§4–7: `G=Ag≥Z^.01`, `d=D₀a≥Z^.01`, `j=(sr+1)/(4Gd)≥Z^{.96−o(1)}` and `j≤Z^{2.002}`.
* The ES slot bounds `X≤3p/4`, `Y≤2pX`, `W≤pXY` hold ✓.

**§2 line test.**
* *(e≥2):* this is the Heath-Brown p-adic determinant method with one short variable.
  * The integral ℓ-adic power series is built at an actual point of the class whose `F_Y` is a unit, so Hensel
    uniqueness identifies the root ✓.
  * The valuation `≥n(n−1)/2` follows from multilinearity ✓.
  * In the size comparison, the N-exponent margin is `et[(et−1)/4−(t−1)/2]≥et/4>0` for e≥2. The H-height is beaten by
    the `4^{n(n−1)/2}` factor once `t=K log H` ✓.
  * *Replay R3:* finite K suffices for height exponents 3, 10 and 30 (K≈1.5, 5.1 and 11.4), for e=2,3,5, with log N from 5
    to `(log H)/2`.
  * The auxiliary polynomial has Y-degree below e, so its Y-resultant with the irreducible F is nonzero and has x-degree
    `O_D(t)` ✓.
  * The count of `O(log H)` primes follows from the height of `F_Y` ✓.
* *(Rational root):*
  * Bézout gives `B(x)|R` and `B₀(x)|R` ✓.
  * The prime-or-divisor dichotomy works by accumulating prime factors ✓.
  * The interpolation lemma `ρ(l^a)/l^a≤D l^{−⌈a/D⌉}` holds: the denominators lose `≤D(⌈a/D⌉−1)<a` powers of l, and
    primitivity does the rest ✓. *Replay R2:* 0 violations in 2 841 primitive polynomials of degree ≤4, for l∈{2,3,5}
    and a≤6, half of them built to have many roots.
  * (2) is `N^{o(1)}` because `Dσ<β/2` and `N≥exp(.008U^β)` ✓.
* *(Three polynomials):* the positivity argument is correct. With two nonconstant slots, `1/A₁+1/A₂≡0` forces opposite
  signs ✓.

**§3.**
* Take an irreducible factor F that depends on x. Its x-coefficients `f_i(w,Y)` are coprime in `ℚ(w)[Y]`, which gives a
  nonzero h(w) killing every common root. So off `h=0` there is no x-constant root ✓.
* An irreducible factor that depends on some variable has no old root. A factor depending on none has an integer root only
  if it is `Y−c` ✓. So every non-old success really does go through a factor that depends on a variable.
* The k-first treatment of translated intervals is correct. The `+1` per triple is negligible because `m≤Z^{2.1}=H^{o(1)}`.

**§4 (pruning).**
* **The α<1 claim.** RELAY's allowance `exp(−U^{(3−α)/4−η})` is `≪Z^{−C}` for every C iff `(3−α)/4−η>(1+α)/4`, that is
  iff `η<(1−α)/2`. So α<1 is necessary, and "η small" must mean exactly this (fix F3).
* **Set-aside inputs.** Take k-dependent selections off the §3 hypersurface. Each k-line has length `H/m=H^{1−o(1)}` and
  gives `O(N^{1−c₁})` successes. Summing over `≤Z^{9+ε}` triples and readings gives `H^{1−c₁+o(1)}` ✓. This is far below
  RELAY's allowance because `(3−α)/4−η<1`.
* **Completeness of the deletion.** Take q not set aside and a table answer at it with a non-old success. If (G,d,j) lies
  on a k-hypersurface, it is deleted. If the selection is k-free, it is deleted. Otherwise q is set aside. So the retained
  answers carry no non-old success ✓. Both deletions are q-independent ✓.
* **The deletion 1/2 structure.**
  * *Hypersurface:* expand it in j. The (G,d) where all j-coefficients vanish form a 2-D hypersurface of relative size
    `O(Z^{−.009})`. Otherwise there are `≤deg` points of j per progression ✓.
  * *k-free selection that involves j:* the reparametrisation `j=j₀+st` is affine and invertible, so the exceptional
    (G,d) set does not depend on the progression ✓. The line length is `J/s≥Z^{.89}` ✓.
  * *Selection in (G,d) only:* the 2-D §§2–3 argument applies ✓.
* **Intensity accounting.**
  * Dropping primality, the local j/r classes and the window `(Z,Z²]` is valid in an upper bound. It loses only `L=U^β`
    per (G,d,s) ✓.
  * The bound `Σ_{G,d}V²/(Gd)≪U^{O(1)}` holds uniformly in q. A pair of s₀ with `(s₀s₀′,2d)=1` gives one G-class modulo
    their lcm `l≤Z^.004`. Then `Σ1/G≪U/l` because `G≥Z^.009>l`. The number of pairs with a given l is `≤τ(l)²`, and
    `Στ(l)²/l≪U^{4β}` ✓.
  * Cauchy then bounds deletion 1. Deletion 2 follows directly ✓.
  * The deleted mass `U^{O(1)}Z^{−c₃/2+ε}` is negligible against every RELAY lower mean (fix F4 corrects the wording).
* **Interface with RELAY §3.** The pruned index set is fixed independently of the donor, so the following carry over
  unchanged:
  * disjointness at r (a subset of a disjoint family);
  * the periods of the retained events;
  * the CRT independence;
  * the interval transfer.

  The lower mean drops only additively, by an amount uniform in the digits. `Λ_max` is unchanged. Centring on the actual
  pruned Λ′ is correct ✓.
* **The "any family" corollary** holds for every family whose size exceeds the allowance in order, even one chosen after
  the fact, because the exceptional set has size at most the allowance ✓.

**§5 (progressions).**
* At most `O(H gcd(m,M)/(Mm))+1` values of k lie in the progression per triple ✓. The k-count depends on M only through
  `gcd(m,M)`, because `(m,4Gd²)=1` from `m≡−1 (4Gd)`. So the only possible resonance is through m, and the note's case
  split (`r∤M` versus `r|M`) is exhaustive ✓.
* **Case `r∤M`.** Here `gcd(m,M)=gcd(s,M)≤Z^.003`. The b-majorant cancels b against the `J/b` count. τ(M) is `Z^{o(1)}`
  ✓.
* **Case `r|M`.**
  * There are `≤C` such r ✓, and `4Gd²<r` ✓.
  * The recovery of (G,d,s,j) is correct, because `(g,a)=(g,AD₀)=(a,AD₀)=1` in RELAY §§4–7. One correction: what is
    recovered is the **squarefree part** (core) of `ga²`, not its kernel. The radical would return `g·rad(a)` (fix F5).
  * At a resonant triple, k-dependent non-constant roots are again `O(H^{1−c₂})` over the whole interval. The interval
    contains the progression ✓.

## 2. Stress tests (polynomial and hypersurface cases; resonances)

* **The most natural "transfer" is p's own table (stress S1).** Read off the index the k-free rational triple
  `(GdC_p, pGdj, pGC_pj)` with `C_p=(pj+d)/m`. It succeeds exactly when `m|p+4Gd²`. It is donor-independent in output but
  **non-old**, so §1 counts it. The bound holds only because of the index floor `G,d,j≥Z^.009`:
  * The q count is `H·Σ_{own}1/m`, and `m≥4Gd·Z^.009`, which yields roughly a `Z^{−.009+o(1)}` saving.
  * Hence `c≲.009` is sharp in kind for this reading, so §1's saving is real but tiny and tied to RELAY's lower ranges.

  This is no flaw, because §4 deletes such indices. But the §0 phrase "unless … donor-independent algebraic candidates"
  should read "old (identically constant) roots": the theorem is stronger than that phrase (fix F2).
* **Resonance is real and can cover entire progressions (stress S2).** *Replay R4* (target p=1000003): take an own-table
  index `(G,d,j)=(17,38,85)`, so `m=219639`, and put `M=m`. Then **50/50** q in that class carry this index, and every one
  returns the **same** p-solution.
  * So §5's "excluded explicit candidates" are not a technicality. When `m|M` they can account for the whole progression,
    and when `r|M`, `s∤M` for a `≍gcd(s,M)/s` share of it. These candidates are k-constant but in general not old.
  * In non-resonant classes mod 7, 30 and 303, the covered share stayed below the majorant `Σ gcd(m,M)/m` in all 9 classes
    tested.
  * The toy has no index floor, so its shares (8–28 %) are not small. This shows the floor is what does the work.
* **Hypersurface stress.**
  * An irreducible factor can vanish identically under specialisation, for example `(G−5)Y+(d−7)` at (5,7). §1's
    requirement that the specialised slot polynomial be nonzero in Y excludes this ✓. That requirement must hold
    pointwise. Say so (fix F6).
  * Hypersurfaces that contain whole j-fibres are captured by deletion 1 ✓.
  * A reading that is the donor table itself at `q=p` succeeds only on the single fibre `q=p` ✓.

## 3. Required fixes, by location

* **F1 (§0 Label).** Split the label:
  * "§§1–3 PROVED (elementary; Chebyshev/PNT for auxiliary primes)";
  * "§4 PROVED rel. RELAY §§2–7 at `397dfcfb6`, hence rel. BV, BT, Mertens, the divisor bound and RELAY's moment method;
    its review status is inherited";
  * "§5 PROVED (elementary) from the §§1–4 deletion structure and the RELAY table shape `m=sr`, `r∈(Z,Z²]` prime".

  The current single label "elementary … PNT" understates §4's dependencies. Update `Review:` to list the BRIDGE reviews.
* **F2 (§0 Result 1 and §1).** Replace "donor-independent algebraic candidates" by "old roots", or define it. Add one
  sentence: non-old k-free readings such as p's own terminal table are bounded only through the index floor
  `G,d,j≥Z^{.009}`, so c is small (`≲.009·c₁`).
* **F3 (§4, first paragraph).** "If η is small" should read "if `η<(1−α)/2`". This is an iff.
* **F4 (§4, intensity paragraph).** "RELAY's worst inverse-logarithmic lower intensity" is inaccurate. The lower means are
  `L³/(ADBJT²)(log L)^{−O(1)}≥U^{(3−α)/4−o(1)}` (times K in §6). Say "at least `U^{−O(1)}`, which suffices".
* **F5 (§5 Resonance).** "Squarefree kernel" should read "squarefree part (core) of `ga²`, using
  `(g,a)=(g,AD₀)=(a,AD₀)=1`". The same wording appears in RELAY §4 and §6.2. The orchestrator should note this as an
  erratum-level wording fix there; it is not a mathematical error.
* **F6 (§1).** State that "nonzero in Y" is required at each specialised point. Tuples where a slot polynomial vanishes
  identically are not successes.
* **F7 (§5 statement).** Make explicit that "excluding the explicit candidates" means excluding successes whose output
  triple is one of the `≤C·U^{O(1)}·D³` k-constant triples at resonant indices. Add that these can cover an entire
  sub-progression (S2). Without the exclusion there is no relative rarity.

Optional: §4 could note that the theorem holds for all α. Only its *comparison* with §1 needs α<1.

## 4. Coverage and what was not checked

* **Checked by hand:** every displayed deduction of §§1–5, including the determinant inequality, interpolation, Bézout and
  the hypersurface argument, the Cauchy/V² bound, the `gcd(m,M)` k-count, and the resonance recovery.
* **Replayed:** R1–R4 (scripts in a `mktemp -d` scratch, `ulimit -v 1e6`, under 90 s each, not committed).
* **Not checked:**
  * the explicit Kronecker/Gauss height bound for factors (standard, Mignotte-type);
  * RELAY's own analytic machinery (BV/BT means, the moment and the interval transfer). I relied on
    REVIEW_RELAY_OPUS…OPUSG, which cover §§1–5; I saw no committed review of RELAY §§6–7 in this checkout;
  * whether RELAY §7's α′ and η′ propagate into BRIDGE's ranges beyond the range check above;
  * priority.
* No ES positivity claim is made, so the F1–F4 screens pass: the note asserts nothing at 131, 241, 409, 2521, 3361 or
  4545.
