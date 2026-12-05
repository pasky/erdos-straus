# Independent audit of `notes/z84/IE1_ALGO.md` @ `9d84bfa1a` (side-agent/z84-ie1-algo)

Reviewer: Claude Opus (independent second audit; branch `side-agent/z84-ie1-audit`).
Independence: this verdict (§§0–7) was written **before** I opened `REVIEW_IE1_ALGO_R1_OPUS.md` or `_R2_OPUS.md`. Sources used:
the pinned note, the four pinned scripts and data files, z81 `FAREY_PROOF` §§2–7, z82 `FAREY_IE1` §§7–11, z83
`IE1_DECIDER` §§1,6–10, z83 `BCM_TS_LDIV` §§6–9, `LOGIC_SPLIT_SQUARE_TEST.md`, Kovalyov `data/z84/lit_scout/src/2611.32205.txt`,
Smith 1993 (`data/z66/ie1/smith1993_NDJFL_quadres_fulltext.md`), Jeřábek MLQ 2010 (archived PDF). Line numbers (L…) refer to
`git show 9d84bfa1a:notes/z84/IE1_ALGO.md`.

## 0. Verdict

**ACCEPT-WITH-FIXES.** I found no fatal and no mathematical-major error. The §9 landmark holds: **`T_Π` is not a model of
`U` or `IE₁⁻`**. Its proof needs only z83's edge list, §4's `IR` loop and the anisotropic pole valuation, all of which I
checked line by line. The norm-seed half depends on §2/§8, which is still an *interface audit* (no gap found; see §3).
The required fixes concern scope:

