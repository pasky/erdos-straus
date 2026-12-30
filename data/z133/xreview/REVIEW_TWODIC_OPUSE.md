# Cross-lab hostile review: `notes/z133/TWODIC.md` at `3fbfd4026`

Reviewer: Opus 5.5 (Claude), side agent `z133-rtwodice`. Author lane: Astra (GPT). Date: 2026-12-30.
Object: `git show 3fbfd4026:notes/z133/TWODIC.md` (311 lines). `git diff be5d0ade6..3fbfd4026` touches only that note: it
changes §0, repairs §5.1 and adds §§6–9. **No scripts or data are in the range.** The focus was §§6–9, above all the §7
extraction of `D_{wi}` without the `Q^E` row, plus the §5.1 repair.

**Verdict: ACCEPT-WITH-FIXES.** I found no FATAL or MAJOR defect. The §6 theorem follows from §§7–9 as written, given the
classical inputs. The fixes are one dangling pointer, the §0 wording and missing one-line justifications.
**No claim of ES** is made or implied. The construction has unbounded old support, and §9.3 says so correctly.
**Triage: BARRIER-SCOPED (agree).** This is one FRONTIER §6 line, merged with the z132 `GLN.md` line if they share a root
cause. STATUS delta: none.

## 1. What I checked, and how

