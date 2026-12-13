## §0

Result: The two joint separations are between relaxations at programmed examples with L/a≡−a: (5) has an occupancy and parity shortcut (§8), §10's uniform certificate collapses to single-window energy, and fibre parity (§11) detects any strict gain on boxes with feasible proper systems once their divisor images are known. R3: a mod-2 trace detects strict subbox hits as a polynomial, but its global totals can cancel; a shared split on reciprocal levels forces the old p+1 line. No universal forcing mechanism.  Label: PROVED (finite Fourier analysis, Dirichlet for realising families, Sion for optional dual formula); strict-subbox lists at 2521 and 3361 CERTIFIED (Python and independent Opus counts, §15); 3361 / II₁-zero statements CERTIFIED (inline finite check and `scripts/z103_fourier_parity.py`; rel. `notes/z84/GEOM_LATTICE.md` §7.2 census).
Scope: One actual window or specified pair of windows at a fixed prime. No assertion that some window separates at every prime, no new uniform ES coverage.
Review: Cross-lab Claude Opus ACCEPT, scopes in `data/z103/xreview/`: §§1–6 at aef5b53c2 (`70ac7b4b0:REVIEW_FOURIER_OPUS.md`); §§7–8 at d505d69f0 (`dd184a045:REVIEW_FOURIER_R2_OPUS.md`); §§9–10 at 0a16be139 (`65b0d3a8d:REVIEW_FOURIER_R2B_OPUS.md`). §§11–13 at b3c89aaf8 (`de7b285f5:REVIEW_FOURIER_R2C_OPUS.md`). §§14–15 at 59d65a0f6 (`b208e2299:REVIEW_FOURIER_R3A_OPUS.md`). §§16–17 at 4251130bf (`828651a79:REVIEW_FOURIER_R3B_OPUS.md`, including the correction of R3a optional item O1).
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

**A genuine separation by (1).** At p=8089≡529 (840), t=59, the *whole* A=3·7·97, with 7=3⁵ and 97=−3⁶ modulo 59, ord(3)=29. Invert the last axis. This is the s=3 case above. All D_q=H_q=4, D=7; the three required real parts sum to 12/7. But three unit phases of product −1 have real sum ≤3/2: for the first two angles α,β the sum is ≤2z−(2z²−1) with z=|cos((α+β)/2)|. Thus the strengthened singleton tests alone separate. In the §2 cube H_q=D_q=2^{s−1} (the only extra representation from the complementary word duplicates the two edges through the identified corner), so leakage pins each real moment to 2^{s−1}/D. The real-sum contradiction from the product alone is special to s=3: for s≥4 equal phases exp(iπ/s) have larger sum. This example illustrates the distinction, not a way to supply such a relation without knowing it. The replay uses the maximum over odd characters directly.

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

**Hostile reading.** This last example also exposes a limit. In fact p≡−127 mod 73⁵ already forces σ_73=+1 by reciprocity and the order 21 above. Thus A_127 actually hits and the chosen I_23 subbox actually misses (not a claim about the whole I_23). The power identities themselves give the shorter direct tests: multiplying 193 by 73⁴ at the first row already pays for the actual signs. The second row's rejected lift would be opposite to 2². The weighted tests do separate without asking for these pairs, but this programmed family is not evidence that the bit method beats checking orientations. In fact if all actual labels are supplied, feasibility of the separate systems implies joint feasibility under mere equality of labels (take their product of feasible sets); hiding and then propagating the labels cannot improve this. One needs an arithmetic constraint on the *measures or overlap patterns*, not equality of known bits, to gain more than a local test. Compare z99 §4 and `notes/z92/COVER.md` §6 on the distinction between label consistency and occupancy.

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

Exact Python integer/Fraction arithmetic. Opus R1 review cited in §0: byte-identical replay, independent residue computations and float maxima on the worked separations, not a second full screen engine. The log tables are obtained by powering; every cos(πa/h), 0≤a≤h, is bounded above by the degree-20 Taylor polynomial at 3.14159265 a/h (monotonicity then alternating remainder), rounded up to 10⁻⁸. Lower bounds use the negative of the supplementary upper bound. The `base` control is a strict equal-weight original singleton conflict, `leak` a strict equal-weight (1) conflict when no base certificate was found. Only charts A,I at primes t≡3 (4) through 67, coprime to the input, using the whole K. No claim of optimal search. At 3466849/43 the z99 base conflict reproduces (D=14, sum D_q=53); at 73/3 on A the single generator 19≡1 gives a genuine miss with the point mass on the only odd character.

| screen (`data/z58/screens`) | result for this sufficient test |
|---|---|
| F1 odd squares | At coprime rows reciprocity gives all positive labels also for odd squares (Jacobi instead of Legendre), so a true miss and genuine measure. The replay checks nine. Noncoprime rows are excluded. |
| F2 C-even / 8 | All 12 R₈ controls separate at numerator **four**. The charts, mod-8 condition on 2 and priced occurrences depend on 4. No implication for C-even, and no supply argument applicable to 8/131 or 8/241. |
| F3 composites | The identity in §1 works even there. 268 base, 9 more by leakage, 8 undecided of 285. At 4545 only an I rescue is reported, not Type II. |
| F4 restricted zeros | All 14 (★) and 38 𝔊* prime zeros separate, one in each list (1726201) by leakage, the rest by base. Also 193,2521,66529,3361, the four PC misses and the large-gap control in the replay. These are ordinary ES, not rescues within the failed restriction. |

**Decision (Assessment).** No p-average, error term, signed detour or multiplicity gain (B3, B6). The abstract PSD implication is numerator-blind; the arithmetic inputs must not be. There is no reason to expect the finite list of rows to suffice (B1, T1/B5), nor may one reuse an unpaid subgroup, arbitrary label supply or a one-way walk as a signed ratio (`notes/z84/SUMPROD_EXPAND.md` §4, `BUDGET_MULTI.md` §§2–3, `notes/z83/ES_JUGULAR.md` §§1–2; B4). If arbitrary binary super-axes are allowed, checking for some conflict is vacuous as a mechanism: a known opposite pair can be cancelled to coprime u,v with uv|K; the four-point subbox {1,u,v,uv} has D≤3 and each deletion size 2 if neither projects to 1, but Re χ(u)+Re χ(v)=0. Otherwise one axis already equals −1. This uses a restricted set of products, not the full divisor set of uv; the same translate proof applies. Conversely every conflict forces a hit. It is the selection, not duality, that is missing.

**Falsifiable pivot.** For the proper small-block approach, §3 rules out a universal local incompatibility lemma from a long isolated hit, even with exact two-column upper bounds and arbitrary weights. It does not construct an all-window survivor. To reach fixed p one would need to show that at least one actual row has *other* structure, e.g. a quantitative overlap/phase conflict of (1). The first sharp test for (3) was to find two actual rows where each *proper* system with leakage and actual signs is feasible but the maximum affinity of their feasible sets falls below its required lower bound. Cutting a spurious measure at two misses is not this step. R2 answers yes below. Merely agreeing on factors is falsified as a source of joint infeasibility by §4; assuming a common μ has no justification. No arithmetic pressure at every hard p is proved here (B2).

## 7. R2 — strict joint infeasibility on two whole boxes (PROVED)

