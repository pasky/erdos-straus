# Hostile cross-lab review: `notes/z132/HUB.md` at `907df058f`

Reviewer: Opus 5.5 (Claude), independent of the Astra author. The note was read via `git show 907df058f:notes/z132/HUB.md`; the diff `471e59584..907df058f` adds only this note (no scripts or data). Inputs were read at `471e59584`.

**Verdict: ACCEPT-WITH-FIXES (minor; form and triage, no mathematical error found).**
**No CLAIMED proof of ES.** The note makes no ES claim and none is implied.

## 1. Coverage

**Checked line by line by hand:**
* §1: the statement, the parameters, the lift algebra and the gcd, credit and debt claims.
* §2: the lower bound (1), including:
  * the exponent bookkeeping that gives δ;
  * the interface to DENSE §4 (random translation) with a growing block count and a smaller λ;
  * the `o(w^−4)` failure requirement;
  * the subtraction argument against the t lock;
  * summing over Γ.
* §3: the reduction (2) to `∑_g W_g` (one dyad and one class per q, O(1) q per b), both bullets (the second moment and the j-fold simultaneous profile bound), and the whole proof of (3):
  * the space count and the per-block quota binomials;
  * the log pivot by cofactors;
  * the **congruence pivot by adjugate and determinant**;
  * Brun–Titchmarsh in a class modulo g;
  * summation by parts;
  * the Markov step at order `n=⌈w^.1⌉`.
* §4 in full: the split between `Δ≤α` and `Δ>α`, the factorial moments of `N_t`, the form of (4), the use of `I*`, and the final contradiction against (1).
* §5, at the interface level:
  * CORREL §1's `|U|/(Mμ)` exception and the Boolean test;
  * the ω tail at `.0003w` granularity;
  * the `ω_{M′}(b)>.53w` deletion;
  * COSINE §5's rank-failure exponent and its minimum `τ/2`;
  * reciprocity and the valuation-parity hyperplane (the negative bit puts the target in the hyperplane);
  * the count `≥2^{.004w}` of corrections e, the cutoff `e≥H₀` and the hypotheses of COVER §§2–3 (`γ<ρℓ`, `α=σ<γ`, interval length);
  * the CHARGE bounds and HARMONIC §3's thinning for row 2.

**Replayed** (uv and mpmath at 50 digits, one process, `ulimit -v 2 GB`, each run under 90 s, in a `mktemp -d` scratch directory):
* **Every decimal inequality in §§1, 4 and 5.**
  * δ is `.0617321406…`, below `.061733`.
  * `Sℓ∑d_ja_j` is `.4729486…`, above `.4729` and above `.472+.0005`.
  * The three concave maxima are `−1.155e−7`, `−.06744270` (against `c=.0674426`) and `−2.741e−7`, at the listed tangent points to 8 digits, with derivative sign changes at ±.001.
  * Row sums: `q₁I*` is `.0617996` and row 2 is `.06173623`, both above `.061736`. Also `α+κ=.1979>I*+10⁻⁷` and `α−κ=−.0621<−.061734`.
  * §5 values:
    * `D(.525)=.13671257` and `D_τ(.525)=.13671252`;
    * `.5−ρℓ=.136098` and `ρℓ=.363902`;
    * `D_τ(.53)=.133514`;
    * the negative-bit exceptions are `L^−.13329`, rank exceptions `L^−.13581`, and the row-2 pair exponent is `.095`;
    * `min_z D_τ(z)+zℓ=τ/2`.
* **Toy check of the congruence pivot.** 120 random nonsingular 3×3 `{−1,0,1}` systems were solved modulo `g∈{31,37,61}` by enumerating the solutions of `∏x_c^{A_kc}≡γ_k`. Each pivot coordinate took at most `gcd(det,g−1)≤3!` values, with 0 violations.
* **Toy check of the second-level lift algebra.** 1,770 cases (p prime with p≡1 mod 8 near 10⁵, g≤13, g|H, `m=4H−1`, `m|b²+4pg`) all had:
  * `k₁` integral and ≡3 mod 4;
  * `x₁=HV` with `mV=p+(H/g)b²`;
  * `gcd(u,x₁/g)=(H/g)gcd(b,V)`.

  This is a toy check only: it does not test `0<k<p`.