| item | method | result |
|---|---|---|
| §5.1 repair: formulas for `h_s,h_r,h_R,h₀,h₁` | sympy, exact (R1) | SOUND |
| §5.1: reductions of `h₀,h₁,h_r,h_R` at Q (substitute `x=y/g`) | sympy (R1) | SOUND. `h₀,h₁` are only *reductions*; the old text was wrong to treat them as constants, and the repair is necessary |
| §5.1 (ii): rank of the five markers on `h_s,…,h₁` | by hand from the atom rows (R2) | SOUND: unitriangular over 𝔽₂ |
| §5.1 (i): Legendre bookkeeping, root choice at g, `(g/Q)=−1`, `(−xy/Q)=+1` | by hand (both k; `139,123`, `249,233`) | SOUND |
| §5.2: `16P₁=5P₀+15P₂−5P₄+P₆` on degree ≤3, the annihilator 8·16·2 | sympy plus by hand | SOUND |
| §5.3 tangent comparisons at Q, at the sensors and outside `B∪A` | by hand | SOUND, on Kummer data only, as scoped |
| §7.1: formula (12) (base point S, Kummer coordinate `(z_i−z_j)/(S−z_j)` of the conjugator) | by hand derivation | SOUND up to a common sign. The spans below do not depend on the sign |
| §7.2: the factorisation of all 21 differences, the list (13), the nine numerators, the rows `D_x`, `x+y`, `(1−y)x+y`, the `p`/`p−k` extraction | sympy `factor_list` on all 21 differences (R2) | SOUND. Every atom row matches the note |
| §7.2: `D_{w0}=−[p]−[p−k]−[kx−p]−[(k−p)x−p]` and the other operators as **integral** row combinations with no Q row | sympy rows plus an assertion (R3) | SOUND |
| §7.3: M = 𝔫 (the iterated-operator span from `e_w` equals the ideal) | hand check of D on the letters. **Exact rank replay** through degree 5 over 𝔽₂ and 𝔽_{10⁶+3} (R3) | SOUND. It holds even mod 2. Without `D_x` it **fails** |
| §7.3 "uniform orbit conclusion" | by hand (leading-term triangularity) | SOUND |
| §8 dual description, Artinian choice, restricted vs. kernel annihilator | by hand (Poitou–Tate sequence, descent at A) | SOUND |
| §8.1 interpolation, reduction to (14), orbit consequence (pairing computation) | by hand | SOUND |
| §8.2 Laurent/Vandermonde descent, the final step through `ℤ₂^×` | by hand | SOUND |
| §9.1–9.2 recursion, relative cocycle, weight-one vanishing of defects for n>1, the n=1 case | by hand | SOUND |
| §9.3 loss induction (`K=4H`) and convergence at `t=2^N` | by hand, order 1 and the general order | SOUND |
| §§1–4, §3 fibre/outer-action and §2 closedness | read only; not re-derived (not in the brief's focus; §§1–4 unchanged by this diff) | not checked |
| links | `git cat-file -e` at `3fbfd4026` | `notes/z133/TRANSFER.md` is **missing** (F1) |

**Replays.** All ran in one `mktemp -d` scratch directory (`/tmp/tmp.z3c8m75qct`), with one process each, under
`ulimit -v 2000000` and `timeout 45`, via `uv run --offline --no-project --with sympy`. Each took under 1 s. The scripts are not
committed, because the brief allows only this file.
* **R1** (`red.py`). Put `y=ph`, `g=kh−1`, `w=k/p`, `r=1/x`, `s=r+1/y`, `R=1+r`, `S=1+s`.
  - All five §5.1 expressions for `h_z=(S−z)/(w−z)` simplify to difference 0.
  - Substituting `x=y/g` (that is, `Q^E≡0`) gives exactly `(p+k)/k`, `k/(k−p)`, `ph+1`, `1/(1−ph)`.
  - The §5.2 identity holds identically on cubics.
  - `v₂(q^j−1)=v₂(3^j−1)` holds for seven primes `q≡3 (8)` and `j≤12`, as §§2, 8 use.
* **R2** (`fac.py`). This is the exact factorisation of all 21 differences among `{0,1,w,r,s,R,S}` over ℚ(x,p,k,h). The atoms
  are exactly `x, h, p, k, p−k, ph±1, gx−y (=Q^E)` and the nine numerators of §7.2. Their supports:
  - the nine numerators sit on single edges: `(R,0)`, `(r,1)`, `(S,0)`, `(s,1)`, `(w,r)`, `(w,R)`, `(w,S)`. The exception is
    `x+y`, on `(s,0)+(S,1)`;
  - `p−k` sits on `(w,1)` only;
  - `x` sits on exactly the 12 edges `{0,1,w}×{r,s,R,S}`;
  - `Q^E` sits on `(w,s)` only;
  - `p − [h-row]` gives `−(w0+w1+wr+wR)`.

  So every identity in §7.2 checks.
* **R3** (`lie.py`). The free associative algebra on the six finite letters, with derivations built from (12) for the rows of R2.
  The span of iterated operators applied to `e_w` is computed degree by degree.
  - With the note's eight operators `D_{w0},D_{w1},D_{wr},D_{wR},D_{Sw},D_{s0}+D_{S1},D_{s1},D_x`, the dimensions are
    `5, 30, 165, 930` in degrees 2–5, over both 𝔽₂ and 𝔽_{1000003}. These equal `dim 𝔫_d = W₆(d)−W₅(d)` (Witt).
  - Dropping `D_x` gives `4, 22, 111` in degrees 2–4: the s-insertion is really missing, as §7.3 says.

  The free Lie ring is pure in the tensor ring (Lyndon unitriangularity). So the mod-2 equality means the iterated-operator
  ℤ₂-lattice is the **whole** integral Lie-model lattice of 𝔫 in degrees ≤5, with index 1. This is stronger than "bounded
  index".

## 2. The sharpest claims, line by line

**§5.1 repair (sensor radicands).** The old text asserted `h₀=(p+k)/k` and `h₁=k/(k−p)` as rational numbers, and claimed
marker rows "vanish on h₀,h₁". That is false. `h₀=((y+1)x+y)/(xyw)` and `h₁=(x+y)/(xy(w−1))` depend on x. The constants are only
their reductions mod Q, which is all that (i) needs. The repair adds markers for `(y+1)x+y` and `x+y`:
* each of these numerators occurs in exactly one `h_z` (R2);
* the x marker hits all five;
* so the 𝔽₂ matrix is unitriangular, and every nontrivial product has an odd marker of odd valuation.

This gives disjointness from `ℚ(μ_{2^∞})` through its quadratic subfields `−1, 2, −2`. The five Q-polynomials `Q^E=c_i` have
`c_i=g·(root)−y`, which are nonzero and pairwise distinct (§7.2 roots; checked). So Schur, a nonroot lift mod `ℓ²`, CRT and
Dirichlet apply. I agree that the repair is needed and correct.

**§7.2 extraction without the Q row (main focus).** The worry was that the s-direction, or some `D_{wi}`, secretly needs the
`(w,s)` edge. Its only odd carrier is `Q^E`, which costs N bits.
* It does not. `D_{w1}` comes from an odd-valuation prime of `p−k`. After subtracting the y and `y±1` rows and the
  varying-marker rows, it is divided by an odd integer.
* `D_{wr}` and `D_{wR}` are single marker rows. `D_{w0}` is minus the cleaned p-row minus those three, with integer
  coefficients only.
* `D_{Sw}` comes from the `(y−g)x+y` marker.
* The s-insertion is supplied by `D = D_x+(D_{s0}+D_{S1})+D_{s1}`. I recomputed D on the letters:
  - `De_w=[e_0,e_w]−[e_r,e_w]−[e_s,e_w]−[e_R,e_w]`;
  - `De_0=[e_w,e_0]−[e_r,e_0]−[e_R,e_0]`;
  - `De_1=[e_0,e_1]+[e_w,e_1]−[e_r,e_1]−[e_R,e_1]`;
  - `De_r=[e_r,e_1]`, `De_R=[e_R,e_1]` and `De_s=[e_0,e_s]`.

  These are exactly the cancellations claimed in §7.3. The induction (append at the innermost slot, filtered by the s-count)
  then goes through. R3 confirms it.

No coefficient depends on N, on Q, or on the size of the chosen primes. **The uniformity claim of §7 holds.**

**§8 (restricted annihilator).** Three checks:
* `c(R_n)=h₀^n c(d)` needs `c(h₀^{±n})=0`, which (14) supplies.
* The lowest Laurent coefficient is `P_λ(f)f(2^eE_j)c(d)`. The `c(f)` term enters only at `z⁰`, and is killed by (14) when j=1.
* The pairing step `⟨f u, x v⟩=⟨u,xv⟩` for `f=xh₀x⁻¹` is correct: χ(f)=3 and the eigenvalue is 3.

The final step needs `c(g)∈D^K`. This follows automatically from `c|_K=0`, because `c(kg)=c(g·g⁻¹kg)`. Commuting with h₀ then
gives `D^{h₀}`, and `⟨3⟩` has index 2 in `ℤ₂^×`. The distinction between the *kernel* of localisation at A (dual to `L_A`) and
classes with zero weight-one local image (`H²(G_a,T_{≥2})` is killed by `2^{∑b_{j−1}}`) is correct and is exactly what §9
needs. The `H²(ℤ₂(1))` caveat is correctly left out.

**§9.** For n>1 the weight-one projection of the global defect vanishes identically. Each earlier `π(a_i)` is a cocycle, and the
projection `N_w→ℤ₂(1)e_w` is a homomorphism. At n=1 the class lies in the kernel of localisation at A. So the restricted
lemma suffices at every order with **one** A, chosen before the recursion. The loss induction checks: order 1 gives `≤H`
locally and `≤2H` globally; order n gives `≤Kn−3H` locally and `<Kn−H` globally. Convergence at `t=2^N`, `N>K+r+a`, follows.

## 3. Required fixes, by location

* **F1 (§6 last paragraph and §9.3, MINOR but blocking export).** `[TRANSFER §5](TRANSFER.md)` and "the moving-prime lemma
  of TRANSFER" point to `notes/z133/TRANSFER.md`, which does not exist at `3fbfd4026`. Either land that note first or cite it by
  branch or commit. The §9.3 "failure of compactness" paragraph leans on it.
* **F2 (§0 Result).** "the completed difference classes can even come from full local sections prime by prime" overstates
  §5.3. Replace it with "their **Kummer data** agree with those of a full local section at every place (higher local
  restrictions not asserted)". That is the wording §5 and §6 themselves use. In the same sentence, make the quantifier order
  explicit: for each m, a different seed (`N=N(m,a)`).