**Proper** here means §1 for every divisor B strictly smaller than the tested box, all coefficients, the atom cap, and the isolated-row diagonal improvement, including both bounds (1). It does not impose complementation parity, an orientation table or an actual underlying f. On a true miss these additional requirements also hold. We separate *all* pairs of measures under the indicated relaxation, not the particular pair obtained by a solver.

**Dual.** Let X,Y be the two nonempty sets of admissible measures, and write Iχ=χ∘π. The maximum left side of (3) equals

    inf_{wχ>0} ½ [ max_{μ∈X} Σ wχ μχ + max_{ν∈Y} Σ ν_{Iχ}/wχ ].        (4)

AM–GM gives the pointwise infimum even when one entry is zero (by limits). Sion minimax applies: the product X×Y is compact convex, weights range over the open positive orthant, and the pay-off is continuous, affine in the measures and convex in the weights. This equality is not needed to certify strict separation; upper bounds at any weights suffice. The following separator uses only an exact zero, not a numerically delicate optimum.

**Saturation certificate.** Let U be generated by those single prime occurrences q in the upper box with D′_q=D′ and singleton block proper. Then ν must be supported on characters trivial on U: the two equal coefficients already force E Re χ′(q)≥1. If −1∈πU, *every* inflated odd character has zero mass. Thus

    −1 ∈ πU   and   2|R| > W                                  (5)

force a hit. For example at prime t just one generator of U nonsquare mod t suffices for the first condition by cyclicity. Only the original singleton lower bound is needed, not leakage or multi-column blocks. This is a projective occupancy and subgroup test, not a request for a paying divisor ratio. Taking w constant equal to the positive right side in (3) gives a strict dual bound half that value. There is no equality assumed between μ and ν.

**Exact example.** Put

    p = 4585020228792557975722911409 ≡ 289 (840),   t = 43,  t′ = 77787 = 43·1809,
    a = 113,  b = 151,  d = 67177814991393043071601,
    q = 672949,  r = 198225751771.

All six displayed numbers p,a,b,d,q,r are primes. The *entire* additive boxes are K=abd, K′=a²q²r. Here C=a. The following checks are short enough to do from the residues alone.

* Below, x=21 has order 7; (a,b,d) reduce to (−x³,−x,−x²). Invert a, giving the three axes −x⁴,−x,−x². Every proper subcube projects injectively and the whole cube covers the order-seven projective subgroup. So D=7, D_B=2^{3−k} for k=1,2 axes in B, and all isolation counts are zero for B>1. Take μ uniform over the 18 odd characters nontrivial on ⟨x⟩, below the cap 7/21. On a k-face, with s the alternating sign vector of its vertices, M_B=(7 Id−ss*)/6 by character orthogonality. Since s is perpendicular to constants, 7/6≥8/7 and 2^k<7, every proper test passes. Inversion only permutes indices. There is no opposite pair on a strict subbox.
* Above, q≡r≡−1 mod 43 and q≡r≡1 mod 1809. Thus q has order two mod t′ but is not −1 there. The six actual classes are a^i q^j, 0≤i≤2, 0≤j≤1. They are projectively distinct: reduction mod 43 first fixes i, then the two q-powers are distinct even modulo sign upstairs. This is a genuine miss, so all tests pass, even the full one. Deleting one q leaves all six classes. Hence (5)'s spectral annihilation holds for **every** upper feasible ν.
* All six project to the lower support, W=6; 1,a,K′,K′/a give four different upper projective classes, so |R|=4. As e=1188, (3) requires squared affinity ≥1/12474, whereas its maximum is zero. The actual lower hit is a+bd≡0 mod 43. In contrast at 73/3,27 the maximum is at least the required value and the true measures are feasible; §5 only excludes an alternative.

Replay `(ulimit -v 900000; timeout 12 uv run --offline --no-project python -B scripts/z103_fourier_lp.py)` (output `data/z103/fourier/joint.txt`). Opus R2: byte-identical replay and independent example checks (incl. SymPy primality checks). Lane engine: recursive Lucas witnesses plus trial division, residue-set operations, and independent-of-the-formula Fraction Schur complements on all 7 and 17 proper blocks with the specified measures. No floating optimization is part of the proof.

## 8. R2 — scope, unbounded proper tests, and the shortcut (PROVED)

**Unbounded lower dimension.** For any odd s≥3 put H₀=2^s−1. Choose a prime t≡3 mod 4 with H₀|t−1 by CRT and Dirichlet, and x of order H₀. Choose s distinct prime factors >7 by Dirichlet to realise −x^{2^i}, 0≤i<s, **inverting** the last residue, whose prime we call a. Write L for their product. Choose m=4a+1 (skip the a-class 4a=−1 mod t if necessary by using m=4ac+1 with c=1 or 2), and a new prime q>7 with q≡−1 mod t, q≡1 mod m. Put L′=a²q³, t′=mt. Exclude primes dividing t′ from the corresponding upper box (a is automatically coprime to m). Choose p≡1 (840), p≡−t mod L, p≡−t′ mod L′ by CRT and Dirichlet. These coprime-to-the-modulus prescriptions agree at the common factor a. They pay both subboxes, with no restriction on the other factors. This claims infinitely many actual hard primes for each s, **not** the whole-box identities of §7 for all s.

In this subbox version C=gcd(L,L′)=a and L≡L′≡−a² mod t by construction (thus a+L/a≡0), so (3) holds with L,L′ substituted for K,K′: agreement of the products mod t and common divisors is all its proof uses. The same six upper classes work because a has projective order H₀. Below, binary exponents cover [0,H₀] after inversion, injectively on any proper subcube. Uniformity over odd characters nontrivial on ⟨x⟩ respects the cap H₀/h (mass H₀/(h(H₀−1)) per allowed character). It gives M_B=(H₀ Id−ss*)/(H₀−1) with s here denoting the alternating vector. For k≥1 axes in a proper block the constant eigenvalue H₀/(H₀−1) exceeds 2^s/H₀; the other eigenvalues are nonnegative since 2^k≤H₀. This passes leakage, as well as (1) including its upper bound. Yet (5) holds and forces joint infeasibility. So the small-block obstruction is not limited to §3's fraction of the dimension. The cap and all tests refer to the paid subboxes L,L′ only.

**Why this is not a universal mechanism.** At the examples even the odd-D complementation shortcut of §3 works: L/a≡−a. More generally the exact zero in (5) has a short *direct* explanation. Suppose the upper box really misses. Each saturated q preserves the actual upper support, since even the smaller box contains a representative in each projective class and its product by q still lies in the full box. So U preserves the actual support. Choose u∈U projecting to −1. Its action on the W overlapping projective classes is a permutation. If 2|R|>W then R meets uR. The two upper positive representatives involved reduce to opposite lower residues among d,L/d with d|C, since their upper orientation is unique. This is a valid forcing proof with no prior pair selected, but no better than an occupancy argument once the subgroup has been paid.