**Not checked:**
* Dirichlet GRH and the GRH prime-character estimates.
* A full reproof of the MESH §§2–4, DENSE §4, CORREL §§1–5, COSINE §§3,5, COVER and HARMONIC §§2–3 internals, and of CHARGE §3. I checked only that HUB's hypotheses match their stated interfaces.
* Hughes's internals.
* The derivation of COSINE (6) itself.
* Any numerical realization of the asymptotics, which is impossible since onset is at `w≳2·10⁹`.
* Priority (the SMOOTH lane).

## 2. The core new step: the common-class pivot (§3, (3))

The proof is **correct**, and it is the genuinely new ingredient.

* **Reduction (2).** `g|H` and `m=Pq=4H−1` give `P≡−q⁻¹ mod g`, and q fixes the dyad `(32ZX/q,64ZX/q]`. Moreover `q≥p^{.05−o(1)}` because `log P≤wL^S=o(L)`, and `F_g(b)≪pL`. So there are at most about 20 such q, and the tuples counted at (b,g) number at most `O(1)·W_g(b)`.
* **Adjugate step.**
  * With nonpivots fixed, the chosen nonsingular minor A gives `∏_c r_c^{A_kc}≡γ_k mod g`.
  * Raising row k to `adj(A)_{ck}` and multiplying gives `r_c^{det A}≡∏γ_k^{adj_{ck}}`. This is valid because every `r_c>L²⁰>g` is a unit.
  * In the cyclic group `(ℤ/g)^*` there are at most `gcd(d,g−1)≤|d|≤r*!` roots, and negative d is handled by inversion.
  * The same minor bounds each pivot log to an interval of length at most `2ℓ·r*!`.
  * The class and interval constraints are imposed **per pivot**, so their product bound is legitimate. Relaxing distinctness of pivot and nonpivot primes only increases the bound.
* **Brun–Titchmarsh.** On a unit log interval `[x,ex]` with `x≥L²⁰≫g`, it gives `∑2/r≪1/(φ(g)log x)≤L^{−u_i}/g`.
* **Exponent bookkeeping.** `∑(r′_i+1)e_i−αr*−∑h_ir′_{i+1}≤∑e_i+r*(Δ−α)+r*max h_i`, using `∑r′_i(e_i−h_i)≤r*Δ` (prefix sums, with Δ≥0 from the empty prefix) and `∑h_i(r′_i−r′_{i+1})≤r*max h_i`. The positive part arises exactly when `r*=0`.
* **Markov at order n.** It costs `exp(100w−300w)` per profile, and `max h_i=O(w^{−.1})` is o(1).

**MESH and FLIP dependencies.** HUB uses MESH §4 with **block-dependent quotas and widths**. MESH proves only the constant-quota version. The extension is the same one COUNT §4 made for FLIP §3.1, and it is reviewed there. It needs only that every row has the same count *within each block* (that is the injectivity argument) and that the binomial entropy bound holds per block. Both are true. The note implies this but does not say it: fix R4 below.

The second moment (MESH §3) transfers because `W_g≤W`, and because `B≤L^.472` keeps every prime of B below `L²⁰`, so CRT works at all M-primes. The CRT errors grow only by `L^.47`, which is negligible.

**Simultaneous profiles.** The roots of `F_g`, `F_{g′}` at an M-prime r are disjoint, since `r∤4p(g−g′)` (`r>2L^α` and `r<p`). The union no-hit factor and the j-fold list factors then give `L^{−jI+o(1)}` at fixed j. The factorial moments of `N_t` are `≤#Γ^j L^{−jI}≤L^{j(α−I)}`. At `j=2·10⁹` the threshold `L^{10⁻⁷}` costs `L^{−200+o(1)}`. Everything is correct at fixed j, and the note correctly says this is ineffective.

## 3. §4 and the numerical `.13` cost

