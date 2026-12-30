# Hostile cross-lab review: z133 TWODIC at `3fbfd4026` (§§5.1 repair, 6–9)

Reviewer: Claude Opus (Pi side agent `z133-rtwodicg`), 2026-12-30. Author lab: GPT/Astra. Scope of request: an independent hostile
check of §§6–9 (Poitou–Tate/Newton recursion at **every** prescribed fixed nilpotence class), denominator control, the failure
at uniform depth, and the scope at numerator 8. Source: `git show 3fbfd4026:notes/z133/TWODIC.md`, plus
`git diff be5d0ade6..3fbfd4026`. That diff touches only the note: no scripts or data changed. Internal review only.

## Verdict

**ACCEPT-WITH-FIXES.** Triage **BARRIER-SCOPED** is correct. STATUS delta: none. I found no CLAIMED proof and no major flaw.

* The §6 theorem is a *positive construction of fakes*. For each fixed class m and precision a there is a seed with
  `E=2^N`, `N=N(m,a)`, and an old support that moves with N. Together these pass the finite-depth tests.
* I checked every step of §§7–9 by hand at the level of detail the note gives. Each step holds, and each loss bound depends
  on m alone.
* The fixes below concern precision, missing cross-references and one consistency remark that should be in the note. None
  is a substantive gap.
* The label "PROVED rel. classical inputs" is acceptable as a sketch-level internal proof. Several standard steps (listed
  in "Not checked") are asserted rather than written out.
* This is no ES result. The construction gives no full pro-2 action. Its local compatibility at Q and at the sensors A is
  Kummer-level only.

## What was checked, line by line

### §5.1 repair (radicands h₀, h₁)
The `be5d0ade6` version treated `h₀=(p+k)/k` and `h₁=k/(k−p)` as rational identities. In fact they are only reductions mod Q.
The repair is correct.
* Sympy gives `h₀=p((y+1)x+y)/(kxy)`, `h₁=p(x+y)/((k−p)xy)` up to sign, `h_r=(ph+1)x/(h(kx−p))`, `h_R=x/(h((k−p)x−p))` and
  `h_s=xy/Q^E` (the last two after using `ky=p(g+1)`).
* At Q the reductions are `(p+k)/k`, `k/(k−p)`, `ph+1` and `1/(1−ph)`, because `s≡w`. I checked these by hand.
* Independence modulo ⟨−1,2⟩ and squares holds. The x-marker divides all five radicands, and each of the other four markers
  divides exactly one of `h_r, h_R, h₀, h₁`. The matrix is therefore triangular of rank 5.
* For (i), the four odd squareclasses are independent. The `ph±1` markers isolate two of them. The other two, `p±k`, are
  coprime odd nonsquares: `5 mod 8` for k=4 with p≡1 mod 8, and `139, 3·41` and `3·83, 233` for k=8.
* The sign `(g/Q)=−1` follows from choosing the root with `(Q/g)=+1`, by reciprocity for primes `≡3 mod 4`.
* `(−xy/Q)=+1` holds as §5.3 needs.

### §1 seed (replayed)
I replayed concrete seeds at `E=32` for (k,p) = (4,17), (4,41), (8,131) and (8,241). They used g = 71, 71, 239 and 463, and
Q = 883, 2003, 691 and 8387.
* x is an integer, `kxy/p=(g+1)x` and `t₃=Q^E/(xy)`.
* x is odd, `v₂(y)=1`, `v₂(x+1)=1`, `v₂(x−1)=2`, and `0<r<s<w<1`.
* All 21 differences have dyadic valuations in `[−1,3]`: the maximum is 2 for k=4 and 3 for k=8.

### §7.1 lattice and leading operators
* The Mal'cev/BCH facts are standard, and `exp(2^r T)⊂N_w` holds with `r=r(m)`.
* In (12), the conjugator coordinate `κ(z_i−z_j)−κ(S−z_j)` follows from the root-transport picture of §3. For tame inertia
  this gives the valuation row.
* Wild inertia is harmless: χ is trivial on `I_q`, so the image of `I_q` acts trivially on `Π^ab` and lies in a pro-2
  group.
* Conjugating τ multiplies its leading derivation by the unit `χ(σ)`, which is harmless.
* The text says "up to a common sign". I tested the only relative sign that could plausibly be wrong, between the edge
  terms and the base-point terms. Flipping it does not change the spanning result (computation 2 below), so §7.3 is robust
  to that sign.

