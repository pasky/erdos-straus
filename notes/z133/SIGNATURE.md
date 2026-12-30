# SIGNATURE — what has to survive cancellation to decode an integral term

## §0

Result: An auxiliary dyadic twist removes both the extra (H2) and the nonzero-L-anchor alternatives in the z59 fixed-level Waldspurger test on squarefree units; in particular a root number of −1 really does annihilate that whole local square class.

Label: PROVED rel. Waldspurger (1981) §§I.1–4 (including the Shimura and Flicker propositions), classical theta transformation, good Hecke formula, newform twists, Deligne and the root-number formula in [WALDS](../../Z59_WALDS.md) §2. No GLN or GRH input.

Scope: A necessary restriction on this source of signed terms. No prime-twist nonvanishing theorem, coefficient sign assertion, or payment at every prescribed prime. No priority claim.

Review: none.

Triage: BARRIER-SCOPED (merge with WALDS).

STATUS delta: none.

## 1. Before using a central value

Fix a prime `p≡1 (8)`. As in [GEOM_LATTICE](../z84/GEOM_LATTICE.md) §§2–4 a suitable term can supply positive `e,b,A` with

    A | p+4eb²,      A≡−1 mod 4eb.                                   (1)

Put `f=(A+1)/(4eb)`, `k=(p+4eb²)/A`, `d=fk−b`, `x=ebd=(p+k)/4`. Thus d is positive and `(x,p·ebf,p·edf)` pays Type II since `k f=b+d`. This is a direct output; no incoming debt or retained slot. In the lift notation of [KIT](../z132/KIT.md) §1, if `k<p` take `G=e, u=b, T₀=p`; indeed `k|p+4eb²`, the gcd in KIT is b, credit eb, debt one. The decoder does not require the old small-height coincidence of [HINGE](../z132/HINGE.md) §6. The open part is **making such a term survive**. A nonzero unmarked representation number or period is not a solution. In particular removing (H2) below changes only the test on the source, not this arithmetic condition.

| Screen | Use |
|---|---|
| F1 odd squares | (1) would force `(−e/A)=+1` by `−4eb²≡p mod A` at a unit square; `A≡−1 mod 4e` gives −1 by reciprocity. A square root of p is automatically a unit mod A in (1). For `p=m²+j` no such blanket vanishing is used. |
| F2 numerator eight | No even normalized level `e·gcd(b,d)²` is forced. The 4 decoder does not give 8 at 241 or 131 (the latter outside the prime class). |
| F3 composite | Only a strict-shape test. A nonzero automorphic coefficient by itself is not a claim about 105 or 4545. |
| F4 restricted | (1) allows full Type II, not just ★ (miss at 409), `b=1` (miss at 2521) or `II₁` (miss at 3361). No isolated level or sign is claimed to work. |

## 2. Remove the dyadic exception on squarefree units

Use [WALDS](../../Z59_WALDS.md) §§2–3, with odd `k=2h+1≥3`, weight `κ=k/2`, level N divisible by four, even nebentypus ψ (not necessarily quadratic). In this section k denotes a weight parameter, not (1)'s shift. Work in a fixed good-Hecke eigenspace V with Shimura newform φ of weight `2h`, character `ψ²`. At weight `3/2` take only the orthogonal complement of the unary theta space. Let `ψ₀=ψ·χ_{−4}^h`, `G=φ⊗ψ₀⁻¹` (primitive newform convention). Its central character is trivial. On any one class C of positive squarefree units t locally equal up to unit squares at all primes dividing N, there are a single linear functional K on V and a function B on C such that

    a_t(F) = K(F) t^((κ−1)/2) B(t),       F∈V,
    |B(t)|² = |L(1/2,G⊗χ_t)|.                                        (2)