The logic is sound.
* Profiles with `Δ≤α` cost `#Γ·L^{o(1)}·μ(E)=L^{α−κ+o(1)}`.
* Profiles with `Δ>α` cost `L^{Δ−α}·min(∫_V N_t, L^{10⁻⁷}μ(E))`, which is (4).
* The concave tangent bounds give `Δ≤(1−q_j)I−S∑_{i<j}d_ic_{ji}`, because every earlier band lies fully inside the maximizing prefix.

Both cases of the `I*` split were verified, including `(1−q_j)I≤I*−q_jI*` for `I≤I*`.

**Margins** (all strict but thin, consistent with the note's "ineffective" label):
* (1) against the upper bound: `.061734−.0617321=1.9·10⁻⁶`.
* Row 2: `.0617362−.061736=2.3·10⁻⁷`.
* `c₂₁` slack: `9.6·10⁻⁸`.
* `α−κ`: `.0004` beyond `−.061734`.

The exponent `.13` is pinned by `κ≳α+δ` (cheap profiles charged to all of Γ) together with `α+κ>I*`.

**Sanity of strength.** The heuristic arrival density is `L^{−δ}≈L^{−.062}` per b. Ruling out concentration on `L^{−.13}` of the b is therefore a weak and plausible claim. Note that `∫_V∑_gW_g≈L^{α}` is much larger than the tuple mass `L^{−δ}`. Bound (2) is very lossy on typical b, which is exactly why it charges only small sets E. No contradiction.

## 4. §2 interface with DENSE §4

* **Growing block count.** DENSE §4 assumes a fixed N and fixed widths. Its proof uses N only through `J=Cw+O_N(1)`, which becomes `Cw+O(w^.1)` here, and through grid denominators `≥L²⁰`. Accepted.
* **Choice of λ and ε.** HUB's `ε=.0005` and `λ=L^{−.472−ε/2}` are a **re-run** with a new λ, not DENSE's ε. DENSE's own ε would be `C log 2−.472≈.00095`, with `λ=L^{−C log 2+ε/2}`. With HUB's choices:
  * `Rλ=L^{.0007−o(1)}≫L^{ε/2}`;
  * `T/λ≥L^{.00025}/64→∞`;
  * `K=⌈10/ε⌉=20000`, so `(L^{−ε/4})^K/λ≤L^{−2}`.

  The failure probability is therefore `o(w^−4)`, as claimed. The wording should say this is a re-run (fix R3).
* **t lock.** It only requires separate equidistribution of q modulo P and modulo the auxiliary moduli, followed by subtraction; this suffices. The condition `t≢−1 mod g` correctly removes the clash between `g|H` and `(H,(t+1)/4)=1`.
* **g dividing B.** g may divide B, which is harmless since `(m,B)=1` (every prime of m exceeds `L²⁰>B`).

## 5. §5 (second strict drop) at interface level

* **CORREL.** CORREL §1 at `A=B=1` with `μ=L^{−D_τ(ρ)−(1−τ)}` gives exceptions `L^{−σ+.136713}=L^{−.13329}` at `σ=.27`. This fits inside §1's `O(L^{−κ})` deletion tolerance by `L^{.0003}`. It is the binding constraint that fixes `σ≥.267`, and should be said (fix R6).
* **Hyperplane and corrections.** The `.0003w` tail granularity gives `ω(n_s)≤.5259w`. Reciprocity checks out: `(r/n_s)=1` for `r|b`, and `(−p/n_s)=−(n_s/p)` for `n_s≡3 mod 4`, `p≡1 mod 4`. So the negative bit is exactly what puts the target into the valuation-parity hyperplane. Rank-nullity then gives `≥2^{(.53−.526)w}` corrections e.
* **COVER.** The hypotheses hold:
  * `γ=.363<ρℓ=.363902`;
  * COVER §3's `α<γ` holds since `σ≤.362<.363`, tight for row 2;
  * `n_sL^{−γ}<XL^{−θ}` holds for both rows (`σ−γ=−.093<−.09` and `−.001<−.0002`).
* **Row 2.**
  * `θ=.0002` is chosen to match HARMONIC's `V=(Y,2Y)`, `Y=XL^{−.0002}`, so its (3) applies verbatim.
  * The `G_*` replacement is harmless, and in fact unnecessary since `e|b<2X`.
  * HARMONIC (4) gives `L^{o(1)}` choices of s per n, which repairs the naive divisor bound that would only give `p^{o(1)}`.
  * The pair count is `X L^{−.13+.362−.137}=X L^{.095}`.
* **Labels.** The §0 statement correctly scopes this as **pairs**, not distinct c, and separates the `CORREL/Hughes` dependency.

**Comparison with TWO.** Row 1 is stronger than TWO §1 in every displayed parameter: count `X L^{−.13}` vs `X L^{−.2222}`, first drop `>4L^{.47}` vs `>4`, second drop `>L^{.09}/2` vs `>L^{.01}/2`. It does **not** restate TWO's extra clauses:
* the prescription `c mod D≤L^.005`;
* subintervals of length `YL^{−.004}`;
* the explicit set of `≥L^.238` values of s.

DUAL §5's larger drops at `X L^{−.30}` are a different trade-off and are not superseded.

## 6. Labels, scope and falsifiers

* The label "PROVED relative to the inputs and adaptations" is appropriate. "Review: none" is honest, and after this review it should read "cross-lab review: this file (one); second review owed if promoted".
* The scope sentences are accurate: per level, unrestricted minima, no cumulative credit, no third drop.
* The F1–F4 screens are appropriate (p fixed, prime p used in twists and gcds).
* No overclaim found.

## 7. Required fixes (by location)

* **R1 (§0 Triage and STATUS delta).** "NULL" undersells the result. Write instead: "NULL for STATUS; FRONTIER §7 and WAVES update". Propose replacing TWO's `≥X L^−.2222` clause in FRONTIER §7's "Sustain whole-debt decreases" entry with HUB §5 row 1:
  * `(1,H)→(H,b)→(bs,c)`, `H>4L^.47b`, `b/c>L^.09/2`, `≥X L^−.13` distinct b;
  * plus the row-2 `≥X L^.09` distinct `(c,e)` pairs.

  Keep TWO cited for its prescription clauses. Also note that §1 supersedes COUNT §4's worst-case `.16` (not COUNT's `ω_M(b)>.575w` side information). STATUS delta "none" is correct under the gate.
