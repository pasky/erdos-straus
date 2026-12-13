## §0

Result: Projective leakage separates a window missed by all proper original PSD tests, yet at isolated hits even all leakage tests on ≤1/20 of the axes can share a capped measure.  Label: PROVED (elementary finite Fourier analysis; Dirichlet only for realising families)
Scope: One actual window or specified pair of windows at a fixed prime. No assertion that some window separates at every prime, no new uniform ES coverage.
Review: none
Triage: METHOD-CX
STATUS delta: none

# FOURIER — how much inconsistency can a small block see?

## 1. The test and what pays

Use `55d81981a:notes/z99/LIT_UPDATE.md` §§4,6A and `55d81981a:data/z99/xreview/REVIEW_APERY_OPUS.md`. Pin a prime p≡1 (4), t≡3 (4) positive prime to p, and K either A=(p+t)/4 or I=(pt+1)/4. Use only a subbox L|K with actual multiplicities. If u,v|L and u≡−v (t), set c=(u+v)/t. The three denominators are K, cpK/u, cpK/v on A; pK, cK/u, cK/v on I. Direct addition gives 4/p. Thus a single strict conflict suffices. Proving one somewhere for every Mordell prime would give ordinary ES by the classical reduction (scale from prime divisors); nothing here guarantees the window.

Write G=(ℤ/t)×, H=G/{±1}, h=|H|, A_L the projective divisor set, D=|A_L|, D_B=|A_{L/B}|. On a miss let f be +1 on divisor residues, −1 on their negatives, zero elsewhere. Its odd spectral probability μ=|f̂|²/(2D|G|), counting Fourier transform, has atoms ≤D/h by the triangle inequality. Plancherel makes M_B=(E χ(u/v)) indexed by u,v|B the Gram matrix of the translates f(·u) divided by 2D (up to conjugation; μ is conjugate symmetric). The original test is D M_B ≥ D_B J in PSD order with J all ones, simultaneously for B|L.

**Leakage (PROVED).** Put N_u equal to the number of g in H for which gu belongs to A_L and no gv with v≠u, v|B, does. If B>1 then

    D M_B ≥ D_B J + diag(N_u).

Indeed every g in A_{L/B} contributes J after pairing the two lifts of g and dividing by 2. Each isolated row contributes the corresponding diagonal unit; the rest are PSD. For a prime occurrence q set H_q=|A_L ∩ q⁻¹A_L|. The exact two-column consequence, also using the overlap upper bound, is

    2D_q − H_q ≤ D E Re χ(q) ≤ H_q.                            (1)

The original lower bound uses D instead of H_q. This improvement can cost nothing when H_q=D, but fixes the moment exactly when H_q=D_q. No full-residue support count, negative pair, or orientation table enters these inputs.

For weighted tests normalize any nonzero PSD multipliers W_B by a common scale. Sum their trace pairings with the left sides minus the right sides. A negative maximum over μ is a certificate: sort the resulting scores at odd characters, fill the highest to cap D/h, then take the remaining fraction. Conversely a strict certificate of this form exists for every infeasible finite family, by strict separation of the compact affine image of the capped simplex from the closed product PSD cone, which is self-dual. This handles complex coefficients, not only uniform splitting; for pairs, conjugate averaging reduces to (1). There is no common measure across different rows.

## 2. A dimension-free false negative before the full block (PROVED)

Take s≥3 distinct prime occurrences, and allow inversion of chosen generators g_i modulo t: inverting a subset just translates each projective box, and permutes the corresponding matrix indices up to a common phase. Assume ∏g_i=−1 and the only projective relations with exponents in [−2,2] are constant vectors. Thus a hit uses all s occurrences. The projective binary cube identifies only its opposite corners, D=2^s−1, while every proper subcube is injective. For U uniform on odd characters use

    dμ/dU = 1 + (1/D) Σ_i (χ(g_i)+conj χ(g_i)).

Its mean is one by orthogonality; 2s≤D guarantees positivity and 1+2s/D≤D the cap. For a proper nonempty block of b occurrences, D M_B = D Id + adjacency of the b-cube, except when b=s−1 there is also **minus** one edge between its all-zero and all-one vertices. Indeed a ratio exponent vector supported on the block must equal ±a unit vector modulo a constant vector to contribute. The nonzero constant requires exactly the omitted coordinate and gives sign −1. The cube has eigenvalue b on constants and minimum ≥−b, and the extra edge costs at most Id. Thus on writing P=J/2^b, we have D M_B ≥ (D+b−[b=s−1]) P ≥ 2^s P = D_B J. B=1 is automatic. This is a joint feasible point for **all** proper original tests even with all optimized weights; every smaller L also really misses. The full block can always expose the two opposite columns, which begs the question.