If moreover the lower proper tests pass and C<L, this already requires a **unitary** divisor a|C with L/a≡−a. Indeed no strict subbox can hit (two opposite columns violate its PSD test). The pair cannot then be from the same half of d,L/d, as ratios in either half are ratios in C. For a pair d,L/f with d,f|C, after cancellation every prime exponent in their ratio must have full absolute value, else it fits a strict subbox. Thus v(d)+v(f) is zero or twice v(L) at each prime, forcing d=f=a and gcd(a,L/a)=1. This is the tied divisor again. In particular programming such a lift, as in the constructed examples, does not supply a solution at an arbitrary p. The independent next test is a **nonzero** upper inflation budget and genuine joint incompatibility, preferably with no appeal to a preselected complementary class.

**A price for perturbing (5) (PROVED, scoped).** For a word of upper proper singleton generators with integer exponents n_q and product reducing to −1 at t, put r_q=D′−2D′_q+H′_q (here H′_q denotes the overlap in (1)). The triangle inequality in L²(ν), telescoping products of unit phases, gives

    affinity² ≤ ν(inflated) ≤ (Σ_q |n_q| √r_q)²/(2D′).

Indeed ‖1−χ′(q)‖²≤2r_q/D′ by (1), and the word contributes 4 at each inflated character. If any used r_q is positive the displayed budget is at least 1/(2D′). To contradict (3) by **this bound alone**, one therefore needs D<8τ(j)²/e with j=(m−1)/4, since 2|R|−W≤|R|≤2τ(j). This also holds for the aligned subboxes above (C|j). In particular **D≤17**. To see the absolute constant, τ(j)^5/j²≤16·(32/9)·(32/25): on prime powers the only local maxima exceeding one are at 2³,3,5 by the ratio of successive terms. Likewise φ(m)^5/m⁴≥32/81 for odd m, with loss only at 3. Since e≥φ(m) and m>4j we obtain (8τ(j)²/e)^5<1073741824/625<18^5. This does not lower-bound the attainable affinity, or limit stronger dual certificates using the distribution within the inflated modes.

## 9. R2b — one cross spectrum, several translations (PROVED)

**A matrix test.** Keep the projection of §5, using boxes L,L′ with L′≡L (t). For s in G let

    Z(s) = ½ Σ_{g∈G′} f(π(g)s) f′(g) = √(eDD′) Σ_{χ odd} ηχ χ(s).

Plancherel gives **one** η for all shifts. For every odd χ the matrix with diagonal μχ, ν_{Iχ} and off-diagonal ηχ and its conjugate is PSD: take the outer product of the two normalized Fourier amplitudes, with ν the upper probability. We relax rank one to PSD. Conjugate frequencies are paired. Also Z(s)=Z(1/s) by complementing in both boxes. A shift imposes the lower bound 2r_s−W_s whenever W_s projective upper classes contribute and r_s of them are forced to align in sign. For example take C=gcd(L,L′). If v|L/C and s=v mod t satisfies s²=1 then every class of R from §5 aligns: d|C maps to vd and L′/d maps to L/(vd) after reduction. This uses actual paid occurrences. If R fills the upper support then Z(s)=D′ exactly.

For nonnegative weights summing to one on the selected shifts set F(χ)=Σ w_s χ(s). Matrix positivity and Cauchy give

    (Σ w_s (2r_s−W_s))₊² ≤ eDD′ Σ ν_{Iχ}|F(χ)|².             (6)

Here is a useful **additional arithmetic constraint** not imposed on arbitrary local PSD measures. If the upper projective divisor map is injective, then

    eD′ ν_{Iχ} = |P(χ)|²/h,      P(χ)=∏_{q^b∥L′} Σ_{i=0}^b χ(q)^i.

Indeed every upper divisor appears once in its positive lift. No lower support or orientation information is needed for this identity. In (6) only the one weighted second moment is needed; in particular this is a necessary mixed test with upper energy supplied, **not** a claim that the original proper-block inequalities alone determine ν. Define E=Σ |F P|²/h. The sufficient test (Σ w_s (2r_s−W_s))₊²>τ(L)E needs **no D at all**. Below we even replace W_s by D′ in this forcing step.

**Actual two-shift example.** Use the two whole A rows

    p = 22071059353921 ≡ 361 (840),     t = 355,    t′ = 1063330435 = 2995297 t,
    L = a c v b,   L′ = a c q,    (a,c,v,b,q) = (41,761,569,310801,176854289).

These are primes p,a,c,v,b,q. Write x=91, y=214 modulo 355. They have orders 7 and 2, and −1 is outside ⟨x,y⟩. The residues are

    (a,c,v,b,q) = (−y x^(−2), −y x, y, −y x⁴, −x⁴).

The upper projective map is injective. C=ac and R fills all eight classes. **Both shifts 1,y therefore need Z=8.** Give them equal weights, so only χ(y)=+1 survives. For z=χ(x), on this sector |P|=|(1−z)(1−z²)(1−z⁴)|, using inversion for the a factor. The square is 7 for z≠1, since ±1,±2,±4 exhaust the nonzero exponents, and zero otherwise. The 14 choices of χ(y),z have equal multiplicity on the odd characters (character extension, or orthogonality). Thus E=6·7/14=3. But 16·3<8². This separates from **every** lower probability, even dropping its local conditions. It is not a zero of the upper inflated mass: the upper singletons are not saturated and E>0. This computation uses only factor phases on seven projected modes, not a comparison of full and projective support sizes.

**Why simultaneous? Exact primal witnesses for the separate tests.** The lower projected support has D=14, even. After inverting a the three non-v generators have exponents 1,2,4, each with tag −y. Their binary sums cover all of ⟨x⟩ and v supplies both y-layers. Every proper block projects injectively (without v the two endpoint tags differ), and all isolated counts on nonempty blocks vanish. The upper is a genuine miss. Use its true ν throughout. The following lower μ passes *all* proper PSD tests with leakage. Give its moments at y^i x^j for i=0,1 and j=0,1,2,3 by the array

    (1/11) [ 11   2   0  −3 ]
           [  4  −2  −2  −2 ].

Use symmetry in j, Fourier inversion on the group of order 14 and uniform splitting within each frequency fibre. If p_{ε,j} is the resulting probability for χ(y)=ε, z=exp(2πij/7), then p_{ε,j} is the sum of the two rows (second multiplied by ε), with column weights 1 and 2cos(2πlj/7) for columns l=1,2,3, divided by 14. They are positive; uniform splitting among ten lifts respects the cap 14/140. Each of the two translations **separately** has maximum Z, under the cross PSD constraint with these same marginals,

    Σ_{ε,j} √p_{ε,j} · |(1−ε z)(1−ε z²)(1−z⁴)| > 8.18.

This follows from the normalization above by matching each cross phase to the selected shift (real signs here). Scale down to attain 8. The same η cannot do both by (6). In particular (3) passes, even with exact upper ν, and odd-size complementation cannot account for this separation.

Exact replay `(ulimit -v 900000; timeout 12 uv run --offline --no-project python -B scripts/z103_fourier_mixed.py)`, output `data/z103/fourier/mixed.txt`. Opus R2b: byte-identical replay, independent arithmetic, float PSD and explicit character checks. Lane engine: Lucas + trial, all 15 lower proper matrices by rational Schur complements, spectral masses and scalar lower bound by the §6 rational cosine enclosures, rounding square roots down with integer square root. The upper pass uses projective injectivity, not numerical optimization. The lower overlap upper bound in (1) is vacuous (H_q=D). The script derives E=3 using the stated root identity rather than numerically summing energies.