* **The result is understated** (MAJOR-SCOPE, export-relevant). The same proof kills `T_mix` (z83 `BCM_TS_LDIV` §9). Together
  with `BCM_TS_LDIV` §7.1 (scalar density ⇒ collapse), it gives a class-wide barrier: *a power cut that has scalar four-square
  rigidity and contains a nonscalar element is never a model of `U`*. STATUS L144 ("Whether `T_Π`/`T_mix` satisfy
  `IE₁⁻`, or the rule theory `U`, is unknown") and the `BCM_TS_LDIV` §0 scope sentence are therefore both outdated for
  `T_mix` too.
* Triage, labels and some wording need adjustment (§6 below).

Replay: all four scripts reproduce `data/z84/ie1_algo/{panel,metric,composite,quaternion}.txt` **byte for byte** (§5).

## 1. §4: rank-`k` Euclidean LLL is a `∀E₁` theorem of `U` (L49): **verified**

I reconstructed the `IR` instance. Parameters: the column matrix `B` (signed, sign-split). State `V(s,B)`: `det B=0`, or there
is a `U` with entries `≤ t(B)` such that `det U=±1`, `BU` is size-reduced (`|2λ_{ij}|≤D_j` with integral `λ_{ij}=D_jμ_{ij}`), and
either Lovász holds at all adjacent pairs (`4(D_{i+1}D_{i-1}+λ_{i+1,i}²)≥3D_i²`, cleared) or `∏D_i(BU)+s≤M(B)`.
Here `M=∏D_i(B)` is a term.
* *Base.* An initial size reduction is a fixed triangle of nearest-integer divisions (IOpen division). It is unimodular
  upper-triangular, so it preserves every prefix span and hence every `D_i`. The product equals `M`.
* *Step.* If the state is terminal, freeze it. Otherwise swap at the first failing pair and size-reduce. Only `D_i` changes, by the
  factor `(h_{i+1}²+μ²h_i²)/h_i² < 3/4`. The integer product is `≥1`, so it drops by at least 1. These are ordered-field identities,
  valid in `Frac` of any `IOpen` model, and `D_j>0` for independent columns via Gram–Schmidt.
* *Uniform bound* (L49 "rank·M"). Since `D_{j-1}≥1`, `h_j²=D_j/D_{j-1}≤D_j≤∏D≤M`. Size reduction then gives `‖b_j‖²≤kM`, and
  `U=adj(B)·(BU)/det B` with `|det B|≥1` is bounded by a fixed polynomial in `B`. The bound does not depend on `s`.
* *Terminal.* At `s=M` the product clause would force `∏D≤0`, which is impossible, so the state is terminal.
* *Hermite consequence.* `h_{i+1}²≥h_i²/2` gives `h_1^{2k}≤2^{k(k-1)/2}det²`. At `k=4`, `det=l²` this is `‖v₁‖⁴≤8l²`, hence
  `N(v₁)<3l`. The §3 general form `‖a‖^d≤2^{d(d−1)/4}q` (L45) is also correct.

So `IOpen` proves base and step, `U` proves the conclusion, and `U⊆IE₁⁻⊆IE₁` (z83 §10) carries it over. The §3 resultant
argument (L45) is also correct: `N=Res(f,Σa_jX^j)`, `q|N` because `Res=uf+vg` evaluated at `r`, `|N|≤C_f q`, and `N=0` is
impossible when `f` is irreducible.

## 2. §9 (L158–181): **verified**, with a scope extension

**Pole valuation (L162–164).** I checked every edge type that actually occurs in z81 §§3–4,7 (floors and Dirichlet births are
free lines), z82 §§7,10–11 (paired edges are `A[Y,Z]`; obstructed tasks append finite prefixes of floor/row edges only), z83
§§6–8 (DL marks are `A[x]` upstairs), and the optional z81 §11 replays (polynomial seed in more variables).
* *Seed.* Minus total degree on `K[P]` or `K[w]`. The residue is purely transcendental over the formally real `K`, so `q₄`
  is anisotropic.
* *Free, row, Dirichlet and DL lines.* Composite of minus line degree over `E` with `v`. Value group `ℤ×Γ` (lex), residue
  unchanged. Elements of degree 0 lie in `A_new∩E=A` (constant contraction), so their value is `<0` unless scalar.
* *Paired edges.* Total degree followed by a Gauss extension; anisotropy survives `k(t)`.
* *Sphere `Σx²=s`, `s∈A∖K`* (scalar targets use PA and adjoin no sphere). `v(s)<0`. If `v(s)∉2Γ` then `s` is a nonsquare,
  `E(√s)/E` has degree 2, and the value `v(s)/2∉Γ` forces `e=2`, `f=1` (fundamental inequality), so `s₀=1`. Otherwise take
  `d∈E`. The normal form of degree `≤1` in `y₁` is monic, so it reduces to a basis of `k[ȳ]/(Σȳ²−s̄₀)`. That ring is a domain
  (rank-5 projective closure), so the coefficient minimum is a valuation. Anisotropy over `k(Q)`: both proofs are right.
  Hoffmann's separation theorem applies (`dim q₄=4≤2²<5`). Alternatively, `Pic(X_{k^s})=ℤH` with `H` defined over `k`, so
  Hochschild–Serre gives `Br k↪Br X↪Br k(X)`, and `q₄` is the norm form of `(−1,−1)`. `E(Q_s)⊗_E E(√s)` is a field by
  geometric integrality, so restriction is legitimate. The final estimate is `w(Σb_Ix^I)=min(v(b_I)+|I|v(d))`. It is `<0`
  for every nonscalar `f`, because old coefficients have value `≤0`.

**Rigidity (L166).** Correct: divide by a coordinate of least, negative value; anisotropy then gives `v(Σx_i²)=2·min<0`. The
argument uses `R⊂⋃A` (all arithmetic rings are pullbacks inside the upper algebras) ✓.

**Quaternion lattice (L168–179).** Correct in every step I checked:
* Pivot minor on `(a,c)`: `det[[-t,-1],[1,-t]]=t²+1`, and `t̄∉k_l` makes it nonzero.
* `R/lR` is a field: Bézout plus `l` prime (`gcd(a,l)∈{1,l}`). The quotient is the `ν_l` residue: if `ν_l(x)>0` then
  `x/l∈R_A`, and convexity gives the cut.
* Basis determinant is `l²`. Rank `≤1` mod `l` gives `l|N` in any commutative ring.
* `N∈{l,2l}`, so `v₁` is scalar by rigidity and `v₁≢0` because `l²∤N`.
* A nonzero scalar column `(x,tx)` forces `t≡y/x∈k_l`, so `ν_l(t−s)>0` for some scalar `s`, contradicting transcendence.
  The degenerate case `a+ib≡0` either reduces to column 2 or gives all coordinates `≡0`.
* Transcendence holds where claimed. In `T_Π`, the seed `P` is Gauss at every never-entered `l>C` (z83 §9: "`P̄`
  transcendental"). In §2, `w̄₀` is a nonconstant polynomial in independent Gauss residues (`2L₀` is a unit; `k_l` has external
  characteristic 0). Later residue extensions cannot make `t̄` algebraic.
* `l∈(H,H²)`, `l≡1 (4)`, exists in `B` and lies in the cut outside `C` ✓.

**MAJOR-SCOPE S1 (L1, L158, L160, L5 STATUS delta): `T_mix` fails too.** The `T_mix` edges (`BCM_TS_LDIV` §6.1, §9) are
the z83 edges plus single-place service edges and pure dyadic DL marks. Both are **free lines `A[x]` upstairs** ("as
arithmetic ring take all integral-valued elements of the upper `A[x]`"). So the pole valuation and rigidity hold verbatim.
At every scalar cut prime `q>C` the quotient `T_mix/qT_mix` is a *proper* extension of `k_q`, with `P mod q` transcendental.
`T_mix` is Bézout. The §9 argument therefore applies unchanged. "Both full-Farey power cuts" (L1, L158) is inaccurate, since
`T_mix` is a third full-Farey+DL power cut. `T_F` and `T_pf` fail as well, though both were already known to fail `U`.

**Recommended corollary (BARRIER-BROAD candidate, L181).** The decoder paragraph already shows that LLL plus rigidity forces
`T/lT=k_l` at every scalar prime `l≡1 (4)` in the cut. In a power cut with `l∉C` (powers of `l` cofinal), `BCM_TS_LDIV` §7.1's
base-`l` digit argument then gives `T⊆B`: a nonnegative `x<l^j` has `j` scalar Euclidean digits. Hence:

> *A power cut over `B` that is Bézout, has scalar four-square rigidity and contains a nonscalar element fails rank-four LLL
> (so is not a `U`-model).*

This covers the entire z81–z84 polynomial/row/rank-4-sphere tower class. It turns L181's "Alternatively a repair must add
genuinely new scalar-norm representations" from an alternative into a *requirement*: a `U`-countermodel of this shape must
represent cofinally many scalar primes as sums of four nonscalar squares. I verified this two-line proof; the author should
add it with the §7.1 citation. It is the natural FRONTIER §4 item-18 checklist line: *"Does the proposed `IE₁⁻`
countermodel have scalar four-square rigidity? Then it is not a `U`-model."*

Minor points:
* m1. L162 lists the edge types abstractly. Add explicit pointers for floors and Dirichlet births (z81 §§4,7: free `Y`), z82
  temporary prefixes (floor/row only), and z81 §11 coinitial replays, so the induction's completeness can be checked.
* m2. L160 "Rank two already works" needs a citation: z82 §7 gives proper reduction of every positive definite integral
  binary form, so a Gauss-reduced Gram gives a `3/4`-LLL basis in any ambient dimension.
* m3. L170 "characteristic-zero residue": say "external characteristic zero (nonstandard `l`)".
* m4. L168 "marked seed coordinate": in z83 this is simply the seed `P`; "marked" suggests a DL mark.
* m5. Priority. The correspondence "lines in `𝔽_l²` ↔ quaternions of norm `l` (left ideals of norm `l` of the Hurwitz order
  ↔ `ℙ¹(𝔽_l)`)" is classical (Hurwitz; e.g. Voight, *Quaternion Algebras*, ch. 11). The quaternion script independently finds
  `l+1` lines. Credit it; the model-theoretic use looks new. My only literature check was one quick web search, which found
  nothing prior.

## 3. §§1–2 and §8: tower interface for the norm seed. **No gap found; label "interface audit" is right**

* N1. **Seed algebra.** `N` is monic in `w₀` and irreducible over `K(S)` (transitive Galois action; `K` regular over `ℚ`).
  The freeze of `N(v)`: at `l|L₀` the reduction is 1; elsewhere the top coefficient is `L₀^d` and `l>t>d`. Injectivity of
  `w↦v²` follows from the linear part `2L₀`. The homogeneous-piece induction giving `(C∖0)⁻¹R_A=B'[w]` (L21) is correct.
* N2. **Residue field at `P`.** `K[w]/(N)↪E₀(w₁,…)` through one factor, and the stabilizer argument via the `w₁`
  coefficient shows the image field is all of `E₀(w₁,…)`. Hence `KL⊂R/PR`. Scalars of `K` are invertible mod `P`
  (`gcd(n,P)=1`). The fibre extensions are regular on every edge: lines; rows with pivots not both divisible by `P`; rank-4
  quadrics geometrically integral at any target; DL/paired/Dirichlet polynomial. So the algebraic part is exactly `KL`, and
  L11's least-QNR 11 example is correct (1–10 are products of `−1,2,3,5,7` classes; `√11∉KL` because `K` is regular over `ℚ`).
* N3. **Order versus valuations: no hidden coupling found.** The arithmetic ring `R_A` is fixed purely by the restricted
  auxiliary valuations. The order on `E=K(w)` is any ordering with `w_j=Hη_j` and fresh independent residues. Invariant 3 needs
  only the valuation-side identity `(C∖0)⁻¹R_A=B'[w]` (coefficients in `B'`, so magnitude `≥1/c`) plus relative Gauss at the
  `η`. The ES specialization uses only valuation data (`P=N(v)²`, invariant 2 for `N(v)` in the auxiliary field) and the
  ordered positivity of the seed values, through semialgebraic connectedness on the ray. Nowhere is a compatibility between
  `ι(w)` and `Hη` used; L29 says so explicitly.
* N4. **ES exclusion (L35–37).** Each step checks:
  * The associated graded `K(S)[w]/(N(w))` is a domain, so minus-degree is a valuation.
  * Reducing the reciprocal identity leaves `4/S` equal to the sum over the constant denominators, and positivity forbids
    omitted terms.
  * `A∩K(P)=K[P]` by the monic basis `w₀^i` over `K[P,w₁,…]`.
  * Setting `w_{j>0}=0` gives `G_i(w₀^d)∈B'[w₀]`, so `G_i∈B'[S]`.
  * `m≡r (2D)` with `gcd(r,2D)=1` gives `F_i(m²)≡F_i(P)≡0 (D)` at every place.
  * At least one `G_i(0)=0` (cleared identity at 0), and not all three can be multiples of `m²` (`4>3`).
  * Strict T1 holds at an odd square (`LOGIC_SPLIT_SQUARE_TEST`: `(−g/n)=−1` is impossible at a square). ✓
* N5. **§8 propagation (L141–156).** I compared items (i)–(v) against z81 §§3–4,7,12, z82 §§8–10 and z83 §§7–8. Every
  imported lemma uses only invariants that §2 items 1–4 establish for the new seed:
  * scalar profiles, reserve digits and hull;
  * local-pair embeddings over `K` (restriction from the auxiliary field);
  * UFD/units after constant extension (affine `d`-space);
  * trivial geometric covers;
  * dense `K`-points.

  The one structural change is that `P` may split after a constant extension. L141 and L151 handle it correctly: prime
  persistence is needed only for primes of the given base, and z82 §9's norm argument for pivot coprimality works over `L`.
  This is a *relative* audit, as the note says; I did not replay z82 §10's degree-2 lattice orientation for the new seed.
* N6. **Universal negative control (L39).** Correct: the Dirichlet prime `q=1+840Y` has fibre equal to the previous function
  field, which is regular over `K`.
* Minor m6 (L5, L141). The `T_Π` part of §9 does **not** depend on §§2/8. The §0 label should separate "`T_Π ⊭ U`: PROVED rel.
  z81–z83 (twice audited) + §§4,9" from "norm-seed model exists: PROVED rel. the §8 interface audit". That way a later gap in
  §8 cannot be read as touching the `T_Π` separation.

## 4. §§3, 5, 6, 10, 11: verified (scoped)

* **§3 norm test (L43).** Thue gives `0<|k|≤1+|e|`. `P` is inert in `K(√e)[P]`, so norms have even order. ✓
* **§4 trap (L51–65).** Reciprocity gives least QNR exactly `l` near `α` (`n≡1 (8)`, `n≡1 (s)` for `s<l`, `α_l` nonsquare). The
  finite-overlap argument (`h_i≍λ_i`, block cuts at gaps `>2C_k²`, triangular back-substitution) and the CVP error bound
  `|⟨x−u,b_i*⟩|=O_k(h_i²)` are correct. This part is relative to `LOGIC_NONSQUARE_PROFILE`, ET 1.9, z83 C and BGW; I did not
  re-verify those inputs.
* **§4.1.** The symbolic degree descent is correct: odd-parity off-diagonals vanish in the limit by Cauchy–Schwarz, the
  same-parity kernel shear lowers the degree sum, and the `bℤ^k⊆V⁻¹ℤ^k⊆b⁻¹ℤ^k` Hermite step is valid. The `7/8→3/4`
  slack trick is valid.
* **§4.2.** `P(T_j)=B_j²` checks. The profinite exponent argument is valid: the image of `ε^s` modulo scalars has the same order
  as that of `ε` for `s∈Ẑ^×`, so `B_s` is a unit everywhere. The infinitude of primes is correctly marked CONDITIONAL.
* **§5 (L89–107).** I re-derived the main points:
  * The constants of `R` are `ℤ` and the order is discrete.
  * `π_j` is everywhere a unit, `c_j≡1 (840)` (order of `ᾱ` mod `l`), and `R/π_jR≅ℚ(ζ)` (surjective by a constant `k∈ℚ`
    correction).
  * Unprotected factors have infinitely many standard divisors, so the primes are exactly `±l` and the `π_j`.
  * **Bézout.** My own proof: with `ρ=uf+vg`, correct `a=uc/ρ+kg` by a constant `k∈ℚ` at the finitely many bad primes.
    Still, §5 should state it rather than leave it implicit in "persist there" (m7).
  * The composite transparency via Hilbert reciprocity is correct: one degree-1 prime above each `l|n`, and the tame symbol
    `(H(t)/l)^{v_l(n)}`.
  * The strict sign `(−g/n)=−1` matches `LOGIC_SPLIT_SQUARE_TEST`.
  * The `√2`-floor obstruction checks: `|x²−2y²|<6`.
* **§6 (L109–115).** Correct:
  * Divisor signs: `(q/p)=(p/q)=1`, and `2|vw⇒p≡1 (8)`.
  * Word algebra: `v'|u+1`, `v'|p−1`.
  * Dickson admissibility: all forms are 1 at `z=0` except `p=29²`, and `z=13` handles 29. No divisor of 840 is `≡25 (29)`.
  * The final Jacobi `+1`: `p≡29²` modulo every prime of `840·d_v`, and the cofactor gives `≡v`.
* **§10 (L183–204).** Every algebraic step checks:
  * `r` is a primitive prime with fibre `K(i)(…)`, and `±e` are both squares, so Thue gives two norm equations.
  * First split: non-`r` edges have geometrically integral fibres (a torus at a nonzero norm target). At `r`, primality
    forces `D⊗κ_r` to be a field, hence `i∉D`, hence not both `√±e∈D`.
  * Even valuation before the split.
  * Case 1: units of polynomial/row lines, rank-4 quadrics and transitive tori are constants. The invariant-representative trick (shift
    `c_σ=0` from the entry sum) is correct.
  * Case 2: the Gauss test valuations force all `a_j` equal. Distinct primes `r,s` stay coprime after scalar extension by the
    norm argument.
  * Case 3: `L⊂D` would make the fibre reducible.
  * The vertical Brauer test `(−1,t)` checks: inert at `t=0`, and it survives rational extensions and subfields; residual
    quadrics at `l>C` are rational because `q₄` is isotropic over `k_l`.
  * Scope is correctly limited to this architecture. It is consistent with §5, where `r` is not prime.
* **§11 (L206–223), checked against the Kovalyov text.** Prop 2.23 gives Δ₀ absoluteness for end extensions; Prop 3.2 and the
  Thm 3.1 construction are as described. Details:
  * The constant-term map is a retraction (nonnegative support).
  * Zero-constant series are divisible by every old nonzero element (coefficients lie in `R_s`).
  * Largest exponent is additive (infinite-monomial convention), so mutually inverse nonnegative-support series are constants.
  * The failures of Lag, (Sep), Bézout, Farey, Dirichlet `2 mod 5` and PW all check.
  * `exp(p)` dominates the whole old power cut (`p=jb+r`).
  * Euler: `exp₀(p−1)=2^{q₀}X₀^z` with `z>0` has zero constant term, so it is `≡0 (p)`.
  * The conditional Euler ⇒ Q₂,₃/TS/`(2/p)` derivation (`z²=i`, `(z+z⁻¹)²=2`) is correct.
  * Minor m8: the Π₁ conclusions (L208) also follow at once from Kovalyov's Π₁-conservativity plus failure in `IOpen` models;
    saying so would shorten the paragraph.

## 5. Replay and falsifiers

The replay was a clean `git archive 9d84bfa1a` of the four scripts plus `scripts/z83_jug_dyadic.py`,
`data/z58/screens/star_prime_zeros.txt` and `data/z84/ie1_algo/`, extracted into `/tmp/ie1_audit/replay.*`. It ran under
`ulimit -v 6000000`, one at a time, using the repo `.venv` Python.

|script|time / peak RSS|vs archived|
|---|---|---|
|river → panel.txt|24.0 s / 63 MB|**identical**|
|metric|0.2 s / 16 MB|**identical**|
|composite|0.3 s / 53 MB|**identical**|
|quaternion|0.7 s / 53 MB|**identical** (515 lattices, all multiplier 1; `l+1` lines from norm `l` at 11 primes)|

* m9 (L132, L225). `uv run --offline --no-project` succeeds only where `uv` resolves the repo `.venv`, which has sympy. Run
  from a clean directory outside the repo, three scripts fail with `ModuleNotFoundError: sympy`. State the dependency.
* **F1–F4 (L117–126), checked against `panel.txt`:**
  * 14 `(★)` primes plus 17401609, and 9 hard primes plus the 22-digit one.
  * The 16/127 hit counts for the two largest hard primes, `(3,2,4)` at 17, and `(7,9,4)` at 241 with slots 62 and 35 all match.
  * 131 is `≡3 (4)`. The four misses 9601, 83449, 1724209, 1726201 and the miss 21841 are as stated.
  * §9 is a model failure, and the note correctly declines to read it as an ES statement.
* **FRONTIER §4 item 18** currently says "test a proposed countermodel only on `∀E₁` theorems … and, next, whichever of …".
  §9 supplies exactly such a test. Add rank-four LLL/Hermite on a residue-line quaternion lattice, and the rigidity screen
  from §2 above.

## 6. Triage, labels, consistency (for the orchestrator)

1. **Triage (L4).** "RECORD" fits §§1–2: a new relaxation model with the full positive package, TS, both supplements and all
   requested roots at `P`, with `¬ES(P)`. §9 is better classed **BARRIER-BROAD** under the corollary in §2: every
   rigidity-preserving power-cut tower fails `U`. It also requires a correction of a STATUS "unknown". §§3,10 are
   BARRIER-SCOPED, §11 is BARRIER-SCOPED/METHOD-CX, and §§6–7 are NULL/DATA.
2. **STATUS delta (L5).** Name `T_mix` alongside `T_Π`. Also replace STATUS L144's "Whether `T_Π`/`T_mix` satisfy `IE₁⁻`, or
   the rule theory `U` …, is unknown" with "both fail rank-four LLL, a `∀E₁` theorem of `U`" (pointer: this note §9). Per
   AGENTS §5 the `BCM_TS_LDIV` §0 scope sentence ("no separation of the merged structure from `U` is proved") needs an
   erratum pointer too. That is an orchestrator task; I edited no master file.
3. **Labels.** Mark "PROVED" for `T_Π`/`T_mix ⊭ U` as relative to z81–z83 plus `BCM_TS_LDIV` §§6.1,9 edge lists. Mark the
   norm-seed model "PROVED rel. §8 interface audit (no replay of z82 §10 deg-2 for the new seed)". Keep the prime-supply
   conditionals in §§4.2,5,6 as they are.
4. **Promotion gate.** Per AGENTS §3 this cross-lab review should come from a non-Claude reviewer. This audit is Claude, so a
   GPT/Astra pass on §9 is still formally owed before STATUS §1 promotion. Mathematically I see nothing blocking it.

## 7. Summary of findings by severity

|Severity|ID|Location|Finding|
|---|---|---|---|
|fatal|—|—|none|
|major (math)|—|—|none|
|major (scope/export)|S1|L1, L5, L158, L160|§9 also kills `T_mix`; "both" is inaccurate; STATUS L144 and `BCM_TS_LDIV` §0 are outdated|
|recommended|C1|L181|class-wide corollary via `BCM_TS_LDIV` §7.1: rigidity plus a nonscalar element ⇒ not `U`; add a FRONTIER §4.18 screen|
|minor|m1–m4|L160–170|edge-list pointers; rank-2 citation; "external characteristic 0"; "marked" wording|
|minor|m5|§9|classical quaternion ideal ↔ `ℙ¹(𝔽_l)` credit|
|minor|m6|L1–3|split the §0 label: `T_Π` part independent of §8|
|minor|m7|§5|state the Bézout proof for `R` explicitly|
|minor|m8|§11|Π₁ conclusions follow from Kovalyov conservativity directly|
|minor|m9|L132, L225|replay needs the repo `.venv` (sympy)|
|triage|—|L4|RECORD for §§1–2; BARRIER-BROAD for §9|

## 8. Addendum, written after the verdict was committed (8e31d82bb): comparison with R1/R2

I read `REVIEW_IE1_ALGO_R1_OPUS.md` and `_R2_OPUS.md` only after committing §§0–7; those sections are unchanged.
* **R2** contains no critique, only a provider error, so there is nothing to compare.
* **R1** reviewed commit `0ac3a6110`, which predates the note's §§8–11 (the interface proof, the §9 LLL separation, §10
  and §11). R1's line-by-line checks of §§1–6 match mine wherever we overlap: §2 algebra and ES exclusion, the §3 bounds,
  §4/§4.1 lattice arguments, §4.2, the §5 primes and transparency, the §6 Dickson family, and the replays.
* R1 major 1 (possible order/valuation coupling) is now answered by §2 items 1–5 and §8. My N3/N5 found no hidden coupling,
  but this is still a relative interface audit and not a replay of z82 §10 for the new seed.
* Both reviews independently flag the same RECORD triage and scope concerns. R1 majors 2–3 (prior art for §5, STATUS
  wording) appear to have been applied at `9d84bfa1a`: L91 and L1/L5 are reworded.
* New in this audit, absent from R1 because it postdates that commit:
  * verification of the §9 separation;
  * the extension to `T_mix` (S1);
  * the class-wide rigidity corollary (C1);
  * checks of §10 and of §11 against the Kovalyov source;
  * the quaternion replay.

The verdict stays **ACCEPT-WITH-FIXES**.