* **R2 (§0 Review).** Point to this file once integrated. Promotion to the FRONTIER text is fine with one cross-lab review. A second review is advisable given the novelty of §3.
* **R3 (§2, DENSE paragraph).** Say explicitly that DENSE §4's proof is re-run with `λ=L^{−.47225}` and `K=⌈10/ε⌉=20000`, and that this ε is not DENSE's ε. State `Rλ≥L^{.0007−o(1)}`, so that the `o(w^−4)` failure bound is verifiable.
* **R4 (§3, proof of (3)).** Add one sentence: MESH §4 is applied with block-dependent quotas `⌊a_jh_iw⌋` and widths `h_i`, using `binom(m_i,quota_i)^{r′_i+1}`, as in COUNT §4's extension of FLIP §3.1.
* **R5 (§1).** The list of t conditions omits "split for −p" and `t≢−1 mod g`. Either add them or say "see §2".
* **R6 (§5).** State the binding margins:
  * the negative-bit exceptions `L^{−.13329}` against `κ=.13`;
  * `σ=.362<γ=.363`, needed for COVER §3's `α<γ`;
  * row 2's `θ=.0002`, chosen to reuse HARMONIC (3) on its V.

**Optional:**
* In §5, `e≤2X` already bounds e, so `G_*` is only needed formally.
* Mention that Hadamard's inequality improves `|det|≤n!`. This is cosmetic.

## 8. Triage recommendation

* **NULL for STATUS** (a pointwise partial descent, ES open).
* **FRONTIER §7 update**: it supersedes the two-drop count of TWO, `.2222→.13`, with larger drops.
* **METHOD note**: the common-class adjugate pivot together with the simultaneous CRT moments over corrections is a reusable inverse-multiplicity tool for **varying** corrections. This was the gap named in COUNT §4's final paragraph ("one would need a multiplicity estimate retaining the restriction `4bs−1≡−1 mod g`"), is now resolved for the analogous restriction `4H−1≡−1 mod g` at the first drop, though not at the second.