## 10. R2b — simultaneous obstruction invisible on all short translations (PROVED)

There is an unbounded-size version of §9. Take k≥3 and replace y by the product of k independent positive-Jacobi involutions y_i in G, independent also of −1 and x of order 7. For example take t=43 times k distinct primes 1 mod 4, with x supported at 43 and each y_i equal to −1 at just the corresponding extra prime. Let Y=⟨y_i⟩. Use the same three lower residues a,c,b as in §9, and replace v by the product of k primes v_i reducing to y_i. Take L=acbv and L′=acq with q reducing to −x⁴. All actual prime factors can be chosen distinct >7 by Dirichlet: choose the lower primes first; take m prime 1 mod 4ac larger than t and 2ac(ac+1), additionally require q≡ac+1 mod m. The eight upper divisors project injectively already modulo m up to sign. As in §8 choose p≡1 (840), p≡−t mod L, p≡−mt mod L′ by CRT and Dirichlet. Both paid subboxes have the same product modulo t. This makes no assertion about the other factors at either level.

Then D=7·2^k, again even. All proper subcubes are injective: if all three x-axes are present the only possible x collision is between the empty and full choices, whose y-tags differ by the product of **all** y_i. Thus the complement of any nonempty proper block is also injective and leakage isolation vanishes. Every s in Y is a paid shift requiring Z(s)=8. Averaging over the two shifts 1,y still gives E=3, which no longer suffices. Instead use the uniform average over **all** of Y, giving E=6/2^k and τ(L)E=48.

**Short-shift feasibility.** For all s involving strictly fewer than k/2 of the y_i, there is a *single* common η attaining all their required values 8 with proper local measures and exact upper ν. Let H(s) be +1 there, −1 on their translates by y, zero on the middle layer. Its character expansion H=Σ h_ρ ρ on Y has support on ρ(y)=−1, with 0<Σ h_ρ²≤1. Lift the §9 lower measure from (ε,z) to (ρ,z), ε=ρ(y), by these rules, then split uniformly on lifts:

1. ε=+1 goes to the trivial ρ.
2. ε=−1, z=1 has mass β=17/154 from the array. Split this equally over the k individual coordinate characters.
3. ε=−1, z≠1 splits proportionally to h_ρ².

The cap holds because there are D frequency fibres of equal size. To check a block with l involution axes and b₀ of the three other axes, restrict to characters trivial on the l selected involutions, discarding a PSD contribution. Their Gram has an all-ones tensor factor on these l axes; the remaining unnormalized Gram must dominate 8/(7·2^{l+b₀}) times J. If l=0 this is exactly §9. If l≥1 and b₀<3, retain just rule 1: the §9 test including v projected onto its constant direction gives precisely the required bound at l=1, hence also for larger l. If b₀=3 and l≥1 (l=0 is §9), then l<k. Rule 2 contributes β(k−l)/k times J since those surviving characters take value +1 on all three marked axes. This suffices since 2^l(k−l)/k≥4/3 and β≥3/28.

Finally lift the §9 cross coefficients that attain Z(1)=8. Equivalently work with their sums over frequency fibres including the √(eDD′) normalization. A fibre at (ρ,z) has available absolute coefficient √p_{ρ,z} |P(ρ,z)| as in §9. Keep the ε=+ part on the trivial character; the ε=− part at z=1 vanishes because P=0. For the other ε=− coefficients multiply each by h_ρ. This is within the available size by rule 3 and Parseval. Split uniformly within each fibre. The resulting Z on Y is the old plus contribution plus H(s) times the old minus contribution, hence equals 8 on the whole short ball. The claim concerns the stated translated-overlap relaxation, not the existence of an actual lower f or feasibility with additional constraints on its Fourier phases.

**Sharp cost and hostile check.** For any weights on Y, E=6Σ w_s². Indeed for either ε the average |P|² over z is 6: after replacing the inverted factor by its inverse inside the absolute value, the polynomial (1−ε z)(1−ε z²)(1−z⁴) has its two extreme terms cancel mod z⁷−1, leaving six distinct coefficients ±1. Apply Parseval on Y. Thus the τ(L) version of (6) requires support **strictly larger than 3·2^k/4**, and (6) itself requires more than 21·2^k/32. This is a cost for the specified averaging certificate, not an optimality claim over all PSD duals.

Conversely, on the uniform average F projects to the characters trivial on Y, and FP is exactly the *lower* divisor polynomial divided by 2^k: on that sector q and b have the same phase, off it one of the v_i factors vanishes. Thus this instance of the mixed bound reduces to a single-window signed energy inequality after the product is collapsed. It is not a new supply theorem. Also L/a≡−a here, so one can exhibit a pair in hindsight. The test itself needs neither a chosen a nor the lower orientation table: take the common factor C, admissible involution translations and the seven-mode calculation. The examples distinguish the PSD relaxations even with actual known labels and even D; they do not prove this test is easier than a direct search. A sharper next test would have to survive removing this compression, e.g. by using genuinely private upper factors and paying for uncontrolled projected overlaps.

## 11. R2c — an on-input criterion, and a hard limit on the requested strict gain (PROVED)

There is a stronger parity test than the odd-D shortcut. It does not choose an oriented pair, build its sign table, or require projective coverage. It also **subsumes** all strict joint gains over the complete proper systems as decisions about existence of a hit, even with arbitrarily many private upper factors and intervening carries.

Write H=P×O with P the Sylow 2-subgroup and O the odd-order part. Let ℓ be the class of L, and count the distinct projective divisor images D(y) in each fibre y×O, y∈P. If the total Jacobi label of L is negative, then

    #{projective classes of complementary hits}
      = Σ_{y∈P : y²=ℓ_P} (D(y) mod 2).                         (7)

A complementary hit means d,L/d opposite, not necessarily coprime here. The map g↦ℓ/g preserves the projected divisor set. It preserves exactly the indicated ambient fibres and has exactly **one** possible fixed point in each, since squaring on O is bijective. Thus a fibre contains that point iff its occupied size is odd. At such a point d and L/d are projectively equal and have opposite Jacobi labels, hence are opposite modulo t. With positive total label there is no complementary hit. There are at most |H[2]|=2^{ω(t)−1} candidate fibres: the Jacobi character splits G as ⟨−1⟩ times its kernel, and an odd prime power has exactly two square roots of one. This count does not put a small bound on the cost of obtaining D(y). On the group level the projection is minimal for separating possible fixed points: the kernel of any projection injective on H[2] has odd order, hence is contained in O.

**Completeness relative to proper tests.** Suppose a box L passes every proper test. If u,v|L are opposite, the absolute valuation differences must equal the full valuations of L at *every* prime: otherwise cancelling their gcd gives two opposite columns in a strict divisor block, impossible. Hence uv=L, gcd(u,v)=1 and the total label is negative. So (7) detects the hit, even when D is even. Each hit class has just two divisor representatives: any further representative is opposite to one of the first two, so would have to be its exact complement. In §§9–10 the support is Y×⟨x⟩ with all |Y| relevant fibres of size seven. Thus even D avoids the original shortcut but not (7).