These are not formal group inputs only. Choose a prime t≡3 (4) with h>5^{s−1}; let x generate the squares. Use g_i=x^{5^{i−1}} for i<s and g_s=−1/∏_{i<s} g_i. After subtracting the last exponent, digits have absolute value ≤4, so a relation modulo h forces integer zero then all digits zero by reduction successively mod 5. Realise the residues (or inverses) by distinct primes >7 by Dirichlet, then p≡1 (840), p≡−t (L) by CRT and Dirichlet. This specifies a subbox, not the other factors of A.

**A genuine separation by (1).** At p=8089≡529 (840), t=59, the *whole* A=3·7·97, with 7=3⁵ and 97=−3⁶ modulo 59, ord(3)=29. Invert the last axis. This is the s=3 case above. All D_q=H_q=4, D=7; the three required real parts sum to 12/7. But three unit phases of product −1 have real sum ≤3/2: for the first two angles α,β the sum is ≤2z−(2z²−1) with z=|cos((α+β)/2)|. Thus the strengthened singleton tests alone separate. This example illustrates the distinction, not a way to supply such a relation without knowing it. The replay uses the maximum over odd characters directly.

## 3. Can all small projections be fooled even after leakage? Yes (PROVED)

Here "small" refers to the number of occurrences supporting **each divisor ratio**, not a bound on the number of inequalities, nor on the order of the characters. There can be exponentially many tests. For every b≥1 take s=20b and the construction of §2 with base 9 instead of 5 and h>9^{s−1}. The stronger relation promise now holds on [−4,4]. Invert at least one but not all axes if desired so the actual total product need not be −1. Use the resulting g_i in the orientation with ∏g_i=−1. For a vector v with entries 0,±1 and weight ≤b write g^v for the product, z_i=χ(g_i), and T for the set of all these vectors including zero. We will match **all** the moments

    Eμ z^v = m_v := |A_L ∩ (g^v)⁻¹ A_L|/D,    v∈T.              (2)

Thus any block of ≤b axes has the exact Gram of the **unsigned projective indicator**, which passes the leakage inequality by the identical row proof. In particular (1) holds even at its upper endpoint. More generally one may take any list of divisor columns with pairwise Hamming distances ≤b: their joint Gram is the projective one. This statement concerns their moments and tests satisfied by that unsigned Gram, not arbitrary higher powers of these ratios or conditioning on additional phase data.

**Proof.** For k=|supp v|>0 the ordered projective overlaps come from binary vertices whose difference is v plus a constant. For constant zero there are 2^{s−k} pairs, still distinct on projection (a duplicate would change a corner to the other corner with a fixed nonzero difference). At most one other constant, ±1, can work, and it contributes at most 2^k pairs. Consequently |m_v−2^{−k}|≤(2^k+1)/D; m_0=1.

Use the polynomial P(e^{iθ})=1+cos θ−(cos 3θ)/10, between 1/10 and 19/10 by monotonicity in cos θ. For each r∈T let

    F_r(z) = ∏_{i∈supp r} z_i^{−r_i} · ∏_{i∉supp r} P(z_i),
    Q_{vr} = E_U z^v F_r(z),

where U is again uniform on odd characters. With independent circle phases instead, Q would be the triangular matrix J_{vr}=2^{−(|supp v|−|supp r|)} if v extends r (agrees wherever r≠0), and zero otherwise. Its inverse just replaces 1/2 by −1/2, by binomial cancellation; the maximum absolute row sum is ≤2^b.

The finite group error per entry is ≤8·2^{−18b}. Indeed in the Laurent expansion every frequency lies in [−4,4]^s, only constant vectors survive, and only nonzero constants differ from independent integration. For any one such constant, the coefficient pays a factor ≤1/2 on every coordinate outside both supports. There are at most eight choices. Also |T|≤40^b(1+2/40)^s≤(40e)^b≤2^{7b} by the binomial theorem. Hence ‖J⁻¹(Q−J)‖∞≤8·2^{−10b}<1/2 in row-sum norm, and ‖Q⁻¹‖∞≤2^{b+1}.

Let c=Q⁻¹(m−Q_{·0}); then ‖c‖∞≤20·2^{−17b} by the preceding bounds. The density F_0+Σ_r c_r F_r with respect to U has exactly (2). All matrix entries are real by conjugation; c_{−r}=c_r by uniqueness, so the density is real. As |F_r|≤10^b F_0 the change is at most 20(10/1024)^b F_0 < F_0/5. This proves positivity and the atom bound since (6/5)(19/10)^s < D. The equation for zero gives mass one. ∎