### §7.2 arithmetic isolation
* With sympy I factored all 21 differences among `{0,1,w,r,s,R,S}` under `Q^E=gx−y`, `y=ph` (so `ky=p(g+1)`). Their
  numerators are exactly the nine linear forms listed, plus the constants `k, p, p−k, y, y±1` and `Q^E`.
* The x-row is `−1` on exactly the 12 edges `{0,1,w}×{r,s,R,S}`, as claimed.
* The rows give `D_{wr}`, `D_{wR}` and `D_{Sw}=−ad e_w` (from the numerators of `w−r`, `w−R`, `S−w`), `D_{s0}+D_{S1}` (from
  `x+y`) and `D_{s1}` (from `(1−y)x+y`).
* The explicit-p row is `−(D_{w0}+D_{w1}+D_{wr}+D_{wR})`. Together with `row(p−k)=D_{w1}` this gives `D_{w0}`.
* The roots (13) are distinct and differ from `y/g` for large h. I checked all pairs by hand.
* In the Schur/CRT step, each marker condition on Q has the form `Q^E≡c_F (mod ℓ)`, with distinct nonzero `c_F`. These are
  compatible with the conditions mod g and mod 8 and with the Legendre conditions.
* **Fix F4 below:** the extraction text is incomplete, though harmless.

### §7.3 every Lie word (independently replayed)
**Hand check.** I confirmed `D=D_x+(D_{s0}+D_{S1})+D_{s1}`, letter by letter:
* `D e_w=[e_0−e_r−e_s−e_R, e_w]`;
* `D e_0=[e_w−e_r−e_R, e_0]` and `D e_1=[e_0+e_w−e_r−e_R, e_1]`, where the s-terms cancel;
* `D e_r=−[e_1,e_r]`, `D e_R=−[e_1,e_R]` and `D e_s=[e_0,e_s]`.