In particular, for **any sound simultaneous necessary condition for misses** on actual boxes, if all separate proper systems are feasible yet the joint condition fails, (7) already pays on at least one of those boxes. Otherwise all boxes really miss and the actual arithmetic realizes the necessary condition. The converse is not asserted. This is a decision criterion, not a proof that joint methods cannot force a hit more cheaply or without computing the counts.

**Whole windows cannot give that strict gain everywhere.** The I box has positive total label (4K≡1 mod t), hence never gives such a gain on its own. For the whole A box a complementary pair b,d gives b+d=ft, p=4bd−t, so pf+b+d=4fbd: precisely the e=1 Type II criterion II₁ (`notes/z84/GEOM_LATTICE.md` §2, including its non-normalized convention). CERTIFIED: at 3361≡1 (840) this fails, as at the other 26 recorded Mordell II₁ zeros through 10¹¹ (rel. §7.2 there). For a direct check at 3361 (inline, replayed and widened by Opus R2c, also scripted in §15), order b≤d; p≥(4b−2)d gives b≤29. For each b from 1 to 29 and d from b to ⌊3361/(4b−2)⌋, discarding 4bd≤3361, none has (4bd−3361)|(b+d). Thus at this prime no collection of whole A and I rows, all passing proper tests, can yield a genuine joint contradiction, regardless of the added private information. This does **not** preclude a proper test paying by itself (indeed §6), or a gain using subboxes. For L=K/e the corresponding complementary identities are pf+b+d=4efbd on A and 4ebd=pt+1, t|b+d on I; the latter needs (e/p)=−1 by §4 reciprocity. Selection of e matters.

## 12. R2c — trying genuinely private factors (PROVED, scoped)

**What survives eliminating the lower moments?** Fix one lower box passing all proper tests. Give it any number of upper boxes that really miss, each with its true spectrum and arbitrary factors outside the common part. Use the §9 lower bounds from the aligned classes R for shifts s=v, v|L/C, v²≡1 mod t. The residues prescribing positive lower signs are then

    v d, L/(v d)    for d|C,   C=gcd(L,L′).

If (7)'s fixed classes are not met already by some d|C on some comparison, then **all** these translated overlaps admit common cross spectra, if only the probability, cap and cross PSD (not lower proper PSD) are imposed on the lower side. In particular (6) cannot win. Indeed v²=1 implies that a fixed class of vd or of its complement requires an already fixed d. In the case of positive total label there is no hit under proper feasibility. Otherwise every nonfixed occupied class has a unique positive lift, because any opposite pair would be complementary. Use these lifts, extend arbitrarily over the remaining occupied classes, and form a lower signed indicator. It has the cap and realizes all forced alignments. Take its cross spectra with the true upper functions, including simultaneous PSD across the upper functions if requested. To keep even the symmetry Z(s)=Z(1/s), average this feasible system with the one using the reflected lower function g↦f(L/g); reflection gives the same values off the fixed classes and inverts the shift by upper complement symmetry. This works even if the *number* of nonaligned upper contributions is huge, and uses no bound on their phases. If it is the upper row that hits despite its proper tests, apply §11 to that row instead.

Consequently, when the upper rows really miss, with these masks any private-factor win by (6) still needs a unitary d|C with L/d≡−d, even far from saturation. On aligned subboxes of nested A rows, t′=(4j+1)t, we have C|j; the carry in L′=L+r t satisfies C|r. More explicitly if K=eL, K′=e′L′, then e′=e+s t and j=e r+s L+s r t. So the target obeys t|p+4ed² and d|j. With j=1 this is already the b=1 line (`B1_LINE.md`), not a new supply of residues from the private primes. On the same nested I chart the carry formula has pj instead of j (C is coprime to p); on a mixed chart C divides tt′−1. None of these transfers a divisor to a nonmatching modulus for free.

**Retaining the lower proper systems.** The arbitrary extension in that argument need not pass the lower PSD tests. Here is a stronger completion lemma and its sharp risk. Let X be the occupied fixed classes of a negative-label lower box passing the proper tests. Put f₀ equal to the genuine signed lifts off X and zero on X. Its odd spectral subprobability μ₀=|f̂₀|²/(2D|G|) has mass 1−|X|/D. If a feasible proper μ dominates μ₀ **atom by atom**, then any number of the above true-miss upper rows with no forced lower point in X also pass the joint test, now with *all* lower proper inequalities. Use f₀ to define the cross spectra; unresolved entries contribute zero, so the overlap lower bounds still hold. At each frequency add the unused μ−μ₀ to the lower diagonal of the Gram matrix. This leaves it PSD even for simultaneous comparisons over a common lift (one may pull all functions to the lcm of the moduli). This completion is for the translated bounds and spectral matrix constraints, not arbitrary integer constraints on correlation values or a common underlying lower indicator.

**The lemma applies throughout the even-D families §§9–10** (k=1 or k≥3), whatever genuine private true-miss upper rows one adds **provided their forced lower points avoid X**. Here X is one coset of Y, and μ₀ has mass 6/7 uniform over ρ trivial, z≠1, spreading uniformly on ambient lifts. To see it, the full lower signed divisor histogram on the projective coordinates is the unambiguous lift on each nonfixed class, and cancels at each fixed class (16 words on 14 classes for k=1; in general there are 8·2^k words on 7·2^k classes, one duplicate per y-layer). Its Fourier polynomial vanishes for ρ nontrivial; for trivial ρ its squared modulus is 2^{2k}·7 at each z≠1 and zero at z=1. Normalizing gives the claim. Complete by putting mass 1/(7k) on each individual coordinate character ρ with z=1, again splitting over lifts. This respects the cap. In the §10 block notation, for l≥1 and b₀=3 the same check works since 2^l(k−l)/k≥1 for 1≤l<k. For l=0,b₀=3 the added mass gives J/7 as required. For b₀=1,2 the trivial ρ contribution alone is Id−ss*/7 on the marked block (s alternating), eigenvalue one on constants; enough for l≥1. For l=0 add J/7, giving the required constant eigenvalue ≥8/7. For b₀=0,l≥1 the mass 6/7 suffices, and the empty block is automatic. This μ need not equal §9's witness for the two individual translations, which *do* touch X.

**A falsifier of the completion hypothesis.** If X≠∅ and some proper prime block q of L has H_q=D_q and qX disjoint from X, domination is impossible. Indeed every overlap edge g→qg is then supplied by g in A_{L/q}. Each fixed class has both an incoming and an outgoing supplied edge (among its complementary representatives one carries the entire q power and one carries none). The 2|X| incident edges are distinct. Off these edges the signs agree, so D times the real q-moment of μ₀ is H_q−2|X|. The unused mass can restore at most |X| in these units but (1) requires H_q. This is a conditional obstruction to the completion argument, **not** a private-factor win: the nonfixed overlaps must actually compel enough of μ₀. In particular merely making a long signed relation, as in §3, is not a proof of feasibility for *all* proper leakage blocks.

## 13. R2c — can a carry be supplied for free? (PROVED)

