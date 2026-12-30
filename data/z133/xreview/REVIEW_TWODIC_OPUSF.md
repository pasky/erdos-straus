# REVIEW_TWODIC_OPUSF — hostile cross-lab review of `notes/z133/TWODIC.md` at `3fbfd4026`

Reviewer: Opus (Claude), independent of the Astra author. Internal only, not refereed.
Pin: `git show 3fbfd4026:notes/z133/TWODIC.md`; diff `be5d0ade6..3fbfd4026` (note only: no scripts or data in this range).
Focus as instructed: §§6–9, mainly §8.2 (dual filtration Vandermonde) and the relative-H² kernel (§8), plus the scope of the nonlinear lift (§9) and the §9 bounds.

## 0. Verdict

**ACCEPT-WITH-FIXES.** I found no mathematical error in the §8 lemma (kernel form), §8.1, §8.2, §7.3 or the §9 recursion and convergence. The fixed-class theorem in §6 is believable as stated, with the order of choices it gives (p, m, a → N → seed, B → A). The label PROVED (rel. classical inputs) for §§6–9 is acceptable after one cross-lab review (this one), **provided** the fixes in §5 below are made. The main ones: cite or derive the inertia leading derivation (12); state the constants C(m), H(m) and N₀(m) explicitly; untangle the overloaded notation; and reconcile §9.3 with the sibling result TRANSFER §10, which says each such seed is obstructed at a seed-dependent finite depth.

* No CLAIMED proof of ES. No major flaw. No parent alert needed.
* Triage: **BARRIER-SCOPED** is correct. For FRONTIER §6, use one line merged with TRANSFER §10 (same root cause: a single-edge displacement passes every fixed class and fails at a depth that depends on the seed). **STATUS delta: none** is correct.

## 1. What I checked line by line

### §8 lemma (relative H² kernel)
* The exact sequence `⊕_A H¹(G_v,T) → H²_c → H²_rel → ⊕_A H²(G_v,T)` is correct. The Pontryagin dual of the image of `H²_c` in `H²_rel` is `ker(H¹(G_{B∪A},D) → ⊕_A H¹(G_v,D))`. A class trivial at a is unramified at a, so it descends to `L_A ⊂ H¹(G_B,D)`. ✔
* Real place: the remark "ordinary cochains suffice in degree two" is right, by the five lemma applied to `H¹(G_S) → ⊕H¹(G_v) → H²_c → H²(G_S) → ⊕H²(G_v)`. Ordinary and Tate cohomology of `G_ℝ` agree in degrees ≥1. The note gives no argument; see fix F6.
* Passing from the kernel to the "zero weight-one image at A" subgroup is right. If the image at a is zero in `H²(G_a,ℤ₂(1))`, the local class comes from `H²(G_a,T_{≥2})`. That group is killed by `2^{Σ_{j≥2} b_{j−1}}`, because `H²(G_a,ℤ₂(j))^∨ = H⁰(G_a,(ℚ₂/ℤ₂)(1−j))` has order `2^{v₂(a^{j−1}−1)}`. I checked that `v₂(a^i−1)` equals `b_i = v₂(3^i−1)` for every `a ≡ 3 mod 8` (it is 1 for odd i and `2+v₂(i)` for even i, since `a² ≡ 9 mod 16`), so the bound is uniform in a. ✔
* Choosing A by the Artinian property is fine: `H¹(G_B,D)` is cofinitely generated, and the `L_a` are submodules. ✔

### §8.1
* `P_λ(f)(f−1)=0` on D: the factors are commuting polynomials in f and the graded scalars are `λ^{1−j}`, j=1..m. ✔ From (1) this gives `P_λ(f)c(f)=0` for f that fix H.
* Removing the H condition: `f₀` exists by (ii) (H is disjoint from `ℚ(μ_{2^∞})`). `d=ff₀⁻¹` lies in ker χ. `d²` fixes H because Gal(H/ℚ) has exponent 2. `c(d^n)` is a binomial polynomial of degree ≤m and `P_λ(f_n)c(f_n)` has degree ≤`(m−1)²+m ≤ m²`. Interpolating at even n uses the adjugate of an integer matrix of full rank, so the result is valid with torsion coefficients. ✔
* The normalisation `c(h₀)∈D₀` holds because `h₀−1` maps D/D₀ onto itself (divisible pieces, nonzero scalars). Then `2^{B′}c(h₀)=0`. ✔
* "Useful consequence": take `f=xh₀x⁻¹`. Then `x·v` is an eigenvector of f with eigenvalue 3 in `T⊗ℚ₂`, and for every φ in D, `⟨fφ, x2^bv⟩ = χ(f)⟨φ, 3⁻¹x2^bv⟩ = ⟨φ, x2^bv⟩`. So `⟨P₃(f)fu, x2^bv⟩ = P₃(1)⟨u, x2^bv⟩`. Together with the orbit bound this gives `2^{B′+c}u=0`. ✔ This is where the orbit-spanning property (§7) does all the work. In the split case `T=ℤ₂(1)⊕ℤ₂(2)` the statement is false, as it should be.

