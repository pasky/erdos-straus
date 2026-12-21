## §0
Result: No implication from a standard open conjecture to ES or ES for all large primes was found (§11); finite-order Darmon, mixed higher-weight genus, inverse-carry and marginal divisor tests have scoped limitations.   Label: PROVED (relative to the inputs specified in §§2–4,7–10); PROVED rel. Bombieri–Pila / CONDITIONAL on class-group 2-torsion (§12); EVIDENCE (§§5,10); Assessment (§§1,6,10–12)
Scope: §9 concerns only a fixed number of initial forced windows. §8 uses finite sets of places and allows three moving poles. §7 resolves the mixed higher-weight **genus** cone question of `Z60_SIGNED.md` §4.1, not the pure cusp case. The carry obstruction concerns sparse *termwise* support only, for degree `o(p^{1/4}/log p)` polynomials on fixed cells (including quadratic signs), not global cancellation, arbitrary high multiplicities or ES itself. No implication from a standard open conjecture obtained.
Review: Cross-model internal hostile Opus, `CAT4.review` R4 on §§1–6 at `80dc6fb40` ACCEPT-WITH-FIXES (scope and attribution addressed); R6 on §7 at `7a65e8ead` ACCEPT; R7 on §8 at `4f7d9d2eb` and §9 at `1724acba5` ACCEPT-WITH-SCOPE (clarifications applied; inherited sieve inputs not re-audited); R8 on §§10–11 at `2f33de859` ACCEPT-WITH-FIXES (R9 ACCEPT at `1290db01a`); §12 pending.
Triage: BARRIER-SCOPED
STATUS delta: none

# Can nonvanishing force a positive solution?

## 1. Targets and falsifiers

For odd prime `p`, the raw target is `4xyz=p(xy+xz+yz)` in positive integers. A sufficient condition is

    T:  p=4abc−t,    t | a+b,    a,b,c,t > 0.