**Projection guard.** Compressing by a paid subgroup (z84 `BUDGET_MULTI.md` §2) is legitimate if a disjoint seed has all its elements as signed ratios, then one can lift a hit. It is not legitimate to impose the projected deletion constraints on an unlifted miss. Even nontrivial paid subgroups can be excluded in this example: optionally take t=3 times s−1 distinct primes 1 mod 44. Replace the powers of x by independent order-11 elements in those respective components of G, identity elsewhere, and again set g_s=−1/∏_{i<s} g_i. The component at 3 fixes the projective representative with value 1 there. A projective relation in [−4,4] has differences congruent to zero mod 11, hence zero, so the same proof works. In these projective coordinates each ratio has digits in [−2,2]; a nonzero digit tripled leaves this set mod 11. No nontrivial subgroup of H is contained in the projected ratio set. The only possible nontrivial paid subgroup upstairs would then already contain −1.

The obstruction is local to this test. The family has a trivial *other* detector: the projective size is odd while the total Jacobi label is −1, so a miss would have an impossible fixed point of complementation (a fixed class would have two equal labels, not opposite ones). To remove even this shortcut on the whole tested box one may append a spare independent axis of negative label: take an extra prime 1 mod 44 in the composite construction, a generator of order 11 in that component times −1 for the new axis, and realise it as a new prime occurrence as before. D doubles, the total label is positive. Conditioned on odd parity the new phase is independently uniform on minus the 11th roots. Multiply the old density pulled back from the old components (more precisely, evaluate it on the old z_i with the *global* sign fixed to −1) by 1+Re z_new. Independence follows from CRT: the extra order-11 component is independent of every local parity; so are the original order-11 components. Its first moments are 1/2 and the cap doubles. The projective set is a Cartesian product with a two-point set; (2) follows on the enlarged box for the same b. This does **not** disable testing the old subbox separately, or bound all windows at the same prime.

## 4. Positive tests without a supplied opposite pair

**Full window at a (★) zero.** For p=102001, t=31, A=2²·7·911. Feed only the four occurrences to the projective test. D=10, D_q=(7,7,6,6), H_q=(7,7,9,8). In log base 3, put mass 13/40 at each of odd frequencies ±11 and 7/20 at frequency 15. This respects the cap 2/3 and passes **all original singleton PSD conditions at once**, not just the equal-weight scalar. But (1) requires a sum of real parts ≥21/10 and the largest odd frequency score is <2.001. This certificate used neither a target pair nor the full support. No one- or two-occurrence signed product is −1: the logs are 24,24,28,19 mod 30. The numerical inequalities here and in the two-row table are rational outward bounds, replay §6.

**A shared-label inverse test (PROVED).** For every odd prime q dividing a row, (q/t)=(q/p): by reciprocity and t≡−p or −1/p mod q. For q=2 the same follows mod 8 when 2|K. Write σ_q=(q/p). Every generator at any such occurrence is σ_q times the unique positive-Jacobi lift of its projective class (−1 has negative Jacobi). Thus in the inverse problem one may keep just projected classes and bounds on *products* of labels. A row excludes a label pattern when some nonnegative combination of its singleton lower bounds exceeds the largest weighted odd score for those lifts. Make clauses on the **same** label variables wherever they recur. A cross-type common q for rows A_t,I_u must divide tu−1; there is no shared spectral measure.

Here is an exact two-row stress test of this rule. Use primes

    p ≡ 841 mod 1680,   p ≡ −127 mod 73⁵·193³.

There are infinitely many by Dirichlet, for instance 246920025707710446841 (Lucas certificate in the replay). On A_127 take just 73⁵·193³; on I_23 take just 2²·73. Indeed 127·23−1=40·73 and 23p+1≡0 mod 16. Keep only the common bit σ=σ_73, σ_193 σ=−1 from the combined Jacobi symbol at 127, and σ_2=+1. The table uses **original** singleton bounds d=2D_q/D−1, no leakage, and one 2-column test per distinct prime. Weights are total weights on those primes, not repeated again by their multiplicities.

| row, axes in order | rejected σ | D; deletion sizes | d | weights | required | odd maximum below |
|---|---:|---|---|---|---:|---:|
| A, 73,193 | + | 18; 17,14 | 8/9,5/9 | 5,1 | 5 | 4.865 |
| I, 2,73 | − | 5; 4,3 | 3/5,1/5 | 5,2 | 3.4 | 3.387 |