* **F3 (§7.1–7.2, one sentence each).**
  - (a) State the normalisation of the tame inertia elements: `t_q(τ_q)=ζ` for the fixed compatible system defining the
    meridians, chosen in a decomposition group. Conjugating by σ multiplies the leading operator by χ(σ). The exact integral
    cancellations in `D_{w0}` etc. need a common normalisation.
  - (b) Say explicitly that the rows of the fixed-constant primes (p, primes of `p−k`, `ℓ_h`, `ℓ_±`) may also carry
    varying-numerator valuations, removed by the nine marker rows. Also say that `ℓ_h` and `ℓ_±` are distinct from Q and from
    the nine markers.

  Both points are implicit in "after subtracting", but a referee will ask.
* **F4 (§7.3).** Cite Lazard elimination (𝔫 is free on the `ad`-words in the other letters) and the purity of the free Lie ring
  in the tensor ring. Then the integral version (`M_ℤ=𝔫_ℤ`) is stated rather than only "bounded index". Optionally quote the
  R3 replay.
* **F5 (notation, throughout §§3–9).** Several symbols carry two or three meanings:
  - **D** is the module `Hom(T,μ)` and also the derivation in §7.3;
  - **H** is `Π^ab`, the multiquadratic field and the loss constant of §9.3;
  - **K** is `ker χ₂` and also `4H`;
  - **x** is the denominator and also the group element in §8.1;
  - **B** is the ramification set and also the exponents `B′, B″`;
  - **L** appears as `L_A`, `L₃` and `Hom(T,ℤ₂(1))`;
  - **t** is the formal variable and also the `t_i`.

  Rename at least D (§7.3), H and K (§9.3) and x (§8.1).
* **F6 (§0 Review field).** Update it to point to this file.

## 4. Challenges considered and dismissed

* *"The span needs the `(w,s)` edge, so it secretly costs N bits."* No. R3 shows full rank without the Q row, and failure without
  `D_x`.
* *"(1) for split sensors only, so §8 loses non-split f."* This is handled by the `f_n=d^n f₀` interpolation. Here `d²` fixes the
  multiquadratic H, and (ii) supplies `f₀`. The cost is uniform in m.
* *"The Artinian choice of A depends on the order n."* No. `L_A` is fixed once, and every order uses the same restricted lemma.
* *"The seed changes with N, so the constants drift."* All constants are functions of m (lattice, BCH, Vandermonde, `e(m)`,
  `b(m)`, `c(m)`). H and the markers depend on N only through *which* primes are used, never through coefficients.
* *"Barrier triage overreaches."* The scope is fixed depth, unbounded old support and Kummer-level local compatibility, with
  no bounded-Σ or full-pro-2 claim. That is exactly what §§6 and 9.3 state. The 8/131 and 8/241 controls make it a genuine
  falsifier screen for any fixed-depth version of the criterion.

## 5. Not checked

* §§1–4 in detail: the §2 closedness/Chebotarev argument, the §3 fibre sequence and the outer-action factorisation, and the §4
  odd-weight surjectivity.
* Poitou–Tate at p=2 with the real-place modification, beyond the degree bookkeeping.
* The existence of an actual numeric seed for large E (no search was run).
* Degrees above 5 in R3. The hand proof covers them.
* No Lean.