**Yes, but not the needed sign.** This attempt allows a new level depending on the entire lower factorization and makes no AP assumption. At either chart take any L|K, m=1+4rK (choose r=1 or 2 so p∤m), t′=mt. Then K′=K(1+rt) on A, K′=K(1+rpt) on I. In particular L′=L is paid upstairs, with 2L<t′; its upper projective images are injective. This is a true auxiliary miss even if the lower box hits. In (3) the common part is now maximal, |R|=W=τ(L). Write n=τ(L). Cauchy applied to (3) with the actual upper spectrum gives the necessary bound

    n² ≤ D · E₀,      E₀ = (1/h) Σ_{χ odd} |Σ_{d|L} χ(d)|².       (8)

Thus none of the difficulty lies in constructing an honest, perfectly aligned, high-resolution extra row. Indeed the polynomial bound in §9 has the same compression whenever the upper projective map is injective and at every used shift **all** upper divisors align, not just those in the overlap: send each upper divisor at its shift to **one** of its paid lower representatives. Accumulate the weights at these representatives. All inflated character values in the resulting linear combination are unchanged, so the Cauchy bound with that aggregate polynomial is precisely the weighted analogue of (8), using this one deterministic auxiliary lift. This concerns the polynomial bound, not equivalence of the full sets of local and mixed PSD constraints.

**Exact price.** Suppose the lower proper tests pass, write n_g for the *projective* multiplicities on A_L, and let s be the count in (7) (zero for a positive total label). By §11 the s opposite classes have exactly two representatives each. The other classes carry a unique orientation. Orthogonality therefore gives E₀=Σ n_g²−4s, so this strongest-overlap scalar certificate wins exactly when

    4s > Σ_{g∈A_L} (n_g−n/D)².

This explains why the free carry is not a forcing step: it is once again signed histogram energy, and no variation of r changes it. In §10 the uniform shift filter recovers the same polynomial up to scale. The private-factor analysis in §12 does not assume this special form of the upper row.

**Decision (Assessment).** No universal pressure found. The strongest unconditional inverse reduction here is (7): with proper tests already imposed, keeping every possible arithmetic coupling can at most locate an odd *occupied* fibre of a negative-label subbox. This is sharper than requiring odd D, but says nothing about finding one by controlling the factorizations at a given prime. A further attempt using the same product-aligned masks would need to force such a fibre without reading it off the answer, not merely decrease slack in (3). A falsifier for a genuinely private advance: insist there is no fixed class represented by a shared d|C, the upper boxes really miss and the lower proper systems pass; then (6) alone is ruled out, and any cross-spectrum proof using §12's translated lower bounds must at least defeat the subprobability completion. Any successful **universal** argument must also allow strict subboxes or pre-existing local failures at the II₁ zeros. The F1–F4 and B1–6 scope of §6 is unchanged; 3361 is a limit on strict joint novelty, not a counterexample to ordinary ES.

## 14. R3a — characteristic two across all choices of the omitted factor (PROVED)

**Screen.** This is not a sieve parity claim (`PARITY_FIXED_P.md` §5) or a universal swap count (`Z62_PARITYF.md`, `notes/z84/EGYPT_DESCENT.md` §§2–3). It must give a nonzero index at the actual prime (`Z62_PARITY.md` §1), and cannot deduce a class from Jacobi alone (`FRONTIER.md` §§3–4). The signed axes and projection are from §§1,11, z99 `LIT_UPDATE.md` §§4,6A and z84 `SUMPROD_EXPAND.md` §2. The new choice is the **unitary** part of the complementary involution, before evaluating at any one weight. We need minimality only in one direction.

Use either chart K=∏ q_i^{a_i}. Write [q_i] in H=P×O as (b_i,g_i), and λ_i=1 for negative Jacobi, 0 otherwise. One variable T_{ij} for each i and 1≤j≤a_i, with T_{i0}=1. Work over F₂. For k=(k_i) in the box put L=∏ q_i^{k_i} and T^k=∏ T_{i,k_i} (one choice per prime). Define N_y(k) to be the parity of the number of **unordered** coprime pairs u,v with uv=L, u≡−v (t), whose common projective P-coordinate is y. Define N_y=Σ_k N_y(k)T^k. Drop the top monomial k=a for strict subboxes, denoting the result by N_y^<.

**Detector.** Some strict L has an odd occupied fibre in (7) with negative total label iff some N_y^< is nonzero **as a polynomial**. Indeed take an inclusion-minimal hitting L under divisibility, not necessarily passing any prescribed stronger relaxation. No strict divisor of it hits. The §11 cancellation argument implies every hit in L is a coprime complementary pair and each occupied fixed class has just that pair, so N_y(k) equals the odd-fibre bit there. Conversely a nonzero coefficient at any L gives a hit; minimize its box to recover an odd occupied fibre. Thus the detector is equivalent in power to checking for opposite columns inside a proper block; the trace, not additional detection power, is the point. This does **not** make it equivalent to joint feasibility of all proper PSD tests (§2: at 8089/59 no strict hit, yet proper leakage is infeasible). The coefficient need not be the fibre bit of this *same* L. At p=8089,t=3, K=7·17², L=7·17 has one occupied class and two coprime complementary pairs. They cancel; the smaller L=17 survives. A raw divisor count modulo two at a negative-label fixed class would **always** vanish by complementation.

This works with one assignment of formal weights at a time: if an evaluation of N_y^< is nonzero, successively partition its terms by the choice 0,1,…,a_i on the next prime. Each partial sum is given by the same formulas below keeping only the indicated local terms (subtract the top contribution if still present). At least one choice retains a nonzero sum. At the final k there is an actual complementary pair, hence the §1 denominators; finding a smaller box if needed to exhibit (7) is finite. An identically zero polynomial is equivalent to zero on all Boolean masks by multilinearity. Random polynomial evaluation could test for a hit; it would not force one.

**Prime t first (or any odd H).** Here P is trivial. Take characters χ of H in the algebraic closure of F₂. Put

    F(χ)=∏_i (1+Σ_{j=1}^{a_i} T_{ij}(χ(g_i)^j+χ(g_i)^{−j})),
    ∂=Σ_{i,j} λ_i j T_{ij} ∂/∂T_{ij},     M=Σ_{i,j} λ_i j T_{ij}.

For an inversion-symmetric function write Tr* for the sum over unordered pairs {χ,χ⁻¹} of **nontrivial** characters, one evaluation per pair. Then

    N = M + Tr*(∂F).                                           (9)

In particular, at Boolean weights Tr* is Frobenius invariant and Tr*(Z²+Z)=0. One sufficient test is M=1 and ∂F of that latter form on inverse pairs (with Z respecting Frobenius). There is no integer division by two inside the field.

**Composite extension and proof.** Keep the odd-component characters of O, but take values in the group algebra of P×P, with commuting monomials [b,c]. In factor i of F replace the two terms in parentheses by

    U_{ij}=[b_i^j,1]χ(g_i)^j,       V_{ij}=[1,b_i^j]χ(g_i)^{−j}.

Write F_i for the whole factor with its 1. Put B(χ)=Σ_i (Σ_j λ_i j T_{ij} U_{ij}) ∏_{l≠i} F_l. With [y,y] denoting coefficient extraction on the diagonal, the identity is

    N_y = [y,y]B(1) + Tr*([y,y]∂F).                              (10)