These are separate strict dual certificates, impossible to evade with one shared label. The maxima are computed over the projected character coordinates: on the first rejected lift the pair of real parts is (cos θ,−cos 4θ), θ=2πj/21; on the second it is (cos θ,−cos 2θ), θ=2πj/11. Indeed 73 has order 21 mod 127 and 193≡−73^(−4); 2 has order 11 mod 23 and the **rejected** lift of 73 is −4 there. Every j occurs, with respectively 3 and 1 odd characters. Even without these identities one can just evaluate the two character scores from the projected classes and proposed signs.

**Why optimize?** Each rejected lift separately admits a capped measure for each individual singleton constraint. Even the unweighted sum over occurrences admits one. In the first row split uniformly over the lifts and conjugates of j=2: the two coordinates exceed .826,.733, enough for the second constraint and the 5:3 sum; use j=1 for the first constraint (>.955). In the second row put mass 10/11 at ±2 in total, the rest at ±1, split equally inside each pair. The two pairs of scores exceed (.415,.654) and (.841,−.416), respectively. This passes the second constraint and the 2:1 sum. Reverse the masses to pass the first constraint. Each row, if given a **private** bit, even has a genuine miss on the chosen subbox: in the first flip both signs, so the first generator is negative and the second positive. Projective coincidence with difference (i,j) needs i−4j=0 mod 21, |i|≤5, |j|≤3, hence i=4j is even. In the second take both positive. These private bits refer only to the relaxation, not to alternative arithmetic at p.

**Hostile reading.** This last example also exposes a limit. The power identities themselves give the shorter direct tests: multiplying 193 by 73⁴ at the first row already pays for the actual signs. The second row's rejected lift would be opposite to 2². The weighted tests do separate without asking for these pairs, but this programmed family is not evidence that the bit method beats checking orientations. In fact if all actual labels are supplied, feasibility of the separate systems implies joint feasibility under mere equality of labels (take their product of feasible sets); hiding and then propagating the labels cannot improve this. One needs an arithmetic constraint on the *measures or overlap patterns*, not equality of known bits, to gain more than a local test. Compare z99 §4 and `notes/z92/COVER.md` §6 on the distinction between label consistency and occupancy.

## 5. A cross-level inequality that actually cuts the local feasible sets (PROVED)

Unlike identifying bits, the following condition does constrain the **measures** after fixing all the actual labels. Use additive rows t and t′=mt with m>1, m≡1 (4), t′ prime to p. Write primes on symbols for the t′ row and use the whole K,K′. Reduction π:G′→G is onto by CRT, has kernel size e=φ(t′)/φ(t), and induces a projective projection with the same fibre size. Set

    C=gcd(K,K′)=gcd(K,(m−1)/4),
    R=A′_C ∪ K′(A′_C)⁻¹,     W=|A′_{K′} ∩ π⁻¹ A_K|.

The gcd identity follows from K′−K=t(m−1)/4, gcd(t,K)=1. Under a simultaneous miss the two true measures satisfy

    Σ_{χ odd on G} √(μ(χ) μ′(χ∘π)) ≥ (2|R|−W)₊ / √(eDD′).       (3)

Indeed f′ and f∘π have the same sign on both lifts of every class of R: the shared divisor a|C reduces literally, and K′/a reduces to K/a. Each other overlapping class can cost at most one negative sign. Thus their normalized inner product is at least (2|R|−W)/√(eDD′). The pullback has normalized spectral weights μ at exactly the inflated characters and zero elsewhere, so Plancherel and the triangle inequality give (3). No identification or renormalization of the projected measure is valid here. The left side is concave in the two measures, so this is still a convex feasibility condition.

**Strict cut even on two true misses.** For p=73 take t=3,t′=27. The boxes are 19 and 25. At 27 the residues 1,5,25 are projectively distinct and give a miss; D=1, D′=3, e=9, C=1, |R|=2, W=3. Thus μ′ at the inflated mod-3 character must be ≥1/27. The following local substitute assigns it **zero**, while passing even the full Gram and leakage tests at 27. In terms of z=χ′(5)=exp(iθ), x=cos θ, take

    ν′(χ′)=((1+2x)²+cos 3θ)/27 = (1+x)(1+4x²)/27.