### §8.2 (dual filtration Vandermonde), every step
* `c(R_n)=h₀^n c(d)` uses `c(h₀^{±n})=0`. ✔ (15) is (14) applied to `fR_n`, which has the same χ. ✔
* `R(z)=1+Σ_{i<l} z^{l−i}E_i(d−1)E_l`. On D, d−1 maps `D_{≤l}` into `D_{≤l−1}`, so only the terms with i<l survive and there are no negative powers. `U(z)` gives `h₀^n` on `D_{≤j}`. ✔
* Torsion: one 2^e is used for both operator expressions. The scaled coefficients preserve L, and `L_{≤j}→L` for the second one. Two integral operators that agree on `L⊗ℚ₂` agree on `(L⊗ℚ₂)/L`. ✔ No rational projector is ever applied to torsion.
* The exponents run over `[1−j, (m−1)²]`. Multiply by `z^{j−1}` and use the Vandermonde matrix at `3^n`; its determinant `∏(3^{n′}−3^n)` has bounded 2-adic valuation. ✔
* Lowest coefficient: only `z⁰` of `P_λ(fR(z))` times `E_j` from U contributes. When j=1 the constant term also contains `2^eP_λ(f)c(f)`, which is 0 by (14). ✔ `2^eE_j` acts as `2^e` on `D_{≤j}/D_{≤j−1}`. The scalings are uniform over d∈K and preserve (14). ✔
* End of the argument: once c vanishes on K, its values are K-fixed. (I checked: `c(g)=c(gk)=(gkg⁻¹)c(g)`.) Commuting with `h₀` and `c(h₀)=0` give `(h₀−1)c(g)=0`. The kernel estimate then gives `2^{B′}c` with values in D₀, i.e. a homomorphism killed on `3^{ℤ₂}`, which has index 2. ✔

**Conclusion on §8:** correct as written. The bound depends only on m, through `B′`, the two determinant valuations, e, b and c(m). The note never writes C(m) down (F4).