Indeed B marks the negative-label **left** factor. Orthogonality on O (its size is 1 in F₂) imposes equality of the odd coordinates. Diagonal extraction imposes equality of the other coordinates. Each swapping orbit contributes λ(u)+λ(v), i.e. 1 exactly when opposite; the empty word contributes 0. Inverting χ and swapping the sides sends the left mark to the right, so the pair contribution is exactly the Euler derivative. For trivial P, all F_i(1)=1 and B(1)=M. All character sums are coefficientwise Frobenius-fixed by χ↦χ².

**How much of the correction survives?** Fix k with λ(k)=Σ λ_i k_i odd and S={i:k_i>0}. At y²=∏ b_i^{k_i} the coefficient of [y,y]B(1) is the coefficient at y/b_j^{k_j} of

    ∏_{i∈S except j} (1+[b_i^{k_i}]) in F₂[P],   any j∈S.

This selects one orientation per swapping orbit by placing j on the left. Otherwise (even label sum or nonfixed y) it is zero. If P=∏ C_{2^{r_i}} this correction vanishes when |S|>1+Σ(2^{r_i}−1): the augmentation generators 1+[generator] have powers 2^{r_i} zero by Frobenius. For elementary P the surviving coefficient is exactly the independent-columns test (remaining b_i^{k_i} independent over F₂ and target in their span), by the size of the kernel. This is the augmentation argument as in z84 `BUDGET_MULTI.md` §2, here applied to the Sylow correction, **not** to the unpaid odd part.

## 15. Summing out e — stress test and gap

**Finite check (exact Python; Opus R3a independently reproduced the two strict lists and tested (9) in finite fields; no independent implementation of (10)).** With all weights one and the top term removed, summing N_y^< over y counts the parity of all unordered primitive hits in strict subboxes. This need not even see a successful window: p=2521 on I at t=83 has two such boxes (e=47,53). Worse, the global XOR over t is zero on this hard prime on A and on I separately, whether restricting to prime t or not. On A the nonzero integer counts are 1 each at 23,31; on I they are 2,1,1,2 at 15,27,35,83. Thus no linear combination of these four **global totals** forces ES on every hard prime. At 3361 the strict-A counts are 1 each at 3 and 39; even here copying the prime-level parity to the composite union fails. The I totals and both spectral pieces are in the replay. At 73 the t=3 A miss remains a miss. This is not a search for a new census.

Replay `(ulimit -v 900000; timeout 12 uv run --offline --no-project python -B scripts/z103_fourier_parity.py)` → `data/z103/fourier/parity.txt`. The direct index enumeration fixes e≥2, u≤v, gcd(u,v)=1, uv=K/e, u+v=kt. On A, p≥(4e−1)uv−1≥3euv−1. On I, (4euk−p)t=4eu²+1 and kt≥2u give k(4eu²−1)≤2up, hence euk≤2p/3. These bound every loop including moving composite levels, excluding p|t. Every positive row found there is rechecked by (10), and the code compares each monomial with literal unitary pairs and (7) with distinct projection at those rows and selected controls. It computes Tr* by symmetric group-ring coefficients: at odd-part identity the diagonal derivative vanishes by swapping, and for each other pair x,x⁻¹ the trace of χ(x)+χ(x)⁻¹ is 1 by orthogonality. Odd squares have λ_i=0 throughout at coprime rows. No claim concerns 8/p, R, or positivity at composite n; F1–F4 as in §6.

**Missing step.** The trace has kept the actual sign and valuation budgets without picking the pair first, but no nonzero evaluation on every prescribed p follows. A Frobenius cancellation must respect the linear correction and not cancel the desired coefficient as well. In particular variable weights make a nonzero polynomial a detector, not an explanation for why any coefficient exists. The next test is to pin that cancellation across linked rows rather than assume that total parity survives the sum.

## 16. R3b — pinning the two rows on a common alphabet (PROVED)

**Which levels actually couple?** Here D denotes a *common integer divisor budget*, not a projective size. Fix p in a hard class, D>1 prime to p. A positive row on either chart can use factors of D as an entire common subbox only if D|K. For a nontrivial projected collision among complementary choices u,v with uv|D, gcd(u,v)=1, its modulus is ≤u+v≤D+1. Hence there are at most two useful levels on this common alphabet:

    a = (−p mod 4D) on A,     b = (−1/p mod 4D) on I

using least positive residues. A level above D+1 cannot participate in such a collision. In particular bringing many additive rows together on *the same shared factors* cannot supply a second useful additive row. The reason is height, not probabilistic privacy. But a and b are linked: ab=1+4cD for an integer c≥1. They need not be coprime. Below, omit a chart if its level is divisible by p; impose the strict-subbox condition by excluding the top choice when necessary.

**Diagonal rigidity.** Suppose some one coprime split u<v, uv|D, gives a projective coincidence u≡±v in both useful rows, with neither orientation specified. Then necessarily

    a=b=u+v,      a−1 | uv,      (p+1)/(a−1) ≡ 3 mod 4.          (11)

In particular no same-split coincidence can be positive in both rows, or occur at distinct levels. The supply needed for this particular way of forcing is known exactly: such an input D and split exist iff (p+1)/2 has a prime factor 3 mod 4. This is the old u=1 subfamily of (★), not new coverage (`Z62_PARITY.md` §4.1).

*Proof.* The common labels §4 force the same sign at a,b: the product of the two Jacobi labels is +1 for equality and −1 for opposition. Thus a,b both divide v+δu, with δ=1 for opposition, −1 for equality. Set m=(ab−1)/(4uv)≥1 and h=(v+δu)²/(ab)≥1. The equation is

    u²+v²−Auv=h,      A=4mh−2δ ≥2.

For fixed m,h,δ descend on positive coprime solutions, keeping the smaller coordinate first. The larger is the larger quadratic root (at v=u the polynomial is negative), so v>Au/2≥h since A≥4h−2≥2h. The other root v′=Au−v=(u²−h)/v is integral, greater than −1, and smaller than u. If positive, descend, preserving coprimality. When zero, u²=h and v=Au force u=1, h=1. Hence ab=(v+δu)²; as both divide v+δu this gives a=b=v+δu. All solutions are consecutive terms of w₀=0,w₁=1,w_{i+2}=Aw_{i+1}−w_i. For δ=−1, w_i≡i mod 4, impossible since a≡3 mod 4. For δ=1, w_i≡(−1)^{i−1}i mod 4m. Thus a≡±1 mod 4m and necessarily a≡−1 mod 4m. From (a−1)(a+1)=4muv we have a−1|uv. Since 4uv|p+a, (11) follows. This argument uses the shared **product and split**, not just the same product.

Conversely take a prime r≡3 mod 4 dividing (p+1)/2. Set D=(p+1)/r≡2 mod 4. Then a=D+1 is self-inverse mod 4D and equals b. Take u=1,v=D. The two cofactors are (r+1)/4 and (p+r)/4, both >1 as r≠3 for hard p. In particular we really get strict subboxes and a positive solution by §1. ∎

## 17. Mixed Frobenius cancellation test (PROVED, scoped)