So D never increases the number of s's on the letters other than w, and it inserts `−e_s` at w. The double induction
(length, then the number of s's) modulo `[𝔫,𝔫]` is correct. So is the standard closing step: a Lie subalgebra M with
`M+[𝔫,𝔫]=𝔫` in a graded nilpotent algebra equals 𝔫. M is closed under brackets because `[D, ad b]=ad(Db)`.

**Computation.** Working in the tensor algebra, I built the span of iterated applications of the eight available operators
to `e_w` and compared it with `dim 𝔫_d = L_d(6)−L_d(5)`.

| degree d | dim 𝔫_d | rank of the span | method |
|---|---|---|---|
| 1–4 | 1, 5, 30, 165 | equal | exact, mod 1000003 and also mod 2 |
| 5 | 930 | 930 | floating-point rank only (EVIDENCE) |

**Uniform orbit conclusion.** The spanning operators are universal derivations, independent of p, N and the seed. The
eigenprojection for `h₀` costs `2^{Σb_{j−1}}`. The triangular-determinant argument then gives `c=c(m)`. This is correct.

### §8 relative H²
* **Exact sequence.** The sequence `⊕_A H¹ → H²_c → H²_rel → ⊕_A H²` is the triangle obtained by dropping the A-local
  terms. Its dual is `{c∈H¹(G_{B∪A},D): c|_{G_a}=0}`, by perfect local duality. Such classes are unramified at A, so they
  come from `H¹(G_B,D)`.
* **Real place.** Ordinary and Tate cochains at ℝ differ only in degrees ≤0, so degree two is unaffected, as the note says.
* **Weight-one reduction.** Classes with zero weight-one image at A reduce to the kernel case, because `H²(G_a, T_{≥2})` is
  killed by `2^{Σb_{j−1}}` (`a≡3 mod 8`). Correct.
* **Artinian step.** `H¹(G_B,D)` has finite socle, so it is Artinian, and the intersection over all allowed sensors is
  attained by a finite A. The closedness argument for (1) is correct: the lift y can be moved into the finite group
  `D[2^{N+B′}]` using the divisible trivial `D₀`.
* **§8.1.**
  * `(d−1)^m=0`. `P_λ(f_n)c(f_n)` is a binomial polynomial of degree ≤ `(m−1)²+m ≤ m²` that vanishes at even n. The integer
    identities are valid on torsion coefficients.
  * After normalising `c(h₀)∈D₀`, the scalar `P₃(1)` has valuation `Σb_{j−1}`.
  * The "useful consequence" is correct. For `f=xh₀x⁻¹` and `t=x2^b v`, `⟨fφ,t⟩=χ(f)φ(f⁻¹t)=φ(t)`, so `P₃(1)` kills
    `⟨u, x2^bv⟩`.
  * I replayed the m=2 identity `16P₁=5P₀+15P₂−5P₄+P₆` from §5.2 on the binomial basis.
* **§8.2.**
  * `c(R_n)=h₀^n c(d)`, because `c(h₀^{±n})=0`.
  * The sum `R(z)=1+Σ_{i<l} z^{l−i}E_i(d−1)E_l` is correct, since `E_i(d−1)E_l=0` for `i≥l`.
  * The restriction of `U(z)` to `D_{≤j}` is legitimate: `2^eE_i` preserves the saturated sublattice.
  * The lowest coefficient `z^{1−j}` is exactly `P_λ(f)f 2^eE_j c(d)`. For j=1 the constant term is removed by (14).
  * The Vandermonde nodes `3^n` give a determinant of bounded 2-valuation.
  * The final step is correct: `c|_K=0`, the values are `h₀`-fixed, and `⟨3⟩` has index 2 in `ℤ₂^×`.
* **Constants.** Every constant here (b, c, e, the Vandermonde valuation, C) depends on m alone. Nothing depends on |B|,
  |A|, N or p.

### §9 nonlinear recursion and denominators
* **Linearisation.** At t-order n, BCH gives the additive differential plus terms in strictly lower orders. This is correct
  because all logarithms have zero constant term.
* **Weight-one parts.** The weight-one projection is additive. At order n>1 both the global and the local defects have
  identically zero weight-one part, because the target u has weight-one only at order 1. So the *restricted* lemma of §8
  suffices. Order 1 is the linear problem `(0,u₁)`, which has zero A-image.
* **Loss bookkeeping.** I re-derived the bounds with H greater than the primitive loss plus the polynomial loss, and K=4H:
  * the local target `u_1` has loss ≤ 2H;
  * the global `a_1` has loss ≤ 3H = K−H;
  * at order n, the products of at least two factors cost Kn−2H (global) or Kn−4H (local) before losses;
  * the linear term `u_n` costs ≤ Kn−2H.

  The induction closes, and BCH has bounded length because the class is m. The terms at `t=2^N` lie in
  `2^{(N−K)n+H}T`, so they converge, and `exp` lands in `N_w` once `N−K+H≥r`.
* **Matching at 2.** The final conjugation by `b_2∈N_w` changes the global cocycle by a coboundary, so the matching at 2
  is literal.
* **Outer action.** The step "section mod `Γ_{m+1}Π` ⇒ outer action on `F/Γ_{m+2}F`" is correct, because `Γ_aΠ` acts
  trivially mod `Γ_{a+1}F`.

### Consistency stress test against TRANSFER §7 (sibling branch, `8d8acef0d`)
TRANSFER §7 proves, for TWODIC-type seeds at `E=2^16` with **ε-sensors** (`Frob_a(L)=ε`), that **no** section exists at
class 8,912,967. Its key input is that z is trivial at 2. That forces `E·log₂Q + Σ_a e_a·log₂a = 0`, so some sensor has
`v₂(e_a) ≤ log₂E`.

I checked whether this contradicts the TWODIC §6 theorem. It does not:
* TWODIC may take sensors that are merely split in H, and those avoid TRANSFER's (13).
* Even with ε-sensors, the obstruction depth grows like `~N·2^{N+3}` when `E=2^N`. TWODIC needs only `N=N(m)`, polynomial
  in m. So `m < d(N)` always holds.
* The §6 bullet "all displacement valuations ≡0 mod 2^a at A" is consistent only because `a ≤ N` (in fact the construction
  gives `a ≤ N−K+H`). It can **never** hold with `a>N`.

The note should state this explicitly (fix F3). It is the natural falsifier of the §6 bullet, and it explains why the
uniform-depth limit fails even before the old support is considered.

### Failure at uniform depth (§9.3)
The diagnosis is correct. The marker primes of §7.2 are new old-support primes for each N, and the seed has valuations ±1
there. So hypothesis 1 of TRANSFER's moving-prime lemma fails, and no diagonal extraction is available. The constants
c(m), C(m) and K(m) grow with m, so a fixed seed cannot serve every depth. TRANSFER §7 shows this is not only a weakness of
the proof: for ε-sensors at fixed E, depth is genuinely obstructed.

### Scope at 8
I brute-forced `8/p = 1/x+1/y+1/z`, exactly over all `x∈(p/8, 3p/8]`. There are **no** representations at p=131 and
p=241. The control p=137 has representations, for example `(18,354,72747)`.

So "full 8/p failures" is correct. At those two primes TWODIC exhibits finite-depth fakes that pass every finite-depth test
of §0 where no solution exists. That is the content of the barrier. The §0 Scope restriction of §§5–9 to these two k=8
primes, and to k=4 with p≡1 mod 8, matches what §5.1 uses: squareclass independence of `p±k`.

## Required fixes (by location)
* **F1 (§0 Result).**
  * "At one prescribed hard prime" is undefined. Replace it with the exact range: k=4 and p≡1 mod 8, or (8,131) and
    (8,241).
  * "every valuation-zero test of the proposed pro-2 criterion" should say *the §0 interface tests* (TRANSFER §5's
    normalized finite tests at each precision). It does not mean GLN's `IsGeometricWithCusps` at every prime. Local
    geometricity at Q and at A is matched on Kummer data only.
* **F2 (§0 Review; links).**
  * Update `Review:` to this file.
  * The link `TRANSFER.md` is dangling at `3fbfd4026`: the file exists only on `side-agent/z133-transfer`. Pin the commit,
    or note the dependency on the merge.
* **F3 (§6 theorem and §9.3).** Add the 2-adic log constraint `2^N log₂Q + Σ_{a∈A} e_a log₂a = 0` (`v₂(log₂a)=2`). It gives
  `min_a v₂(e_a) ≤ N`, so the precision a must satisfy `a≤N`. Cross-reference TRANSFER §7: depth is obstructed at
  `~N·2^N` for ε-sensors. State the resulting depth/E trade-off, which forces `N(m)≳log₂m`.
* **F4 (§7.2).** "At p isolate p by subtracting the y row" is incomplete. The prime p (and the odd primes of `p−k`, and the
  h- and `ph±1`-markers) may divide `x±1` or other numerators. Say "subtract all atomic rows with nonzero valuation at that
  prime". This is harmless, because every numerator row is available from its private marker.
* **F5 (§7.1 (12)).** Give a source for the convention, or a one-line derivation of `κ(z_i−z_j)−κ(S−z_j)`. Note that the
  spanning result does not depend on the relative sign of the base-point terms (computation 2 below).
* **F6 (screen table).** F2 still says "low-weight matching". Update it to "every fixed nilpotence class (§§6–9)" at 131
  and 241.
* **F7 (export).** For the FRONTIER §6 one-liner, merge with TRANSFER §7 under one root cause: finite-depth or Kummer-level
  local data versus pro-2 compactness with moving support. WAVES gets a line only. No STATUS row.

## Coverage and what was not checked
**Replayed.** All scratch work was done in `/tmp/twodic_rev.t2Pfcx`, with each command under 2 minutes and memory capped at
4 GB.
1. Concrete §1 seeds for the four (k,p) pairs above.
2. The §7.3 span rank: exact through degree 4 (mod a large prime and mod 2), floating-point at degree 5. I repeated it with
   the S-term sign flipped, and the result was the same.
3. Exact factorization of the 21 differences and of the radicands h_z.
4. The m=2 Lagrange identity.
5. The non-existence of representations of `8/131` and `8/241`.

**Hand-checked.** §§5.1, 7.1–7.3, 8 (all of it) and 9 (the recursion and the loss induction), at the note's level of detail.

**Not checked.**
* The full ℤ₂/real-place Poitou–Tate formalism for the relative cone at p=2, beyond the degree argument.
* The étale-to-Lie dictionary behind (12) beyond the root-transport sketch. In particular, I did not check that
  `log N_w`-span lattices are Galois-stable with the stated weight graded pieces.
* The rank check above degree 5, and the 2-adic index of the orbit span (which only needs to be bounded).
* §§2–4 were not re-reviewed beyond the pieces §§6–9 reuse.
* TRANSFER §7 itself.
* Anything about GLN or Lean.