### §7 (tangent orbit)
* I checked the formula (12) for the class-two conjugator, `κ((z_i−z_j)/(S−z_j))`, against the standard path computation. It is right up to the stated sign. It needs a citation, and also a justification that the action of odd inertia on the pro-2 group goes only through `ℤ₂(1)` (F1).
* **Replay (script in a scratch dir, sympy and numpy, `ulimit -v 4 GB`, <45 s; not committed).** I factored all 21 differences among `{0,1,w,r,s,R,S}` over `ℚ[x,y,p,k]`. The valuation rows agree with the note: `D_x` is −1 exactly on the 12 edges `{0,1,w}×{r,s,R,S}`; `D_{x+y}=D_{s0}+D_{S1}`; `D_{Sw}=−ad e_w`. All 8 operators of §7.2 lie in the **ℤ-span** of the available rows: the markers, y, y±1, p−k, and `p+F_Q`, with the Q row not used separately. Example: `D_{w0} = −(row_{kx−p}+row_{(k−p)x−p}+row_{S−w num}+row_{p−k}+row_{p}+row_{F_Q})`. (In the actual seed `v_p` of the S−w and w−s numerators is 1. This is consistent with the note's "subtract the y row".)
* **Replay of the §7.3 claim `M=𝔫`.** I iterated the 8 operators on `e_w` in the tensor algebra on 6 letters. The ranks of `M_k` for k=1..4 are 1, 5, 30, 165, which equal `dim 𝔫_k = L_k(6)−L_k(5)`. This holds **over 𝔽₂ as well** as mod a large prime. So in these degrees the ℤ₂-span of the leading vectors is saturated, and c is 0 there. I did not finish degree 5 (930-dimensional) within the time budget. I also checked the s-insertion argument by hand: D sends e_w to `[e_0−e_r−e_s−e_R, e_w]`, e_0 to `[e_w−e_r−e_R, e_0]`, e_1 to `[e_0+e_w−e_r−e_R, e_1]`, e_r and e_R to `−[e_1, ·]`, and e_s to `[e_0, e_s]`. The double induction (on length, then on the number of s's) is sound.

### §9 (nonlinear lift) and its bounds
* Linearising in t is valid: the order-n error is central modulo `t^{n+1}`, and the linear term uses the **untwisted** action. The nonabelian problem therefore reduces, order by order, to the abelian relative H² of the whole T. ✔
* The order-n global defect has weight-one projection identically 0 for n>1, because the projection to `ℤ₂(1)e_w` is additive and the lower coefficients are cocycles there. So the restricted annihilator of §8 is exactly what is needed. The order-1 class is `(0,u_{·,1})`, which lies in the kernel part. ✔
* Bookkeeping with H and K=4H: I rechecked all four cases (local and global, order 1 and order n). The inequalities need `P+Pr ≤ H` and hold. ✔ The series converge for `N>K`, land in `2^{N−K+H}T`, and give `v_a ≡ 0 mod 2^a` once `N−K+H ≥ a`. ✔
* Scope of the lift: it is a **small-target Hensel lemma** around the base section. It needs `t=2^N` deep inside `exp(2^rT)`, which is why N must grow with m. The note states this correctly ("cannot hold the seed fixed and increase depth").
* Sanity check on the weight-one level (m=1): the displacement is `2^Nκ(Q)+Σ_A e_aκ(a)`, with dyadic constraint `Σ e_a log₂a = −2^N log₂Q`. The `log₂a` have valuation exactly 2 for `a≡3 mod 8`, so the denominators are bounded. This agrees with the note's remark in §3.
* Dimension heuristic for m=2 (my own; it is no part of the proof). `H¹(G_S,ℚ₂(2))=H²(G_S,ℚ₂(2))=0` over ℚ, so the weight-two parts at 2 can only be reached through lifts of weight-one classes ramified at A. Each sensor contributes one rational dimension. That is consistent with the §8 claim, and I see no Soulé/regulator contradiction, because the even-weight pieces are never interpolated alone.

### Spot replays outside the focus
* §1 numeric seeds with E=32: (k,p)=(4,17),(4,41),(8,131),(8,241) give g=71,71,239,463 and Q=883,2003,691,8387. For each: x is an integer and odd, `v₂(y)=1`, `v₂(x+1)=1`, `v₂(x−1)=2`, and `kxy/p=(g+1)x`. ✔
* §5.2 identity `16P₁=5P₀+15P₂−5P₄+P₆` on `binom(n,k)` with k≤3: checked by hand. ✔
* Symbolically, `w−s=Q^E/(xy)` and `S−w=((y−g)x+y)/(xy)` under `y=ph`, `g=kh−1`. ✔

## 2. Main challenge: consistency with TRANSFER §10 (sibling lane)

`side-agent/z133-transfer` at `02c771f4e`, which is later than this pin and unreviewed, has §10. It proves that **this** single-edge displacement is impossible through class D for every choice of sensors. Writing `j=2^{v₂(v_Q z₀)}`, `l=v₂(v_Q z₀)+1` and `b=⌈log₂(4Q^j+1)⌉`, the condition is `D ≥ 4b+l(1+2·2^{4b})` (TRANSFER (17)). TRANSFER applies (16) at q=Q to TWODIC's §5.1 seeds.

* **No contradiction.** For TWODIC, `v₂(v_Q z₀)=N`, so the obstruction depth is at least `3(N+1)+4`, even with the smaller-b variant. TWODIC needs `N>K=4H`, and `H ≥ C(m) ≥ Σ_{j≥2}b_{j−1} ≥ m−1`. So `D_TRANSFER(N(m)) > 12(m−1) > m` and the two results are compatible. The compatibility rests on the size of the unstated constants, which is one more reason to state them (F4).
* **Consequence for TWODIC's framing.** §9.3 ends: "At 4 the missing step remains to control the old support or to find a different limiting argument." If TRANSFER §10 holds, no limiting argument can rescue *this seed family*: every seed is dead at a finite depth that depends on the seed. The §6 theorem is therefore sharp in its quantifier order. "Each m separately, seed after m" cannot be replaced by "one seed, all m". The note should say so (F2) and drop the suggestion that controlling the old support is the only missing step.

## 3. Weaker points (not errors)

* (12) is asserted with a one-paragraph "Indeed". A hostile reader needs a reference (Ihara; Nakamura on the Galois action on π₁ of the punctured line; Deligne 1989) or a derivation. The derivation must cover markers where S itself collides with a mark mod ℓ, and must show that wild and prime-to-2 tame inertia act trivially on the pro-2 group. That follows from stable reduction over ℤ_ℓ of the line with ℚ-rational marks.
* §7.1 says the lattice `T=⟨log N_w⟩` differs from the Hall/Lie-ring lattice by bounded index and that BCH denominators are bounded. Both are standard but not quantified.
* §6 bullet "the dyadic geometric action exactly (up to identification)": the identification is one global conjugation by `exp b_2` (§9.3). Say that.
* §0 Result calls p "one prescribed hard prime", but the §6 theorem is stated for the whole §5 range (k=4, p≡1 mod 8, plus 8/131 and 8/241). Align the two.
* Context, not priority: finite-depth nongeometric sections are expected once auxiliary ramification is unrestricted. Compare Hoshi, *Existence of nongeometric pro-p Galois sections of hyperbolic curves* (Publ. RIMS 2010), and Selmer-variety dimension counts with relaxed local conditions (Kim). Citing these would show that §6 is a natural instance, not a surprise.

## 4. Form

* Notation is overloaded in §§3–9, which hampers checking:
  * **H**: multiquadratic field, `Π^ab`, and the bit budget in §9.3.
  * **K**: `ker χ₂`, `4H`, and the Kummer class `K(·)`.
  * **a**: precision, sensor primes, and cochains `a_g`.
  * **D**: dual module, derivations `D_v`, and `D_{≤j}`.
  * **E**: exponent and projectors `E_i`.
  * **c**: cocycle and the constant c(m).
  * **B**: place set and B′, B″.
* The link `TRANSFER.md` does not resolve at this pin; the file exists only on `side-agent/z133-transfer`. Either merge it first or pin the commit.
* The §8 Lemma statement and the blockquote under it say the same thing twice, with different constants. State `C_ker(m)` and `C=C_ker+Σ_{j≥2}b_{j−1}` once.
* `Review:` in §0 should cite this file.

## 5. Required fixes, by location

| # | Location | Fix |
|---|---|---|
| F1 | §7.1, (12) | Cite or derive the leading derivation of tame inertia at odd ℓ for the action based at S. Include markers where S collides with a mark, and the fact that the action goes only through tame `ℤ₂(1)` (stable model over ℤ_ℓ). Fix the sign convention. |
| F2 | §9.3 last paragraph; §0 Scope | Cross-reference TRANSFER §10 at `02c771f4e` (unreviewed): each single-edge seed is obstructed at depth (17). State that the §6 quantifier order is sharp for this family, and remove or soften "the missing step remains to control the old support" at k=4. |
| F3 | §6 bullet 2 | Replace "up to identification" with "after one global conjugation by `exp b_2`". |
| F4 | §8 Lemma, §9.3 | Give explicit (crude) `C(m)`, `H(m)`, `K`, `N₀(m)`, at least as the sum of the named contributions (B′, Vandermonde valuations, e, b, c, BCH and lattice denominators). Add the consistency remark `D_TRANSFER(N₀(m)) > m`. |
| F5 | §§3–9 | Rename the overloaded symbols (H, K, a, D, E, c, B). |
| F6 | §8, first paragraph | Add the one-line five-lemma justification for using ordinary cochains at the real place. |
| F7 | §0 | Align "one prescribed hard prime" with the §5 range. Make the `TRANSFER.md` link resolvable. Fill in `Review:`. |

## 6. Coverage: what I did **not** check

* §§1–5 beyond the spot replays above. The `ℤ₂`-limit argument for Poitou–Tate in §2 was accepted as standard. The outer-action descent in §3 and the independence claims of §5.1 were read but not stress-tested.
* No numerical construction of the §7.2 marker primes or of a full §5/§7 seed with `E=2^N`, N large.
* Lie spanning beyond degree 4; the degree-5 replay timed out at 45 s.
* The integral index of `log N_w` against the free Lie ring, and the BCH denominators: not quantified.
* The pinned GLN specification lines, `notes/z132/GLN.md`, and the GLN interpretation (Assessment).
* TRANSFER §10 itself. I read it for consistency only; it is unreviewed here.
* The later TWODIC commit `99c2011a8` (its §10 "frozen perturbative seeds"), which is outside this pin.