Now work **off** that p+1 line. Couple the same exponent choices on a and b, using (10). Write their projective groups as P₁×X and P₂×Y respectively, X,Y odd. Always impose equality of the two ends in **each** P-coordinate as in (10), without checking either odd coordinate. One can fix the two common values y₁,y₂ or sum over allowed pairs of values. When both P groups are trivial this is no restriction. Use any Boolean coefficient mask on the monomials of §14; the same mask on both sides, supported on products uv strict at both levels. Keep only the negative-label terms, via ∂. Let M₀ be the parity of the number of these unordered assignments **before** odd-coordinate testing. It is the Sylow correction of §14 for P₁×P₂, or just M of (9) with trivial P. We look for M₀=1. No supply of two copies of any axis is postulated.

For each retained assignment put both orientations into a binary table R on X×Y at their pair of odd projected ratios. Equivalently, its Fourier transform is the diagonal extraction of ∂F on the product group with the same variables and labels. This definition uses a direct product of the two projection maps, not a fictitious CRT onto all pairs of residues. By (11) no assignment lands at (1,1). R is symmetric under simultaneous inversion. Let R_X and R_Y be its two marginals (sum in F₂). For a symmetric table vanishing at the identity, write ℓ for the sum of its entries over one member per inverse pair. Then

    ℓ(R)=M₀,    N_A=M₀+ℓ(R_X),    N_I=M₀+ℓ(R_Y),

where N_A,N_I are the two assignment hit parities with the chosen filters. Indeed ℓ counts pairs with nonidentity projected ratio; a marked identity ratio necessarily means opposition. This keeps track of the multiplicity-two cancellation at the identity. Equivalently ℓ is the inverse-pair Fourier trace in §15.

**Attempted trigger.** Kill all mixed modes (nontrivial on both factors), allowing a Frobenius coboundary on them. More precisely write S for the permutation of table positions by squaring and require

    R(x,y) = R_X(x)+R_Y(y) + [(1+S)B](x,y)                      (12)

for some binary inversion-symmetric B. This is the same as requiring the mixed Fourier restriction to be the restriction of Z+Z² with Z the transform of such a B: squaring Fourier values sends the argument to its square. In the converse direction zero out the axial Fourier entries of Z first, which respects inversion and Frobenius and thus keeps its inverse transform symmetric and binary. The remaining pure part is the displayed sum of marginals because the factors have odd sizes and the total sum is zero. This condition is stronger than asking only for the *sum* of mixed traces to vanish. Applying ℓ kills the coboundary, while ℓ of either lifted marginal is unchanged. Hence (12) and M₀=1 force N_A+N_I=1, so at least one actual strict hit. This implication does not need to choose which chart or any oriented pair. The issue is forcing (12).

**Price of a genuinely mixed certificate.** The one-chart versions of this cancellation test are R_X or R_Y individually in the image of 1+S on symmetric tables (with the given Sylow preselection). If either holds then its own hit parity is already M₀. Suppose neither holds but (12) holds. On inverse pairs the cokernel of 1+S records one parity per doubling orbit: the necessity is telescoping, sufficiency follows by successively choosing the values on a cycle. Restricting (12) to (x,1) and (1,y) shows that the nonzero orbit bits of R_X and R_Y must actually occur on these **axes** of R. Both collections of bits are nonempty; when M₀=1 their total weight is odd. Hence at least **three distinct unordered hits on this common alphabet, with at least one at each level**, are needed before this route can improve on the separate Frobenius tests. In particular it cannot first pay on an inclusion-minimal common product if the two Sylow fibres are fixed: in each chart two different hits of that product in one fixed fibre would lie in the same projective class by §11 and give a smaller hit by cancellation. Here minimality means no hit at all on a proper divisor at these levels, not merely none left by a mask.

In the exact, pre-coboundary version B=0 there is a stronger size barrier to improvement over the separate exact tests. If both marginals are nonzero then |supp R|≥max(|X|,|Y|): rows at 1 and at x with R_X(x)=1 are complementary, and likewise for columns. But |supp R|≤τ(D²)−1 by the signed valuation budget, regardless of masks. For prime levels |X|≥a/3, |Y|≥b/3 and max(a,b)>2√D. Thus when both levels are prime this exact improvement is impossible for all sufficiently large D by the elementary divisor bound. This size argument alone does not apply to a Frobenius coboundary.

**Sharp replacement size test modulo Frobenius.** For a nontrivial inverse-pair orbit i on X let d_i be its length under squaring and α_i its marginal bit; use f_j,β_j on Y. Let l_{ij} be the first exponent k>0 with 2^k acting on representatives of i,j by the **same** sign ±1 (power ±1 on the two elements). Among the inverse pairs in the product of those two orbits there are 2d_i f_j/l_{ij} joint orbits: before inversion the product has 4d_i f_j elements. On each joint orbit the parity required by (12) is

    γ_{ij} = (l_{ij}/d_i) α_i + (l_{ij}/f_j) β_j  in F₂,

because the squaring walk projects to the separate cycles with those multiplicities. Consequently the following is necessary, viewing the bits as integers:

    (τ(D²)−1)/2 ≥ Σ_i α_i + Σ_j β_j + Σ_{ij} (2d_i f_j/l_{ij}) γ_{ij}.

The right side is the exact minimum inverse-pair support among abstract symmetric tables vanishing at the origin with the prescribed marginal orbit bits and (12). Take one pair per required odd orbit, including on the axes. This has the Frobenius class of the sum of the two lifted marginals, and its marginals therefore have the desired bits too (projection commutes with squaring and the fibre sizes are odd). This sufficiency is for the table only, **not** a promise of charged factors realizing it.

**Adverse check.** Both 2521 and 3361 are off the easy line: the halves of p+1 are 13·97 and 41². At 3361 the only strict A products from §15 are 29 at 3 and 170 at 39. The possible common D containing them divide 841 and 850, respectively, so are {29,841} and {170,850}. The respective inverse levels b are {39,2243} and {279,959}, all >D+1. At 2521 the A products are 318 at 23 and 58 at 31. For D in {318,636} and {58,638} the inverse levels are {719,1991} and {15,247}. At D=638 the value 247 is not excluded by size but is absent from the I list. For D=58 there is exactly one I hit using it, with product 29 at 15 (the other product is 326). Thus two different products can pay simultaneously, but neither input permits the needed three-hit improvement. These are arithmetic checks using the §15 finite lists, not an extrapolation. The `reciprocal` rows of the §15 replay give p,a,hit product,D,b and the usable I products. This is a barrier for common-alphabet cancellation of the stated kind; it does not cover correlations among different private alphabets or an argument forcing one of the separate traces.

**Decision (Assessment).** No fixed-p or eventual proof. The issue is no longer whether the mod-2 calculation can retain a single odd occupied fibre: (9)–(10) retain it at an inclusion-minimal box, and (11) controls exactly when a common split can disappear through an inverse-level pairing. What is missing is arithmetic forcing of at least one nonzero mask at the given p. The simple sums fail at 2521. Matching the same factors on many rows leaves only two useful levels; killing all mixed modes modulo Frobenius without already killing one separate sector needs the three-hit supply just described, unavailable at 3361. A further CRT approach would need cancellation with genuinely different charged factor sets, or an arithmetic reason for a *single* projected sector to satisfy the stipulated trace, not just another basis for the same calculation. The passage back to ES is always §1 at the original charts, never a parity conclusion for numerators other than four.