Here L has Waldspurger's fixed archimedean normalization ([primary PDF](https://mate.dm.uba.ar/~nsirolli/files/waldspurger.pdf), pp. 376–379; compare the [z59 source log](../../data/z59/walds/lit_verify.md)); no factor of the conductor is included. K could be zero. Thus the restrictions form at most one line, and **if the line is nonzero** its nonzero locations are exactly the nonvanishings on the right. No assertion identifying the signs from central values.

**Proof.** Choose `Q=2^r` with `r≥5` and `r−1>v₂(N)`. Take an even primitive character η of conductor Q sending 5 to a primitive root of unity of order `2^(r−2)`; its square has conductor `2^(r−1)`. Twist **the half-integral form**:

    F′(z) = Σ_n η(n) a_n(F) exp(2πinz).

This is cuspidal of character `ψ η²` at level `NQ²`. Indeed write the twist as the sum of translates by `a/Q` with weights `conj η(a)` divided by the Gauss sum of `conj η`. For `γ=[u,v;c,d]∈Γ₀(NQ²)` move the translate past γ, obtaining a new translate by `a′/Q` on the right with `a′≡a d² mod Q`. The new integral matrix on the left has bottom row `(c,d−ca′/Q)`. Its lower-right entry agrees with d modulo N, 8 and all odd primes dividing c. Thus the theta multiplier has unchanged scalar by quadratic reciprocity (take `c>0` by changing lift; translations are immediate), and the linear factor at the translated argument is `cz+d`. Reindexing gives `η²(d)`. Rational translation preserves exponential decay at rational cusps after changing cusp chart, since in these charts the conjugated map fixing infinity is upper triangular.

At almost all odd primes ℓ the good `T(ℓ²)` eigenvalue becomes `η(ℓ)² a_ℓ(φ)` by the three-term Hecke formula. In weight `3/2` the twist still has no unary component: at sufficiently good primes the unary eigenvalues have absolute value `ℓ+1` (apply the formula to `Σ ξ(m)m q^{s m²}`), whereas these have absolute value at most `2√ℓ`. Use the Hecke-stable decomposition as in [TERNARY](../../Z58_TERNARY.md) §3. Hence the new Shimura form is `φ′=φ⊗η²`. If every F′ is zero, (2) is trivial with K zero. Otherwise the new space satisfies (H1) by Waldspurger's Prop. 2 (Flicker). Now `ψ′₀=ψ₀ η²` has conductor divisible by 16, so **(H2)(b) holds regardless of the initial local type at 2**. The compensating twist is exact:

    φ′ ⊗ (ψ′₀)⁻¹ = G.

Apply Waldspurger Thm 1 to the new space. The same function `A(t)` occurs throughout it and `A(t)²=L(1/2,G⊗χ_t) ε(1/2,(ψ′₀)⁻¹χ_t)`, the latter Dirichlet epsilon of absolute value one. At level primes the local factors are constant on C by unit-square invariance; no new level prime was introduced. Away from the level the factors are one for squarefree t, by pp. 377–379 (the newform level divides the level of any nonempty summand there). Thus a single scalar per F′ suffices after removing `A(t)t^((κ−1)/2)`. Take `B(t)=A(t)/η(t)`; the scalar is linear in F by evaluating at any t with `B(t)≠0`, and take K zero if no such t exists. ∎

**Consequence at the prescribed p.** Every t in the local class of 1 is `1 mod 8` and a unit square at the primes of the conductor of G. So `χ_t(−cond G)=1` and the sign of G is unchanged by twisting by `χ_t` (WALDS §2 (IK)). If the base sign is −1, (2) kills the entire class, with **no** additional (W-loc) assumption. If the class contributes but the coefficient at 1 vanishes, then the base central zero has even order at least two. This sharpens the qualifications in WALDS W1′, W3, W4 and [SIGNED](../../Z60_SIGNED.md) §5 for these unit classes. It does not upgrade W5 to validity or imply anything at p from the average over other twists. In particular a prime-dependent change of bad-prime set could move p outside the class; it would still require an independent source of (1). The auxiliary twist above does not change the odd support at all.