The element 5 has order 18 (5⁹=−1, 5⁶=19 mod 27); z runs over the nine roots of z⁹=−1, and z=−1 is the inflated character. The first square divided by 27 is precisely the true spectral measure. The added cosine changes none of the moments z^j for |j|≤2 by orthogonality, including total mass. Nonnegativity is manifest. For x≤0 the numerator is ≤5; for x>0 it is at most (1+.94)(1+4·.94²)<9 since cos(π/9)<.94 (degree-four Taylor upper bound at 3.14159/9). This respects the cap 3/9. Hence even with the actual fixed signs, (3) is not implied by *all* separate block tests. This is a cut on measures, **not** infeasibility: the true measures attain equality here.

The price is severe: |R|≤2τ((m−1)/4), e≥φ(m), and a row with W≥2|R| gives no constraint this way. For this A-to-A comparison, C only uses primes up to the relative level jump. One possible gain is to keep the separate signed tests from other translated overlaps, rather than take W for the entire uncontrolled error.

## 6. Screens and decision

Replay from repository root:

```
(ulimit -v 900000; timeout 25 uv run --offline --no-project python scripts/z103_fourier.py) | diff -u data/z103/fourier/checks.txt -
```

Exact Python integer/Fraction arithmetic, one engine, no independent review. The log tables are obtained by powering; every cos(πa/h), 0≤a≤h, is bounded above by the degree-20 Taylor polynomial at 3.14159265 a/h (monotonicity then alternating remainder), rounded up to 10⁻⁸. Lower bounds use the negative of the supplementary upper bound. The `base` control is a strict equal-weight original singleton conflict, `leak` a strict equal-weight (1) conflict when no base certificate was found. Only charts A,I at primes t≡3 (4) through 67, coprime to the input, using the whole K. No claim of optimal search. At 3466849/43 the z99 base conflict reproduces (D=14, sum D_q=53); at 73/3 on A the single generator 19≡1 gives a genuine miss with the point mass on the only odd character.

| screen (`data/z58/screens`) | result for this sufficient test |
|---|---|
| F1 odd squares | At coprime rows reciprocity gives all positive labels also for odd squares (Jacobi instead of Legendre), so a true miss and genuine measure. The replay checks nine. Noncoprime rows are excluded. |
| F2 C-even / 8 | All 12 R₈ controls separate at numerator **four**. The charts, mod-8 condition on 2 and priced occurrences depend on 4. No implication for C-even, and no supply argument applicable to 8/131 or 8/241. |
| F3 composites | The identity in §1 works even there. 268 base, 9 more by leakage, 8 undecided of 285. At 4545 only an I rescue is reported, not Type II. |
| F4 restricted zeros | All 14 (★) and 38 𝔊* prime zeros separate, one in each list (1726201) by leakage, the rest by base. Also 193,2521,66529,3361, the four PC misses and the large-gap control in the replay. These are ordinary ES, not rescues within the failed restriction. |

**Decision (Assessment).** No p-average, error term, signed detour or multiplicity gain (B3, B6). The abstract PSD implication is numerator-blind; the arithmetic inputs must not be. There is no reason to expect the finite list of rows to suffice (B1, T1/B5), nor may one reuse an unpaid subgroup, arbitrary label supply or a one-way walk as a signed ratio (`notes/z84/SUMPROD_EXPAND.md` §4, `BUDGET_MULTI.md` §§2–3, `notes/z83/ES_JUGULAR.md` §§1–2; B4). If arbitrary binary super-axes are allowed, checking for some conflict is vacuous as a mechanism: a known opposite pair can be cancelled to coprime u,v with uv|K; the four-point subbox {1,u,v,uv} has D≤3 and each deletion size 2 if neither projects to 1, but Re χ(u)+Re χ(v)=0. Otherwise one axis already equals −1. This uses a restricted set of products, not the full divisor set of uv; the same translate proof applies. Conversely every conflict forces a hit. It is the selection, not duality, that is missing.

**Falsifiable pivot.** For the proper small-block approach, §3 rules out a universal local incompatibility lemma from a long isolated hit, even with exact two-column upper bounds and arbitrary weights. It does not construct an all-window survivor. To reach fixed p one would need to show that at least one actual row has *other* structure, e.g. a quantitative overlap/phase conflict of (1). The next sharp test for (3): find two actual rows where each *proper* system with leakage and actual signs is feasible but the maximum affinity of their feasible sets falls below its required lower bound. If a disjoint-kernel bound or an explicit local construction always attains that threshold, drop this version. Cutting a spurious measure at two misses is not this step. Merely agreeing on factors is falsified as a source of joint infeasibility by §4; assuming a common μ has no justification. No arithmetic pressure at every hard p is proved here (B2).