Indeed the denominators are `abc, pbc(a+b)/t, pac(a+b)/t`. This is Type II (the letter `c` here is ET's `d`); `c=1` is `II₁`. For `1≤r<p` write `s` for the inverse in `[1,p−1]`, and `λ=(rs−1)/p`. The trial

    H:  λ>0, 4 | λ, λ | r+1

implies `λ | s+1`; putting `a=(r+1)/λ, b=(s+1)/λ` gives `p=λab−a−b`, hence T with `c=λ/4, t=a+b`. **PROVED**, directly; H is exactly the *interior* (★) of `Z60_DYNAMICS.md` Lemma 1, not a way around B2. The stage-1 slate was frozen in the lane control file before reading prior campaign work. The initial arithmetic question: can a standard nonvanishing statement force H, or at least T, by cancellation of the other terms?

| Screen | Outcome (Assessment unless cited) |
|---|---|
| F1 odd `m²` | Full ES may hold by scaling; Type I/II with the required coprimalities cannot. H has only Jacobi `−1` labels at `n≡1 (4)` (`Z60_DYNAMICS.md` Lemma 2). The *imprimitive* character and first-moment sums in §2 survive prime-square lifts; this is not the Jacobi character of the square. |
| F2 numerator 8 | `8/131,8/241` genuinely fail (`FRONTIER.md` §4.2). At 241 even the quadratic carry test fires while `8 ∣ λ` gives no H analogue (§5). At 131 that moment is zero by odd parity, not a test of the conjecture. Mere nonvanishing does not supply a 4-specific step. |
| F3 composites | The prime-field steps use primality. The H implication itself also works on unit labels at composites and cannot give a hit at the 285 (★) zeros. In particular `N_II(4545)=0` (`Z58_STRUCT2.md` §4), so no T; ES holds by the scaled triple `(1515,9090,9090)`. |
| F4 restricted primes | All 14 (★) zeros have **nonzero** quadratic carry moment AND nonzero nonsquare-half sum (§5); `3361` has H but misses `II₁ ∪ I_q` (`notes/z84/GEOM_LATTICE.md` §12). These disprove threshold-free localizations to the indicated lines, not eventual claims. |

## 2. Which moment? (PROVED)

The Fermat-quotient congruence and the Ankeny–Artin–Chowla criterion (1952) are classical; they are re-derived here to fix signs in the inverse-carry formulation. Write `q_p(r)=(r^{p−1}−1)/p mod p`, `χ=(·/p)`, `p≥5`, and `S_j=Σ_{r=1}^{p−1}r^j λ(r) mod p`. For even `2≤j≤p−3`,

    S_j = B_j/j + B_{p−1−j}/(p−1−j)  in F_p.                   (1)

Here `B_j` are Bernoulli numbers. Indeed `q_p(r)+q_p(s)=q_p(1+pλ)=−λ` modulo p. Inverting permutes the labels. For even `k` in this range, Faulhaber's formula gives `Σ r^k q_p(r) ≡ B_{k+p−1}−B_k ≡ −B_k/k` by the classical Kummer congruence. In the first step use `Σ r^d≡p B_d mod p²` at `d=k,k+p−1`: the `p²` term contains `B_{d−1}` and all later terms have valuation at least 2 by von Staudt–Clausen (`p∤d+1`). The constant transform is `S_0=−2W_p`, `W_p=((p−1)!+1)/p mod p`, by summing Fermat quotients multiplicatively and using Wilson. Thus at `p≡1 (4)`, `h=(p−1)/2`,

    S_χ := Σ χ(r)λ(r) = −4B_h,       Σ_{χ(r)=−1} λ(r) = 2B_h−W_p.  (2)

For `p≡3 (4)`, on the other hand, `λ(p−r)=p−r−s+λ(r)` gives `S_χ≡Σχ(r)r≡0` for `p>3` by odd parity and the power sum. This is not the vanishing Dedekind-sum twist of `data/z113/board/memo.md`. In particular knowing just `S_χ≠0` does not algebraically remove the Wilson term from the second formula.

**Link to the standard conjecture (PROVED relative to the real quadratic class number formula and Minkowski's bound).** The prime Ankeny–Artin–Chowla conjecture asks `p∤v` for `p≡1 (4)` prime and `ε=(u+v√p)/2>1` a fundamental unit of `Q(√p)`. For clarity, the equivalence to `S_χ≠0` can be seen as follows. With `ζ=exp(2πi/p)`, `π=ζ−1` and real quadratic class number `H_K`, the ordinary class number formula in cyclotomic units gives

    ∏_{a=1}^{p−1} (1−ζ^a)^{χ(a)} = ε^{−2H_K}.

The product is positive by conjugate pairing. Work modulo `π^{h+1}`; constants reduce modulo p since `v_π(p)=2h`. Divide the left side by `∏ a^{χ(a)}` and take the **truncated formal** logarithm of its constant-1 part (not the full p-adic log of ζ). With `T=log(1+π)` truncated at degree h this is

    Σ_a χ(a) [(a−1)T/2 + Σ_{j=2}^h B_j (a^j−1) T^j/(j j!)]
      = −B_h T^h/(h h!).

Indeed use `log((exp(aT)−1)/(aT))−log((exp T−1)/T)`; denominators through the needed order are p-units, and `χ(a)=a^h mod p`. On the right `u` is a p-unit by the norm and `v_π(√p)=h`, so the nonconstant term survives precisely when `p∤H_K v`. Minkowski gives `H_K≤Σ_{n≤√p/2}τ(n)<p` (the number of ideals of norm n is at most `τ(n)`), proving the equivalence. **Assessment:** this is a classical independently posed conjecture, not a certified premise here. A naive probability `1/p` heuristic even suggests failures; no current literature-status claim or numerical verification bound is needed.

**Square check (PROVED).** For `n=p^e, e≥1`, put `L_n(r)=λ_n(r)−(r+s)/2` on units using the analogous representatives. For each fixed r,

    Σ_{r' mod pn lifting r} L_{pn}(r') ≡ L_n(r) mod n.           (3)

Write `r'=r+in, s'=s+j_i n` with digits `0≤i,j_i<p`. The `j_i` permute the digits and equal `−sλ_n−s²i mod p`. In summing `(λ_n+i s+j_i r+n i j_i)/p`, the last term contributes zero modulo n because `Σ i j_i=0 mod p` for `p≥5`. Subtracting the half-sum of representatives yields (3). For any even weight lifted from mod p the half-sums disappear after pairing `r, n−r` modulo p. Thus the raw first moments against **every** such weight agree modulo p on all these towers, including squares. This does not identify a primitive quadratic character on the square, nor exclude prime-only information.

## 3. Inverse-carry concentration (PROVED relative to Weil's Kloosterman bound)

**Theorem.** For every nonzero `P(X,Z)∈F_p[X,Z]` of total degree `1≤D<p`, the number N of unit labels with `P(r,λ(r))=0` satisfies

    N ≪ p^{5/6}D^{2/3} + D p^{3/4} log p.                       (4)

No priority claim: the literature on algebraic relations in Fermat quotients was not checked. The coefficients may depend arbitrarily on p. In particular there are `o(p)` zeros for `D=o(p^{1/4}/log p)`. No dimension or multiplicity hypothesis on ES is used in (4).

**Proof.** Remove all vertical factors over the algebraic closure, costing at most D labels. If only a constant remains we are done. Denote the remaining zero set on the graph by E. Take `1≤a,b≤A=⌊(p/D)^{1/3}⌋`, cancel their gcd and again write `a,b` for the reduced pair, `M=max(a,b)`. For `r'≡a r/b` and inverse `s'` we have

    r'=(ar+up)/b,    s'=(bs+vp)/a,     −a<u<b,   −b<v<a,
    λ(r') ≡ λ(r)+(v/b)r+(u/a)r^{-1} mod p.                     (5)

Fix the two integers `u,v`. For `r,r'∈E`, the point `(r,λ(r))` lies on both

    P(X,Z)=0,   X^D P(aX/b, Z+vX/b+u/(aX))=0.

The second degree is at most `2D`. By plane Bézout there are `≤2D²` points unless there is a common component. Such a component is nonvertical, so over an algebraic closure of `F_p(X)` a root of `P(aX/b,·)` differs from a root of `P(X,·)` by `vX/b+u/(aX)`. There are at most `D²` differences. Distinct cells have distinct shifts (`2A<p`, or absorb small p). Thus **at most `D²` cells are exceptional**, not `O(M²)`.

For one such cell the conditions on `r,s` separately restrict them to progressions, of steps b and a respectively, each of cardinality `≤p/M+1`. For example `ar+up` is a multiple of b in `(0,bp)` and `0<r<p`, giving this bound by coprimality. On their product `rs≡1 (p)` has

    O(p/M² + √p log² p)

points: complete the two progressions by additive Fourier inversion, using normalized Fourier `ℓ¹` norm `O(log p)` for each and Weil for all nonconstant frequencies. Counting the nonexceptional cells by Bézout and using also the trivial p for the whole intersection gives

    #{r∈E : ar/b∈E} ≪ M²D² + p min(1,D²/M²) + D²√p log² p.

Cauchy applied to `Σ_{a≤A}1_E(a x)` on `F_p^×` bounds `|E|²/p` by the mean of these intersections over the **original** pairs. Each reduced maximum M has at most `2M⌊A/M⌋` original pairs, so the mean of `min(1,D²/M²)` is `O(D/A)`. Now `|E|²/p ≪ A²D²+pD/A+D²√p log²p`, as required. ∎

## 4. What this excludes (PROVED relative to §3, twisted Kloosterman bounds and ET Prop. 1.7)

Consider a mod-p summand on the unit labels, piecewise polynomial in `r,s,λ`, with a different polynomial allowed for each quadratic sign and each cell defined by fixed residue classes of `r,s` and fixed real subintervals of `r/p,s/p`. Require finitely many fixed cuts independent of p (rational endpoints, discard equalities to interior endpoints, impossible for large p). Degrees may vary as `o(p^{1/4}/log p)`. This includes fixed-modulus tests on λ, since `pλ=rs−1`. It also permits polynomials in the corresponding data for finitely many fixed nonzero rational dilations of r or s, by refining the partition: (5) determines `u,v` by fixed inequalities and residues; inversion interchanges the coordinates and negation has `λ(−r)=p−r−s+λ(r)`. Thus regrouping by fixed inversion/sign symmetries is allowed.

Every resulting positive-width rectangle with fixed residues and either sign has `≫p` labels for large p. Indeed the main term is half the product of the progression lengths divided by p, with error `O(√p log² p)` by the same completion as §3 using also the quadratic-twisted Kloosterman bound (including Gauss sums on the axes). On the cell substitute `s=X^{-1}` and clear negative powers, at most doubling the degree. By (4) either this polynomial is identically zero or the summand is nonzero on all but `o(p)` labels there. Thus a nonzero summand has support `≫p` (meaning the function is not identically zero, **not** assuming a nonzero value on every cell).

This rules out a termwise localization `Σ_r w_p(r)` with nonzero sum and support confined even to labels of **all positive ES solutions** obtained by taking a divisor of a denominator, reducing mod p and allowing a fixed finite set of nonzero rational rescalings, signs and inversions (units only). Indeed the number of ordered solutions is `≤p^{3/5+o(1)}` by Elsholtz–Tao Prop. 1.7, and all denominators have polynomial size by bounding successive sorted reciprocals, hence `p^{o(1)}` divisors. H labels themselves are sparse by the injection into ordered (★) triples; alternatively every H label is `r=4ca−1` with `p=(4ca−1)b−a` and the two p-divisible denominators `pbc,pac`, so r is a fixed affine function of a divisor of a denominator. The cardinality argument applies equally to those affine images or **any** family of `o(p)` labels. More generally, if nonzero summands each certify one solution, for primes where the sum is nonzero some one solution has `≥p^{2/5−o(1)}` labels, and `≥p^{1−o(1)}` at almost all primes by the ET mean bound (`CONDITIONAL_ES.md` §2). This last implication uses B3, whereas (4) forces a large support without positing a main term.

**Limit.** A signed identity whose off-target summands cancel only globally need not have sparse termwise support. Nor are high-degree interpolation, equality selectors (e.g. testing a polynomial for *zero*), growing partitions, or a many-to-one decoding of a dense support excluded. Equation (1) is a source of nonvanishing tests, not a theorem that their summands localize.

## 5. Replay (EVIDENCE — exact one-engine checks)

`data/z117/cat4/carry.txt` gives H, the `8 | λ` analogue, `S_χ`, the nonsquare-half moment and Wilson quotient mod p. The C engine checks primality, each inverse and the constant-transform identity independently via the factorial. It uses `<50 MB` of tables on the listed inputs. The 14 primes come from `data/z58/screens/star_prime_zeros.txt`; the separate rows 131, 241, 3361 are not asserted to be (★) zeros. At 241 one finds `H=0,S_χ=48`; at 3361 `H=2,S_χ=2160`. Opus review replayed the C engine, independently checked selected moments and tested (1) at primes below 200 and (3) on small towers, not a second full-range engine.

```sh
# Use an existing scratch directory in TMPDIR; run in a subshell.
set -euo pipefail
ulimit -v 600000
cc -std=gnu11 -O3 -Wall -Wextra -Werror scripts/z117_cat4_carry.c -o "$TMPDIR/carry"
timeout 60 "$TMPDIR/carry" <data/z58/screens/star_prime_zeros.txt | diff -u data/z117/cat4/carry.txt -
```

## 6. Round 1 slate and screening (Assessment except cited results)

Each entry is a proposed route, not a purported logical separation. The exact hit tests T, H are in §1. The conjecture names identify the forms actually tested, not a claim about their current verification status (offline lane).

* **W1. Integral local-global.** Seek an integral point of the smooth locus `X: kxyz=p(xy+xz+yz)` (axes retained, origin removed), in the positive real component, from a positive finite-descent Brauer–Manin packet on the cover `a+b+c=(k/p)abc` via `(ab,bc,ca)`. There is no identified standard conjecture asserting this sufficiency. `BRAUER_TWISTS.md` §§0–2 already computes the geometric cover, full Brauer quotient and positive nonemptiness including both F2 controls; no new result claimed. Strong approximation in this component would ask for far more than finite positive fibres permit.
* **W2. Lehmer.** `τ(n)≠0` at all positive n for Δ. Try realizing `τ(p)` by a signed shell of det-`p` Hecke matrices, reducing by Manin relations to `[[4ca−1,a],[1,b]]` (so `p=4abc−a−b`), or extracting ES from a high-multiplicity theta shell. The missing identity is the entire support step: (★) fails F4, a fixed-level integral-weight support implication at all odd squares faces `Z58_AUTOMORPH.md` Thm A, and prime-only signed cancellation receives no localization from Lehmer. Power-size shells with small fibres hit B3. Polynomial ET-coordinate rigidity for irreducible leading forms is already in `NORMFORM_CUBIC.md` §§1–3; rational menus with independent additive axes in `notes/z108/ADD.md` §7. No new claim on these decoders here.
* **W3. Littlewood.** `liminf n‖nα‖‖nβ‖=0` for all real pairs. At `α=√p, β=√(p+1)` this gives nearest numerators `u,v` with `|(u²−pn²)(v²−(p+1)n²)|=o_p(n)` along a subsequence. Conjugate `[[0,p],[1,0]]` by a unimodular basis with first column `(u,n)/gcd(u,n)`, so the lower left entry is the first Pell norm divided by the squared gcd. Seek a reversed-orientation `[[2a,h],[k,2b]]` of determinant p with `a,b,hk>0, hk | a+b`. This would give T with `c=1`. Missing: descent from unbounded approximants to a bounded integral target (B-fin), not just small relative norms. F1 gives trivial approximation with rational α; CF norms are not Jacobi forcings (`JOINT_BUDGET.md` Prop. 4.2); F4 rules out this particular target at 3361.
* **W4. Three different quantifiers.** (i) Chowla's least-prime conjecture `P(h,m)≪_ε m^{1+ε}` for all reduced classes: take `q≡−p mod 4a` prime, `ab=(p+q)/4`. This does not impose `q | p+4a²`, precisely `q | a+b` (B2). Erdős–Szemerédi `|A+A|+|AA|≫_ε |A|^{2−ε}` for finite integer sets gives cardinalities, not a specified incidence; deterministic class covering by small factors is also subject to B4. (ii) Artin: every fixed nonsquare `g≠−1` is primitive at infinitely many primes. For `g=p` and **if** `q≡3 (4)` this gives roots of `−p mod q`. But not a divisor of `(p+q)/4` congruent to `±√(−p)/2` modulo q, as needed for T with `c=1`; neither a size bound nor the progression is in bare Artin, which also overlaps the Hooley/GRH route. Both (i) and (ii) target `II₁` and meet F4. (iii) Liouville Chowla: `Σ_{n≤X}∏_i λ_L(n+h_i)=o(X)` for fixed distinct integer shifts. Seeking a parity split `n=a+b, n+p=4abc` from shifts `0,p` fails already because `n≤(p+4)/3` by `ab≥n−1`. The fixed-shift asymptotic does not reach that range (B6), much less impose those factors.
* **W5. Furstenberg.** Every nonatomic ergodic ×2,×3 invariant probability on the circle is Haar. Test H on `r∈⟨2,3⟩ mod p` by taking limits along putative bad primes. At `p≡1 (24)` **every** such r has `χ=+1` and H requires `−1` (`Z60_DYNAMICS.md` Lemma 2). A nonsquare translate avoids that error, not the atomic-limit issue or the height-dependent target (B2–B3; same note §§3–5).
* **W7. Hyperbolic and Markoff.** McMullen arithmetic chaos (absolute bound on partial quotients giving infinitely many distinct periodic geodesics in every real quadratic field): in `Q(√p)` use a period matrix M, trace h and `h²−4det M=pf²`. Then `(2M−hI)/f` has determinant `−p`. To use W3 one needs divisibility through the conductor f, and a reversal giving the exact entry constraint. Arbitrarily many words do not imply this; F4 again. For the Markoff strong-approximation question (Vieta moves, permutations and sign changes in pairs transitive on nonzero solutions of `X²+Y²+Z²=3XYZ mod p`), seek a Fricke word lift forcing H. Even granting transitivity there is no control of a bounded positive lift or its middle quotient λ. No reliance on this being open: the large-prime transitivity result of W. Chen was flagged in review and not independently checked here.

**W6.** The AAC first moment is pointwise and does use a nontrivial quadratic character. It passes neither the H-support test on known primes nor the stronger termwise localization requirement of §4. No argument forcing a *global* cancellation onto T is known here. In particular this is not evidence that the conjecture logically fails to imply ES.

## 7. Round 2(a): the mixed higher-weight Euler cone

**Question.** `Z60_SIGNED.md` §4.1 left open whether the mixed quadratic-character **genus** escape at weight `≥5/2` could be positive at all large Mordell-class primes with `g(m²)≤0` at odd squares. Its rank-five example works on `17 mod 24`, *outside* those classes. One could hope for a genus term covering all hard primes, leaving a cusp error for a named analytic conjecture to bound. The answer for the genus escape is **no**, even for a fixed finite menu. The distinction is between positivity on some primes and positivity on all sufficiently large primes, not a correction of the example.

**Theorem (PROVED relative to Siegel's genus formula, Dirichlet and, for the cusp-anchor statement only, the Shimura, Deligne, Rankin–Selberg and Waldspurger inputs of `Z60_SIGNED.md` §§2–4).** Let `k=2h+1`, `h≥2`, and `κ=k/2`. Use the theta class of §4.1 there: real linear combinations of positive integral rank-k lattice theta series plus real holomorphic cusp forms of weight κ, allowing a finite mixture of quadratic nebentypus at a common level. Write `g=E+f` for the genus and cusp parts and `e_ψ=E_ψ(1)` grouped by character. Assume `g(m²)≤0` for all sufficiently large odd m. Then:

1. On a prime progression `p≡1 mod M`, `840 | M`, **every** such genus part with `e≠0` satisfies `E(p)<0`. M can depend only on a fixed finite set of bad primes, not on the rank, coefficients, or lattices with those bad primes. There is an exact positive-mixture formula below.
2. On a further reduced prime progression, `g(p)<0` for all sufficiently large p if `e≠0`. Any fixed finite menu with nonzero e per member fails simultaneously there. The threshold may depend on the menu.
3. If `e=0`, the genus part vanishes throughout the local unit-square class, and every good Hecke component of the cusp part has zero anchor at 1 (grouped by newform and ψ). On squarefree indices in that class, only components with zero *base* twisted central value can contribute, in the precise sense of `Z60_SIGNED.md` S3. There is no assertion of a sign change for such a cusp sum at prime indices.

**Proof of 1–2.** Fix a finite bad set S containing `2,3,5,7` and all level and determinant primes. Put `Q=8∏_{ℓ∈S,ℓ odd}ℓ`. Group the lattices by good local determinant sign, the character `ε_ψ(ℓ)=ψ(ℓ)(−1/ℓ)^h` in the theta convention of S3. These are distinct real characters on `(ℤ/Q)^×` after identifying restrictions to common units. Unramified unit densities are `1+ε_ψ(ℓ)(n/ℓ)ℓ^{−h}`. This follows by the finite-field count for a nonsingular odd-dimensional quadratic form and smooth lifting. At valuation one the density is `1−ℓ^{−2h}` (only nonzero isotropic vectors lift); at `n=ℓ²` add `ℓ^{1−2h}` times the unit density at 1 from vectors divisible by ℓ. At the bad primes a local unit square has the same density as 1 by scaling. Thus on that class Siegel's formula gives

    E(n)/n^{κ−1} = Σ_ψ e_ψ V_ψ(n),

where V is the product over good primes of density ratios to the unit 1. This holds termwise even if a bad density vanishes; no division by a zero genus coefficient is needed. The good products converge absolutely since `h≥2`.

For **each** reduced class c mod Q pick one good prime `q_c≡c (Q)`. For any subset T of these classes let `m_T=∏_{c∈T}q_c`. Up to a common positive scalar independent of ψ, the vectors `V(m_T²)` are

    v_T(ψ) = ∏_{c∈T}(1−ρ_c ε_ψ(c)),    ρ_c=q_c^{−h}/(1+q_c^{1−2h}).

We have `e·v_T≤0` even if `m_T` is below the sign threshold: use `m=m_T l` for a fresh prime l tending to infinity. Its extra density ratio tends to 1 and the cusp contribution divided by `n^{κ−1}` tends to 0. Indeed `f(n)≪_f n^{κ/2}` by boundedness of `y^{κ/2}|f(z)|` and Fourier extraction at `y=1/n`, and `κ>2`. If `e≠0` some inequality is strict: the empty and singleton vectors span, since the distinct characters are linearly independent on the class group of residues.

Choose `Y>12(max_c q_c)²` and `M=Q∏_{ℓ≤Y,ℓ∉S}ℓ`. For `p≡1 mod M`, its own factor is `1−p^{−h}` for all ψ. Other factors equal 1 except at good inert primes `(p/ℓ)=−1`; there they are

    (1−ε_ψ(ℓ)ℓ^{−h})/(1+ε_ψ(ℓ)ℓ^{−h}).

Combining these separately in each class c, up to a common positive scalar the prime vector is exactly

    v_p(ψ)=∏_c(1−z_c ε_ψ(c)),
    z_c=tanh( Σ_{ℓ≡c (Q), (p/ℓ)=−1} 2 atanh(ℓ^{−h}) ).

Indeed `exp(−ε w)=cosh(w)(1−ε tanh(w))` for `ε=±1`. Every class contains inert primes by Dirichlet on `pQ` and reciprocity (`p≡1 mod4`). And, taking Y integral,

    0 < z_c ≤ 3 Σ_{n>Y} n^{−h} ≤ 3Y^{1−h}/(h−1) < ρ_c/2.

This last bound is uniform for `h≥2`, since `ρ_c≥q_c^{−h}/2`. Choose T by independently including c with probability `z_c/ρ_c`. Then **`v_p=𝔼 v_T` exactly**, with positive weight for every T. This proves part 1 by the strict inequality for at least one subset. For part 2 prescribe one additional fixed prime `ℓ_c>Y` per class to be inert by CRT. For each fixed h all the inclusion probabilities now stay bounded away from 0 and 1. The suppressed common factor `(1−p^{−h})∏cosh(w_c)` is bounded below. Hence `E(p)≤−δ_g p^{κ−1}` for some `δ_g>0` and the cusp estimate proves part 2. Use the same S and extra inert primes for a finite menu.

**Proof of 3.** Genus vanishing follows from the same density formula. Use the good Hecke decomposition of S3, grouping real anchors `c_{φψ}` by weight-`2h` trivial-character newform φ and ψ. For m equal to 1 or a fixed good prime, set `A_{φψ}(1)=1`, `A_{φψ}(m)=a_m(φ)−ε_ψ(m)m^{h−1}` in the prime case. Take a new good prime l tending to infinity in the square inequality at `(ml)²`. The Shimura recurrence, divided by `l^{h−1/2}`, gives

    G(l)=Σ_φ C_φ(m) a_l(φ)/l^{h−1/2} ≤ O_m(l^{−1/2}),
    C_φ(m)=Σ_ψ c_{φψ} A_{φψ}(m).

The sign argument of `Z60_SIGNED.md` §2 Step 4 applies: with weights `log(l)/l^s`, `s→1+`, the sum of the positive part is bounded by the displayed inequality, the signed sum is bounded by (RS*), so the second moment stays bounded by Deligne. By (RS*) its pole coefficient is `Σ_φ C_φ(m)²`, necessarily zero. First use m=1, then each good prime m: this gives `Σ_ψ c_{φψ} ε_ψ(m)=0` for every φ. Dirichlet and character independence force each anchor zero, including if one ε is trivial. The same Waldspurger square-class comparison as S3 now gives `g_{φψ}(t)² L(1/2,φ⊗ε_ψ)=0` for squarefree t in the local unit-square class. ∎

**Scope and screens.** F1 is the input, not a claim that full ES fails on squares. This sign obstruction also holds for the numerator-8, composite and restricted families whenever the same square test is imposed; it forces no hits at F2–F4. It does not cover integral weights, non-genus Eisenstein series, levels with unrestricted bad-prime sets, or a cusp component whose size is allowed to grow with p. In particular neither a genus-free signed prime-index cancellation nor the validity of any such proxy is supplied.

## 8. Round 2(d): finite boundary weights, even with a bounded positive real patch

**Question (Assessment).** Could a Campana or Darmon approximation conjecture at *all* finite multiplicities, together with the positive component and finite descent, give an integral point by passage to the limit? On a fixed fibre ordinary strong approximation in the positive component already conflicts with finiteness (`GEOMETRY_ES.md` §3). Integral-point density or an integral Manin asymptotic growing with height is not a suitable input there. A finite-weight approximation result, unlike those inputs, might be true. The following construction shows precisely what can still go wrong. The issue is not merely unbounded **real** coordinates or lack of approximation at p.

Use `k=4` or `8`, p any odd prime, and the smooth locus X of `kxyz=p(xy+xz+yz)` (remove the origin, keep the axes). Compactify by resolving the four nodes of its projective cubic as in `GEOMETRY_ES.md` §2.1–2.2. The boundary consists of the strict transforms of the triangle at infinity, the exceptional curves over its vertices, and the exceptional curve over the origin. Off `2p` use this blow-up model. A strict finite-order Darmon point here means a rational point of X whose intersection multiplicities with **each** boundary component outside `2p` are multiples of `m≥2` (zero allowed). This implies the corresponding Campana lower-multiplicity conditions. At `2,p` we will impose actual integral primitivity instead. We work on `xyz≠0` in the generic fibre, not with the axes deleted from the integral model.

**Theorem (PROVED relative to Chebotarev and the prime number theorem in fixed progressions).** Prescribe any positive real solution and, at any fixed finite set S including `2,p`, any local solutions `(x_l,y_l,z_l)` with nonzero coordinates satisfying

* all three integral, at least one a unit, and `x_l y_l z_l` a local square;
* `x_p` a unit and `χ_p(−x_p)=−1`.

For **every** m and arbitrarily small neighborhoods of those solutions there is a positive rational solution approximating them simultaneously, integral and primitive at every finite prime except three distinct arbitrarily large primes outside S. The three coordinates in lowest terms have denominators **respectively** `B^m,u^m,t^m` for those primes. These are strict Darmon points as above, and when m is even their product is a rational square. In particular for any finite list of orders one can work in the *same* global square twist by choosing a common even multiple. There is no height uniformity in m or S.

**Local preparation.** Write `R=y/z` and `A_l=k x_l−p`. Avoid `A_l=0` by arbitrarily small perturbations if necessary: vary x with y fixed and solve for z, preserving the open local requirements. Then

    y=p x(1+R)/(kx−p),        z=p x(1+R)/(R(kx−p)).             (6)

Since `x_l/R_l` is a square, take `V_l=√(x_l/R_l)` and `U_l=x_l/V_l`. Both are integral and coprime locally. Indeed if `l≠p` and `v_l(x_l)=a>0`, one of y,z is a unit by primitivity, and the other has valuation a by the reciprocal equation. Thus `v_l(R_l)=±a`. For x a unit away from p, y,z have equal valuation since `1/y+1/z` is integral. At p with x a unit that sum has valuation `−1`; unequal valuations would force `{v_p(y),v_p(z)}={0,1}`, impossible by the square condition. Hence U,V are both p-units.

Let `D=∏_{l∈S} l^{v_l(A_l)}`. This is prime to `2p`; each `l|D` has `(-pk/l)=1`. In fact `R_l+1=A_l y_l/(p x_l)` is then divisible by l, and `x_l≡p/k (l)`, so `x_l/R_l≡−p/k` is a square. Here and below `(-pk/l)` at odd primes denotes the Legendre symbol.

**The prime constraint.** Choose a positive integer V arbitrarily close to all `V_l` by CRT, and write `V=V_S V_0` with `V_S` supported on S and `V_0` prime to S. In particular `p∤V`. Take a prime B outside S, very large and congruent to 1 both to the needed local precisions and modulo `V_0²`. Seek

    A=D a,  a prime,     U=(A+pB^m)/(kV),    x=UV/B^m.

Prescribe `A≈A_l` at each l in S to sufficiently high finite precision, and `A≡kV−p mod V_0²`. These are fixed reduced progressions on a: locally divide out the known valuation of D; the other congruence is a unit condition away from S. The precisions are chosen after V, before B, so the conditions imply that U is integral locally and as close as desired to `U_l` (continuity of division at `V_l≠0`). At primes of `V_0` they give `U≡1 mod V_0`. Thus U is a positive integer coprime to V. Impose also

    −p/(kV²) is an m-th power modulo a.                         (7)

We show that this joint requirement has positive prime density, with a prime number theorem, **for fixed congruences and V,m**.

Let `α^m=−p/(kV²)`, `F=ℚ(α)`. The degree is m by Eisenstein at p. The intersection `F∩ℚ^ab` is ℚ for m odd and `ℚ(√(−pk))` for m even. Here is a proof. Over `ℚ^ab`, adjoining α is cyclic of degree d dividing m since all roots of unity are present. Then `α^d∈ℚ^ab`, so the positive real `(m/d)`-th root of `p/(kV²)` also belongs to `ℚ^ab`. If `m/d>2` it generates a real nonnormal extension (Eisenstein at p and nonreal conjugates), impossible. Since `1,α,…,α^{d−1}` are independent over `ℚ^ab`, expanding the power basis of F in blocks of d shows `F∩ℚ^ab=ℚ(α^d)`. For m even the quadratic subfield is present, proving the assertion.

Enlarge the progression modulus to contain `8p` as a divisor. Its Frobenius fixes the indicated quadratic field: by the split primes of D and quadratic reciprocity,

    (−pk/a)=(−pk/A)=(−k/A)(A/p)=−(−x_p/p)=1.                    (8)

Here the middle denominator A uses the Jacobi symbol; `A≡−p mod k` and `A≡k x_p mod p`. In particular p and A have opposite classes modulo 4, and `(−k/A)=−(−1/p)(k/p)` for both k. Thus the progression automorphism on the cyclotomic field extends to an automorphism fixing F pointwise (restriction to the intersection; the cyclotomic extension is Galois). In a finite normal closure its conjugacy class fixes *some* root of the polynomial in (7) and has the prescribed cyclotomic restriction. Chebotarev gives the assertion after excluding the finitely many bad primes.

Choose a in a fixed positive relative interval about `(k x_∞−p)B^m/D`, with relative width as small as needed. This is possible for all sufficiently large allowed B since `x_∞>p/k`; avoid `a=B` and primes of `2pV`. Now x approximates the real target, and `B∤UV` by the displayed formula for U.

**Two more primes and contact orders.** Choose distinct large primes t,u outside S and prime to `B a U V`, both arbitrarily close to 1 at S, with

    V u^m + U t^m ≡ 0 mod a,     R=(U/V)(t/u)^m ≈ R_∞.

Indeed `−U/V≡−pB^m/(kV²) mod a`, so by (7) impose the needed residue on `u/t`, using `t≡1 mod a`. After B,a are fixed these are fixed progressions: choose t arbitrarily large, then u in a suitable positive proportional interval by the prime number theorem in progressions. At S the chosen R approximates `R_l=U_l/V_l`. With `L=(V u^m+U t^m)/A`, equation (6) gives

    (x,y,z)=(UV/B^m, pU L/u^m, pV L/t^m).                       (9)

Here L is integral: the numerator vanishes mod a and the S-adic approximations make y,z integral at S; equivalently the numerator is divisible by D because `U_l+V_l=V_l(R_l+1)` and (6) imply `v_l(U_l+V_l)≥v_l(A_l)` at `l|D`. It is prime to t,u by construction. Thus the three pole orders are exact, and the product in (9) is `(pUV L)²/(But)^m`. Primitivity away from the poles follows since any prime of U or V is prime to A (by the defining equation, `pB` prime to UV), hence to L as U,V are coprime; at other primes x is a unit.

At a pole, say of z, the projective reduction is the vertex Z. In the chart `Z=1` the three vanishing coordinates are `1/z,x/z,y/z`. The first has valuation m and the others have valuation at least m. On blowing up, the point is in the chart where `1/z` generates the exceptional ideal; the strict transform of the triangle is absent in this chart, and contact with the exceptional curve is exactly m. The other poles are identical after permutation. At every remaining good prime the image is integral and avoids the origin. This proves the theorem. ∎

**Why these places matter (PROVED).** Packets exist simultaneously at every finite place: choose x a unit with `kx−p` a unit and `x≠−1`, taking `χ_p(−x)=−1` at p, and use `R=x` in (6). The sign in (8) is also the precise positive Brauer condition in this primitive square twist. Indeed `BRAUER_TWISTS.md` §2 gives the sole generator `β=(−p/k,1−kx/p)` modulo constants on the cover (p/k is not a rational square). It evaluates trivially away from p and infinity: at odd primes of `kx−p` use the split calculation above, at 2 use `1−kx/p≡1 mod4` for k=4 with the other argument an odd unit up to squares, and `1 mod8` for k=8. At p the symbol is `χ_p(−x)` by the odd local formula and at the positive real point it is `−1`. This computation uses nonzero `kx−p`; the local perturbation handles the excluded locus by continuity.

On the other hand, an **integral** positive primitive square-twist point with x a p-unit requires `II₁` for k=4. In fact y,z are p-multiples by the valuation argument. Write `y/p=aC,z/p=bC,(a,b)=1`. Then `(4x−p)/x=(a+b)/(abC)` is in lowest terms on the left, so `x=abC/gcd(C,a+b)`. Consequently `gcd(x,y,z)=C/gcd(C,a+b)`, and primitivity forces `x=ab`, giving `4ab−p | a+b`. At **3361** this is impossible (F4). At **8/131 and 8/241** even the unrestricted positive integral problem fails (F2).

**Scope (Assessment).** There is **no identified standard conjecture** asserting passage from all finite orders to an integral point. This is not a counterexample to a Campana conjecture. Compare also the moving `q^{mM}` repairs of `notes/z77/DISPROOF_KUMMER.md` on the adelic side: that result concerns bounded-exponent descent on coordinate opens, whereas here the approximants themselves are rational and positive. This strengthens a bare one-pole power relaxation (`POWER_LADDER_ES.md` §§2–3) in the approximation direction, using three movable poles instead of one. It is not a one-pole theorem. It also gives Zariski density by real approximation. One can approximate a fixed integral packet on larger and larger finite sets with orders tending to infinity. That is convergence in the product of the local topologies, **not** in the restricted product requiring integrality at every remaining place. Nothing forces the three primes to stay in a fixed finite set. Thus neither existence nor this simultaneous approximation at all finite weights distinguishes the controls; stronger uniform height or fixed-support arguments would be different questions.

## 9. Round 2(b,c): many close divisors and *every* proper quotient

**Attempt (Assessment).** Can a divisor-in-interval principle of Hooley/Ford type supply candidates, with the missing residue recovered by class-group or genus-field tests in smaller quotients? This would require control of *one and the same* divisor. The following separates the two tasks even in actual prime examples. For `p≡1 mod840`, call `k≡3 mod4`, `1≤k≤2p`, **forced** if `(p/k)=−1` (Jacobi), and write `x=(p+k)/4`. Completion of this x to a positive triple requires `−1` among signed divisor ratios of `p x` modulo k, i.e. `a/b` with `ab | p x`. This follows by factoring `(ky−px)(kz−px)=(px)²` and cancelling the common factor in `(ky−px)/(px)`, since `(px,k)=1` here. Write `Δ(x)=max_v #{d | x : v<log d≤v+1}`.

**Theorem (PROVED relative to the sieve and zero-density inputs below).** For every fixed `J≥1` there exist `c=c(J)>0` and infinitely many primes `p≡1 mod840` at which the first J forced k are primes `q_i ≍_J log p`. In each such window, with `G=(ℤ/q_i)^×`, `H=exp(c log p/log log p)`, simultaneously:

* The divisors of `x_i=(p+q_i)/4` generate G. In **every proper quotient** of G the image of `−1` is attained by at least H distinct actual divisors of `x_i` in a single log interval of length `1/H` (the interval and divisors may depend on the quotient). In particular `Δ(x_i)≥H`, on the maximal order scale for its logarithm by the divisor bound.
* Even signed divisor ratios of `p x_i` miss `−1` in G. None of these windows completes to ES.

This is not a failure of ES or an assertion about earlier *unforced* offsets. The advance over `notes/z84/BUDGET_MULTI.md` Thm A is the simultaneous proper-quotient and very short interval property on primes at logarithmic offsets. The rough-tail switch is from that note, not new. `notes/z90/BRIDGE.md` §18 treats proper CRT projections at integer inputs, a different test. `notes/z116/REMDESC.md` §§21–22 has much longer forced menus but not the present divisor claim.

**Residue design.** Use a large Q. Choose J distinct primes `Q/2<q_i≤Q`, `3 mod8` and `1 mod l` at every odd prime `l≤2J+7` (fixed-AP PNT). Fix one `q=q_i` and put `d=(q−1)/2`, odd. For each distinct prime `r|d` plant two primes with residues `−ζ_r,−ζ_r^{-1}` modulo q, where `ζ_r` has order r. Their signed products are in

    S_q={∏_{r|d, r prime} (−ζ_r)^{b_r} : |b_r|≤2},     |S_q|≤5^{ω(d)}=q^{o(1)}.

They cannot give `−1`: projecting onto the odd part forces `r|b_r` for every r and thus all digits zero. Also choose the ζ's so `−4,−1/4` are absent. Indeed the order of 4 tends to infinity since `q | 4^{ord_q(4)}−1`. If that order is not squarefree, its odd component already cannot occur. Otherwise it has a prime factor `r≥7` for large q; in the order-r component of 4, avoid the four possible nonzero digits `±1,±2` by choosing among the `r−1` generators (the same exclusions work for the inverse). Here the component means the r-primary projection in the cyclic group, even when `r²|d`.

Every proper quotient has nontrivial kernel. If it contains `−1`, use the divisor 1; otherwise it contains the order-r subgroup for some odd r, so the corresponding single planted prime gives the desired image. Add `⌊Q/log Q⌋` primes of residue 1 per window. Take **all** planted primes distinct and `>2Q` but `≤Q^{O(1)}`: assign each a different tag in `(2Q,T)` modulo a common prime `T≍Q³` and use Linnik modulo `Tq_i`. Write `F_i` for their product at i, so `F_i≡1 mod q_i`. Neutral subproducts give `2^{⌊Q/log Q⌋}` divisors in a log range of length `O(Q)`. Partition into intervals of length `exp(−c₀ Q/log Q)` for small absolute `c₀>0`; one contains at least `exp(c₀ Q/log Q)` of them. Multiply by 1 or the single marker as above to translate that cluster into each required quotient. This gives the claimed H once `Q≍_J log p` and c is small enough.

Set `D_i=4F_i`, `R_i=(p+q_i)/D_i`. Choose a primitive root `g_i mod q_i` and impose `p≡4g_i mod q_i`, so `R_i≡g_i`. Require `4g_i+q_j` nonzero modulo `q_i` for every j. In addition exclude

    s 4^a g_i^{a+e}=−1,   s∈S_{q_i},   a,e∈{−1,0,1}.          (10)

When `a+e=0` this is impossible by design. Otherwise exclude at most two roots per equation. This leaves choices because `φ(q_i−1)=q_i^{1−o(1)}`. In particular `(p/q_i)=−1` and `x_i≡g_i` generates the group.

Take `W=8(∏_{2<l≤Q, l prime}l)∏ F_i²`, with `log W≪_J Q`. In a single class `p≡b mod W` impose the preceding choices; use `p≡1 mod8` and `1 mod l` at the designated small odd primes. At those small odd primes `q_i≡1` ensures `1+q_i` is a unit. At all remaining odd primes through Q take a nonzero square avoiding `−q_j` for all j (more than J choices). At a planted prime r in `F_i` take `p≡−q_i+r mod r²`. These conditions make p and all `R_i` units at primes of W: in particular `p+q_i≡4 mod8` and distinct shifts do not collide at any planted prime. The only forced k through Q are the `q_i`, since k must contain one of them to an odd exponent.

**Rough cofactors at the required height.** Use the clean scales U of `notes/z79/WILD_ES.md` §8 and the log-free density transfer of `notes/z111/STEER.md` §4, equation (7) there (Landau–Page, standard zero-free region, smoothed explicit formula and Gallagher/Bombieri log-free zero density). Precisely, for a fixed nonnegative smooth bump on `(1,2)` of integral I and `P=U^A` with A sufficiently large fixed, the sum over primitive Dirichlet characters of conductor `≤U` of absolute errors of the smoothed prime-log sums from their principal term is `<IP/5`. This is the clean subsequence version, not a prime number theorem at every scale. Choose `δ>0` sufficiently small in terms of A,J and set `z=P^δ`; then take `Q=α log P` with α sufficiently small that `W≤P^{δ/4}`. Thus the product of W and the sieve level `U^{1/2}` is `≤U`.

On units in the chosen class sieve away `p≡−q_i mod l` at all `l<z, l∤W`. Their densities are `J/(l−1)` with distinct nonzero roots. The upper/lower fundamental lemma in dimension J as stated in `notes/z84/BUDGET_MULTI.md` §1.2 applies (Mertens, omitting primes only lowers the inverse product). Write

    V=∏_{l<z, l∤W}(1−J/(l−1)) ≍_J ((W/φ(W))/log P)^J.

Here all primes of W are below z. By choosing δ small the lower sieve at level `U^{1/2}` gives a real minorant F, a sum of congruence indicators of moduli `≤U` after including the W-condition, with mean `μ≥V/(2φ(W))` on the product of the unit groups. Its positive part is bounded by the unsieved indicator **of survivors**, so `𝔼|F|≤2V/φ(W)−μ≤3μ`. Every character coefficient has absolute value `≤3μ`, and only primitive conductors `≤U` occur, since each summand factors through such a modulus. The ambient product may be huge but each prime in `(P,2P)` is a unit on it. Hence the clean transfer gives weighted mass `≥(1−3/5)IPμ` on the survivors. This yields

    ≫_J M,      M=(P/W) ((W/φ(W))/log P)^{J+1}

primes with all the `R_i` z-rough. Removing any square of a prime `≥z` dividing any `R_i` costs `O_J(P/z+√P)=o(M)` even over integers. Each remaining `R_i>1` has at most `O_J(1)` distinct prime factors.

**Last-factor switch.** Fix i and write these factors as `l_1<…<l_t`, `u=∏_{j<t}l_j`. A hit would have `s p^a ∏l_j^{e_j}=−1` in G, with `s∈S_q` and digits in `{−1,0,1}`. Equal digits are excluded by (10). Otherwise, substituting the last factor via `R_i≡g_i` leaves a nonzero exponent `e_j−e_t` of absolute value at most 2 at some `j<t`. Conditional on all other earlier residues this forces that prime into at most two classes mod q.

For fixed earlier factors the number of admissible last primes is `O_J(M/u)`. Indeed in `p=D_i u l_t−q_i` they lie in one unit class mod `W/D_i` in a progression of length `P/(Wu)+O(1)≫z/W` when feasible. Sieve the `J+1` forms `l_t,p,R_j (j≠i)` in the progression parameter. At primes of W all are units (`rad(W)|W/D_i`); at primes outside W below `P^η`, `0<η≪_Jδ`, slopes are units and the roots are distinct, corresponding to `p=−q_i,0,−q_j`. The interval upper sieve at level `P^{δ/3}` gives the stated bound by the same product estimate in dimension `J+1`, with error `O_J(P^{δ/3}(log P)^{O_J(1)})` from counting the root classes. This error is absorbed since `z/W≥P^{3δ/4}`. This checks the change of W-size from the switch in z84 §1.2.

Sum over earlier factors with harmonic weights. Each ranges over primes in `[z,3P]` of bounded total harmonic mass. For the restricted prime the two classes cost `O_J(1/q)` by partial summation of Brun–Titchmarsh (`q≍log P`). Summing over the bounded lengths and digits and `q^{o(1)}` choices of s gives `≪_J M q^{−1+o(1)}=o(M)` bad primes per window. Thus some primes avoid all the hits simultaneously. ∎

**Scope.** The theorem concerns *marginal* quotient tests; one divisor matching all coordinates simultaneously would be a different hypothesis. It gives failures at specific windows of actual primes, not of a standard conjecture or of a full search. It does not impose a prescribed center for the short log interval. The sieve averages only to construct examples, never to recover a missing hit at a specified p. Normal-order or average divisor-distribution results already face B6. Even this *pointwise* concentration on the maximal logarithmic scale with every proper quotient tested separately does not settle the class in these windows. This extends the issue in `FRONTIER.md` §4 item 9, not the range of a positive search.

## 10. Round 2(c): full-target class group test

**Vandiver candidate (Assessment).** Let `K=ℚ(ζ_p)^+`, `h=(p−1)/2`, `G=F_p^×/{±1}`, `Θ_a=(1−ζ_p^a)(1−ζ_p^{−a})`, `U_a=Θ_a/Θ_1`. Vandiver asserts `p∤h(K)` for every odd prime. By the classical prime-conductor circular-unit index formula this makes `U_a`, `a≠1` in G, independent in `K^×/K^{×p}`: they are squares of the usual real circular units, which modulo signs have index `h(K)` in the full unit lattice. The desired contraposition would be

    no positive ES triple ⇒ ∏ U_a^{w_a} ∈ K^{×p} for an exponent vector nonzero mod p.

I tried taking the exponent vector from canonical multiplicative carries. Indeed if `[b]` denotes least positive representative, `f(a,b)=(ab−[ab])/p` for `1≤a,b<p` satisfies `f(a,b)≡[ab](q_p([ab])−q_p(a)−q_p(b)) mod p` and `0≤f<p`. In the small-coordinate range `a,b,4c,t,d<p`, `t=4abc−p>0`, `dt=a+b`, testing the first equality can be done by `f(a,b)=0`, `[4c·[ab]]=t`, `f(4c,[ab])=1` (for `p≥5`, valid `ab=(p+t)/(4c)<p`); the other requires `[dt]=[a+b]` and `f(d,t)=⌊(a+b)/p⌋` when `p∤a+b`. These are simultaneous conditions on **different** pairs, not a relation on circular units. The exact equivalence in the indicated range does not extend the range. Reducing a proposed unit relation modulo p is necessary but not sufficient, and even nonvanishing of every nontrivial **even** inverse-carry transform by itself misses F4. No derivation of the displayed global p-th power from failure of full T or ES was found.

**Controls (EVIDENCE, exact Python engine; criterion PROVED relative to the index formula).** The distinction between global circular-unit independence and the local Bernoulli rank is classical Kummer–Vandiver theory, not a novelty claim. Opus replayed the unit tests and independently checked `B_938≡0 mod 5569` by Voronoi's congruence. For `p=241,3361,5569`, respectively use `(l,z)=(1447,64),(53777,11759),(22277,16)`. The program checks primality and that z has order p mod l. For every even `j=2,4,…,p−3` both `S_j` of (1) and

    ∏_{a=1}^h ((1−z^a)(1−z^{−a}))^{((l−1)/p)·[a^j]} − 1 mod l

are nonzero. The second test shows that `∏ U_a^{[a^j]}` is not a p-th power by reduction `ζ_p↦z`: the removed common `Θ_1` exponent is a multiple of p. In the p-power quotient these products are eigenvectors with distinct characters `b↦b^{−j}` since `σ_b U_a=U_{ba}/U_b`, so this verifies full independence and the Vandiver condition at each control. Yet H misses 5569 (`529 mod 840`), `II₁` misses 3361, and numerator 8 fails at 241. Moreover `Σ_{a=1}^{5568} a^{938} ≡0 mod 5569²`, so `5569 | B_938` by Faulhaber. In the local ring modulo p the constant-normalized logarithms of `U_a` have coefficients `2B_j(a^j−1)/(j j!)` on `T^j`, even `2≤j≤p−3`, and no others (as in §2, here truncate at `p−2`, using `U_a=ζ_p^{1−a}((ζ_p^a−1)/(ζ_p−1))²`). Thus at 5569 the local rank drops despite full global independence. These are tests of the proposed proxies, not exceptions to eventual implications.

```sh
(ulimit -v 600000; timeout 60 uv run --offline --no-project python -B scripts/z117_cat4_units.py)
```

**Stark-unit attempt at the full target (Assessment; trace calculation elementary).** For integer `x=(p+q)/4` with `q>1` coprime to p, try a unit α with a prescribed `−1` congruence, so that `Y=px(1+α)/q`, `Z=px(1+α^{-1})/q` are integral over the field and the three reciprocals sum to `4/p`. This is the unit mechanism of `BRAINSTORM/other_rings.md` §3; see also `ES_CONNECTIONS_TODO.md` Z0256–Z0257. Granting even the required congruence and archimedean signs, an involution `α↦α^{-1}` (as for CM anti-units) makes both **normalized** traces of the reciprocals `q/(2px)`, not unit fractions since `q` is odd and `(q,px)=1`. For a non-invariant weighting with mean one, the resulting two rational outputs would have to be `q u/(px),q(1−u)/(px)` for a single `0<u<1`. Requiring both reciprocals integral is exactly the same two-slot completion event of §9; no prescription of that weight by a leading-term or ideal-annihilation statement was obtained. This does not assume that Brumer–Stark produces a totally positive unit or prescribes its congruence. Nor would principalizing ideals by itself control those traces.

## 11. Category-4 decision and screening table

**Assessment: no clean implication found.** A statement can be pointwise in p and still give only a statistic of the wrong object. Conversely, an average can be helpful if there is a separate argument recovering the prescribed p; no such step was found here. The table gives the **inputs actually tested**, not a claim that every strengthened variant is standard or that the conjectures logically cannot imply ES. Rows marked as comparisons include theorems and conjectures whose current status was not rechecked offline. In particular no ES-specific uniformity, square-to-prime transfer or signed-support identity is included in a named premise.

| Input and quantifier | Proposed positive step | Exact remaining problem / screen |
|---|---|---|
| Prime Ankeny–Artin–Chowla and Vandiver: respectively `p∤v` in §2 and `p∤h(K)` in §10 for each eligible p | Use nonzero Fermat-quotient moments or circular-unit independence to force the required carry | Single-object inputs, but localization fails on F2/F4 as above, and §4 prohibits the stated termwise substitute. Full T needs simultaneous carries or the actual global relation of §10. |
| Rank-one Stark / Brumer–Stark comparisons: logarithms of a Stark unit realize the rank-one equivariant leading term, or the roots-of-unity multiple of the Stickelberger exponent sends an ideal to a principal ideal with anti-unit generator in the CM setting (comparison: Dasgupta–Kakde proved Brumer–Stark away from 2; no open status assumed) | Split the two-term remainder over the extension and trace down | Neither formulation prescribes positive integral harmonic means. The reciprocal-involution calculation in §10 fails even before controlling the size of the unit. |
| Greenberg: for a totally real base and fixed odd l the l-parts of class groups in its cyclotomic `ℤ_l` tower are bounded. Fixed-degree torsion conjecture: `#Cl(F)[l]≪_{d,l,ε}∣disc F∣^ε` for `[F:ℚ]=d`. | Descend a class through a tower, or force large order of an ideal in the CM model | A class or its order does not give a divisor of a specific element. At fixed p all genuine levels are bounded; compatible systems have no automatic extraction there (`BRAINSTORM/z45_euler_systems.md` §2). See F4, §9 and `Z60_RAYCLASS.md` §§2–3. |
| Cohen–Lenstra, e.g. imaginary quadratic odd-l part distributed with mass proportional to `1/Aut` (inverse group-automorphism count); Malle exponent form `N_G(X)=X^{1/a(G)+o(1)}` with `a` minimal nonidentity permutation index for a fixed transitive group | Seek an auxiliary field furnishing a principal ideal of prescribed norm | Families ordered by discriminant, not a given field or element (B6). Even knowing all small abelian images separately need not give a common label (§9); nonabelian Frobenius conjugacy classes do not multiply to give the class of an ideal divisor. |
| Hooley Δ / Ford divisor counts, including the stronger *test* of pointwise `log Δ(x)≫log x/log log x` | Extract opposite residues of two divisors from a dense interval at a forced offset | Normal-order and interval counts are not pointwise class bounds; §9 defeats even the stronger test with marginal class hits and generation. No conclusion on a prescribed interval center. |
| Chowla least prime, Artin (Hooley's theorem under GRH) and Erdős–Szemerédi as in §6; Cramér `p_{n+1}−p_n=O(log² p_n)` | Find q in the right progression or a short interval, then take `a=bq−p` in the H/word equation | `q≡−1 mod 4a` requires `a ∣ p+b` even in the interval of a fixed `b=⌈p/q⌉`. A prime gap gives a location, not a prime coupled to that divisor. The alternative in §6 needs `q ∣ p+4a²`. B2, F4. |
| Hardy–Littlewood for a **fixed** admissible shift tuple: asymptotic `𝔖 X/log^k X`; Bateman–Horn for fixed admissible irreducible polynomials: `𝔖∫_2^X dt/∏log f_i(t)`; Schinzel H asks only infinitude | Make a prime pattern supplying the split at a given p | Holding p fixed, every coordinate of T is bounded in terms of p (`t≤a+b≤ab+1` gives `3ab≤p+1`). Unbounded polynomial auxiliaries need a descent; bounded rational functions of one unbounded parameter taking integer values infinitely often are constant there. Even granting a short-interval asymptotic of length `X^θ` at fixed shifts does not allow coefficients depending on X or the divisor constraint. Fixed-menu procedures face B1; a power supply with small fibres faces B3. |
| Binary Goldbach: every even `n≥4` is a sum of two primes; binary Hardy–Littlewood: the corresponding singular-series asymptotic at each large even n | Query `n=p+1` or many polynomial rows and decode prime summands | A summand does not come with a divisor in the required class. Even the whole `p+1` row typically fails as a supply of ES denominators at hard primes (`notes/z108/ADD.md` §§6–7); not a veto on arbitrary decoders. |
| Liouville Chowla (fixed shifts, §6), GEH (level `1−ε` mean over progression moduli for eligible divisor-bounded convolutions with the Siegel–Walfisz condition), Montgomery pair correlation (scaled zeta-zero differences with sine-kernel pair density) | Recover a hit by cancellation in a sum of congruence errors | The required p is not a free average. No shift-uniform, individual coefficient bound at the scale in `CONDITIONAL_ES.md` §§2–5 follows by the proposed expansions; B6. |
| Lehmer `τ(n)≠0`; pure-cusp comparison via Waldspurger; Gan–Gross–Prasad period criterion in the tempered setting (central Rankin–Selberg value and matching local Hom conditions for the distinguished period) | Identify a coefficient or nonzero toric period with a signed sum of positive integral witnesses | The missing assertion is **validity**, not merely nonvanishing. Local distinction does not identify a prescribed test vector with a sparse marked sum. At higher weight §7 leaves only zero-base-anchor cusp components on the indicated class if all large primes are required; central squares do not fix signs. Integral-weight signed and varying-level sums still lack a positive-support identity; see F1/F4 and `Z60_SIGNED.md` §§4–5. |
| Sato–Tate semicircle law across primes for normalized non-CM holomorphic eigenvalues, arithmetic QUE weak convergence of squared eigenfunctions, or pointwise conductor subconvexity `L(1/2)≪C^{1/4−δ}` | Bound a cusp error below an Eisenstein mass, or force an intersection in a marked orbit | A limiting measure permits a sparse missed set; an upper bound is not nonvanishing. Power-scale main terms with subpower multiplicity contradict B3; varying the level reintroduces the height `λ=(rs−1)/p` in H (`Z60_DYNAMICS.md`). |
| Littlewood, McMullen, Furstenberg and Markoff formulations in §6 | Find a reduced matrix or lift a residue orbit | No conductor or continued-fraction descent to `hk ∣ a+b`; the chosen multiplicative orbit is in the wrong quadratic half. F1, F4, B-fin. |
| Zaremba: an absolute A permits, for each denominator `p≥2`, a reduced `r/p` with regular partial quotients bounded by A | Try to read H from that numerator | Bounded digits give neither the short *minus* continued fraction nor the middle quotient condition `4 ∣ λ, λ ∣ r+1` (`Z60_DYNAMICS.md` §2). No descent to that sparse test; F4. |
| Thin-semigroup local-global (Hensley/Bourgain–Kontorovich comparisons): all sufficiently large admissible denominators for a fixed alphabet of dimension `δ>1/2` | Choose an alphabet whose words decode to ES when the denominator is prime | The unrestricted template needs reciprocity qualifications. For **prime-only** rational decoding even high multiplicity is constrained by §12. Bare existence without quantitative supply is not excluded by that bound. |
| Lonely Runner: for n distinct positive integer speeds some time t has all `‖v t‖≥1/(n+1)` | The speeds `1,…,p−1` isolate the times `r/p`, whose left Farey neighbors encode H (§11.1) | No speed at that threshold selects the desired proper subset; changing the threshold also changes the possible times. |
| Masser–Oesterlé abc: for coprime `a+b=c` positive, `c≪_ε rad(abc)^{1+ε}` | Try to force a residue by many distinct prime factors | Radical is not a class: §9 already has squarefree `x_i` with full generation and no target. No small radical was deduced from a global miss. |
| Hall `∣y²−x³∣≫_ε x^{1/2−ε}` for positive x and nonzero difference; Szpiro `∣Δ_min∣≪_ε N^{6+ε}` for elliptic curves over ℚ | Turn a close product into equality, or use large radical to force a residue | A valid signed split of `N=4cp+1=uv` gives `y=N(u+v)/2`, `y²−N³=N²(u−v)²/4`, far outside Hall's small-gap range when nonzero. No reverse construction of a forbidden tiny difference from a miss. Large radical is compatible with §9 (the displayed `x_i` are squarefree). |
| Schanuel: Q-linearly independent z's give transcendence degree at least their number for `(z,exp z)`; logarithmic-form comparison e.g. irrationality exponent 2 for `log 2/log 3`; Lehmer measure gap `M(P)≥1+δ` for noncyclotomic irreducible integral P other than X | Separate products or force descent of units using a height gap | The missing class is a finite congruence with **bounded exponents**, not a real logarithm equality or a lower bound for heights. A small nonzero form or unit violating the cited gap has not been constructed from ¬ES. |
| Rational Brauer–Manin density for smooth proper rationally connected varieties (Colliot-Thélène comparison), fibration methods, integral strong approximation off infinity, finite-order orbifold approximation | Select an integral point in the positive real component | Proper rational weak approximation leaves uncontrolled denominator primes. Ordinary positive integral fibres are finite; BM and finite descent also pass F2. Even the real-patch and primitive packet approximation in §8 for all finite weights is insufficient. No standard conjecture asserting the required integral passage was identified. |
| Previously screened comparisons rather than fresh Category-4 premises: GRH (including Hooley's Artin route), EH/GEH, BSD/Sha, Vojta, Schinzel H/Dickson | See `CONDITIONAL_ES.md` §5, `STATUS.md` §0, `notes/z110/CONTACT.md` §§6–10 | The fixed-rate input in CONTACT is missing, not a consequence of its truncated-Vojta sufficiency argument. No standard input for a prescribed-prime hit was identified in these coordinates. |

### 11.1. Lonely Runner trial

For speeds `1,…,p−1`, the points `0,t,…,(p−1)t` modulo one must all be separated by `≥1/p`, so they are equally spaced: `t=r/p` with `1≤r<p`. The Farey neighbor to the left of `r/p` at order p is `λ/s` because `rs−pλ=1`. Thus the H test is on its numerator and denominator. But a new integer speed at threshold `1/p` kills all these times if divisible by p and none otherwise. Raising the threshold by deleting one speed v does not force the desired Farey data either. If `v>(p−1)/2`, `t=1/v` works at the new threshold `1/(p−1)`; otherwise take `t=1/v+1/(2v(p−1))`. Remaining multiples of v have distance at least `1/(p−1)` and at most `1/(2v)`; nonmultiples have distance at least `1/(2v)`. These witnesses do not use any arithmetic of the inverse carry. This tests that particular choice of speeds, not a general reduction from Lonely Runner.

**Bottom line.** The controls invalidate only the corresponding claims **in their stated ranges**. In particular small zeros cannot refute a large-prime-only implication. The proposal that a major open conjecture actually implies ES remains open.

## 12. Prime-only transfer from thin semigroups

**Attempt (Assessment).** Use an alphabet with Hausdorff dimension `δ>1/2` whose continuant denominators include every sufficiently large admissible integer, and attach an ES triple to each word of prime denominator. This is the logical shape of Bourgain–Kontorovich's local-global formulation (not the false unrestricted δ-only rule). No such alphabet/decoder was found. Odd squares are fatal to an unqualified Type-I/II decoder whenever admissible; F2 precludes threshold-free numerator-uniform transfer, and H has the F4 holes. Congruence admissibility alone is especially hazardous: quadratic and quartic reciprocity exclusions occur in thin orbits (Apollonian counterexamples, `BRAINSTORM/z52_lit_localglobal_thin.md`); that comparison is **not** a counterexample for every alphabet. The pointwise Zaremba claims in `BRAINSTORM/z31_zaremba_thin_orbits.md` (b) are unrefereed comparisons, not used here.

Can the power-sized multiplicity `p^{2δ−1+o(1)}` expected in the quantitative version evade B3 by mapping most representations to the *same* ES triple? The following uniform fibre bound answers this for bounded-degree rational functions of the final continuant matrix. It needs no square or composite extension of the decoder. Compare the independent free axes of `notes/z108/ADD.md` §7: here the two labels are **not independent**, and coefficients may depend on p.

**Theorem.** Fix D. Let `p` be prime, `σ=±1` and

    C_p = {(r,s): 1≤r,s<p, rs≡σ mod p}.

A nonzero polynomial `F∈ℚ[X,Y]` of degree `≤D`, even varying with p, has at most `O_{D,ε}(p^{1/3+ε})` zeros on this graph (PROVED relative to Bombieri–Pila). The bound is **`O_{D,ε}(p^ε)` CONDITIONAL** on the standard fixed-degree class-group 2-torsion conjecture, relative also to the uniform Mordell–Lang bound of Dimitrov–Gao–Habegger and the quantitative S-unit theorem. There is no coefficient-height condition.

A regular continued-fraction word of denominator p has matrix, up to convention, `[[a,r],[s,p]]` with `ap−rs=±1` and `1≤r,s<p` (ignore the bounded single-digit cases). Substituting `a=(rs−σ)/p` reduces fixed-degree rational formulas in all four entries to bounded degree in r,s. A branch nonconstant after substitution has each fixed-output fibre on a curve as above. Thus any fixed number of these branches can decode at most

    O_{D,ε}(p^{1/3+ε} f(p)) labels,   or conditionally O_{D,ε}(p^ε f(p)),

where `f(p)` is the ordered positive ES count. A fixed rational menu in the entries can include branches constant on the matrix surface: these are rational functions of p alone (specialization cannot destroy dependence except at finitely many primes, by differentiating). These branches all fail at sufficiently large `p≡1 mod M` for some fixed multiple M of 840, by `notes/z108/ADD.md` §7: integrality infinitely often forces polynomials, and clearing coefficient denominators in M gives positive integer values at 1 by continuous propagation of the identity on the positive ray, impossible. Indeed the reciprocal lower bound `x_i(n)>n/4` prevents positivity from ending at a positive n. Arbitrary **p-dependent constant** outputs are of course excluded from the fibre assertion.

Consequently no such fixed rational menu can convert a `p^{2δ−1−o(1)}` supply at every large hard prime at that scale of successful decodings, unconditionally for `δ>2/3` and conditionally for **all `δ>1/2`**. Use `f(p)≤p^{o(1)}` for almost all primes even in the indicated fixed progression by the ET mean bound, and uniqueness up to two regular CF expansions. This concerns labels, not arbitrary redundant word padding. It does not exclude a method selecting only sparse good labels, decoding internal digits rather than the matrix, or proving bare existence with no power-size supply.

### 12.1. Genus zero and the unconditional bound

Factor F over ℚ and treat one irreducible factor of degree d. Unless there are `>d²+O_D(1)` points there is nothing to prove. Hence the factor is absolutely irreducible by Bézout with conjugate components. Its primitive integer coefficients have size `p^{O_D(1)}`: the linear system of degree-≤d polynomials vanishing on the points has one-dimensional kernel by Bézout, and use maximal minors. Discard the bounded number of singular points. For `d≥3` Bombieri–Pila's integer-point bound `O_{d,ε}(p^{1/d+ε})` proves the unconditional assertion. It remains to justify the stronger bound for genus zero (including lines and conics).

Parametrize the projective closure by its normalization `ℙ¹`, sending three specified distinct rational parameters `0,1,∞` to three of the smooth points. This is given by homogeneous degree-d forms `[A:B:C]` without common zeros, with integral coefficients `p^{O_D(1)}`. To see the height assertion, normalize a nonzero coefficient to 1. The forms then solve a fixed-format algebraic system: the homogeneous curve identity, three prescribed images, and basepoint freeness. The normalized solution is unique even over the algebraic closure, since degree d forces a birational map and the three points fix the parameter. By quantifier elimination for algebraically closed fields, each singleton coordinate is cut out by a fixed Boolean combination of polynomial tests in that coordinate and the input data. Some specialized nonzero polynomial must vanish there, else the set would be cofinite. The rational root bound and clearing denominators give the assertion. Similarly each preimage `[u:v]` in coprime integers has size `p^{O_D(1)}` by `A−rC=0` (or use B if needed).

If C has two distinct geometric roots, `C(u,v)` divides a fixed nonzero integer of size `p^{O_D(1)}`. Indeed it divides A and B at this point, and one can choose a bounded integer linear combination of A,B with no common zero with C. Use the homogeneous resultant and coprimality of u,v. Thus there are `p^{o(1)}` choices for this nonzero value. Factor C into linear forms over a splitting field of bounded degree, clearing denominators using the leading coefficient of the dehomogenized polynomial and including any factor at infinity. The factors have integral coefficients of logarithmic height `O_D(log p)` by the root bound, with a rational overall scalar of the same height bound. Their values multiply to a rational integer of size `p^{O_D(1)}`. Each principal ideal is a divisor of this integer, giving `p^{o(1)}` choices by bounded degree and the divisor bound. For a fixed ideal there are `O_D((1+log p)^{O_D(1)})` possible generators of these heights: unit logarithm vectors lie in a bounded-dimensional box of side `O_D(log p)` after dividing by one generator, separated modulo torsion by a positive constant by Northcott in bounded degree. Two nonproportional factors determine u,v.

Otherwise there is one rational pole, and after changing parameter `r=P(t), s=Q(t)` are polynomials over ℚ. On `ℚ_p` the simultaneous integral locus is covered by `O_D(1)` balls on which both polynomials in a unit-ball coordinate have integral coefficients. Indeed for nonconstant P factor it as `a∏(t−α_i)` over the algebraic closure. At a nearest root distance R the absolute value is `|a|∏max(R,|α_i−α_j|)` with j a nearest root. Thus `|P|≤1` is a union of at most d closed root-centered balls, on which the bound holds also over the algebraic closure. Intersect with `ℚ_p` and with the Q-balls (constant slots impose only a constant condition), and use the Gauss norm after rescaling. On each resulting ball `PQ−σ` modulo p either has at most `2d` roots or both polynomials reduce to constants. Each residue pair determines at most one label in the box. This finishes genus zero.

### 12.2. Positive genus under the torsion conjecture

We detail uniformity because the curve varies with p. In the following, bad rational primes can be included in a set S with `∏_{l∈S} l≤p^{O_D(1)}`, hence `#S=o(log p)`. For a field of bounded degree unramified outside S its discriminant is `≤p^{O_D(1)}` by the local different bound. In each such field the group of squareclasses of elements of even valuation outside S has size `p^{o(1)}` under the fixed-degree 2-torsion conjecture. Indeed allow `2^{O_D(#S)}` valuation parities above S, then the everywhere-even kernel has size at most `#Cl[2]` times the bounded unit squareclass count. Throughout, S may be enlarged by the primes of any fixed number of nonzero rational integers of polynomial size.

Here are the spreading-out details for that S. Work on the finite-type coefficient space of geometrically integral degree-d curves in characteristic zero. On each irreducible stratum form the smooth projective normalization over its function field. In genus at least two take also its Jacobian. In genus one take a point over the line at infinity as origin and a Weierstrass equation `Y²=∏_{i=1}³(X−e_i)` with distinct roots, after a finite separable extension. X,Y are integral over the affine coordinate ring there: the normalization is finite and their only pole is over infinity. These data spread over a nonempty open of the stratum after clearing denominators. More explicitly, spread the finite normalization map with smooth proper source and its birational inverse on a dense open, and in higher genus the abelian scheme of the Jacobian. In genus one spread the isomorphism to the Weierstrass curve and monic equations for X,Y with coefficients in the affine coordinate ring, inverting also root differences. The field extension spreads as a finite étale cover after inverting a discriminant. These are standard finite-presentation and openness properties; the inverse on a fibrewise dense open is retained by shrinking. Apply Noetherian induction to the closed complement, using finitely many affine charts, then spread over ℤ with finitely many constants inverted. Thus at a rational coefficient tuple of the above height the necessary inversions cost only primes of fixed finitely many nonzero polynomial values and denominators, giving exactly the stated S. In genus one choose one field K of the specialized finite étale algebra; it has bounded degree and is unramified off S. The monic equations ensure integrality of X,Y outside S at the smooth affine integer points, and the `e_i−e_j` are S-units.

For genus `g≥2`, either assume the Caporaso–Harris–Mazur uniformity conjecture directly, or use the following argument from 2-torsion. Include 2 in S. For the Jacobian J, `K=ℚ(J[2])` has bounded degree and is unramified outside S by good reduction. The Kummer image of `J(ℚ)/2J(ℚ)` is unramified outside S by properness and étaleness of multiplication by 2 there. Restrict to K: the kernel has bounded size by inflation-restriction; the restricted image lies in `2g` copies of the squareclass group above. Thus `rank J(ℚ)=o(log p)`. Apply the uniform Mordell–Lang bound of Dimitrov–Gao–Habegger, `#C̃(ℚ)≤c(g)^{1+rank J(ℚ)}` for the smooth projective normalization. This proves the claimed subpower bound.

For genus one, discard `X=e_i`. Each `X−e_i` has even valuation outside S by the Weierstrass equation and unit differences. For any one of the `p^{o(1)}` squareclass triples, choose one extension of K of degree at most eight containing the three square roots `Z_i=√(X−e_i)` for every point of the triple. They are S-integral and all `Z_i±Z_j` for distinct indices are S-units since their products are unit differences. Hence `a=(Z_1−Z_2)/(Z_1−Z_3)` and `1−a` are S-units. The quantitative S-unit theorem (e.g. Beukers–Schlickewei) gives `exp(O_D(1+#S))=p^{o(1)}` values. Writing `w=Z_1−Z_3`,

    2 Z_1 = a w + (e_2−e_1)/(a w) = w + (e_3−e_1)/w.

As `a≠1`, this determines `w²`, hence X, with at most two points above it. This completes the conditional bound. ∎

**Scope.** No literature priority claim for the curve bound. It is the general fixed-degree class-group torsion assumption that is used, not Vandiver at p. The pointwise conjectures would here constrain a proposed decoder in the opposite direction from the desired implication.
