> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

I found no fatal or local mathematical errors in §§1–9. All the fixes I'm asking for are about attribution and wording.

# Cross-lab review of z120 `notes/z120/SYNTHETIC.md` §§1–9

**Pin:** `4e3cc6b047020fe0d9c099e9e07c006f458b6d96`, a fresh worktree.
**Scope:** §§1–9 (R1), plus `scripts/z120_synthetic.py` only as far as §§4 and 8 use it. R2 (§§10–16) was assigned to someone else and I did not review it.
**Method:**
- I re-derived every proof step by hand.
- I ran the script with `ulimit -v 1800000` and `timeout 600`. It took 0.6 s and every assertion passed. The printed counts match the note (96/1260/33264 windows; 3/8/26 successes; 18 rows with the stated active counts).
- I wrote two independent small controls of my own, in a private `/tmp` scratch area (below).
- I spot-checked the quoted manuscript interfaces in the read-only cache, `paper2.tex` (I) and `paper3.tex` (II).
- No Lean builds, no bulk searches.

## Verdict by main claim

| Claim | Verdict | Severity of issues |
|---|---|---|
| §1 localization: Kummer description, ratio criterion, parity cells | **ACCEPT** | none |
| §2A selection bound (2) and the concatenation argument at 2d≥N | **ACCEPT** | cosmetic (attribution) |
| §2B extension, variation bound (3), first-order cost (4), Gram tests, repetitions | **ACCEPT-WITH-FIXES** | cosmetic (attribution, one ambiguous hypothesis) |
| §3 forest-formula transfer (χ ∈ V_{ab}) and the rectangle converse | **ACCEPT** (algebra of the quoted formula only) | cosmetic |
| §4 falsifiers and replay | **ACCEPT** as CERTIFIED (same engine; rerun, not independently replayed) | none |
| §5 theorem: synchronized primitive misses at a prescribed p, rel. Dirichlet GRH | **ACCEPT** | cosmetic |
| §6 one signed lift across all selected rows | **ACCEPT** | none |
| §7.2 the zero/full dichotomy for (7) | **ACCEPT** as a formal deduction from the quoted label axioms | none |
| §7.3 hidden-subgroup lemma, (11), the no-hidden-directions criterion | **ACCEPT** (formal, rel. the I axioms; the finite version is elementary and correct) | none |
| §8 finite paid scan | **ACCEPT** (CERTIFIED, same engine) | none |
| §8 power-size gap family, rel. GRH | **ACCEPT** | none |
| §9 Assessment | not graded as a theorem; consistent with §§7–8 | — |

No averaging leaks:
- §5 averages over auxiliary q at a fixed prescribed p and says so ("selected late windows, not all windows").
- §8 lets p vary and labels it a stress test of the method, not a source of hits.

Triage BARRIER-SCOPED for R1 with "STATUS delta: none" is appropriate. Nothing here bears on ES itself, and the note says so.

## Derivations checked

**§1.**
- For q∤L, a positive divisor δ=La/b of L² with gcd(a,b)=1 needs a|L and b|L, hence ab|L. The equation δ≡−L (mod q) is a/b≡−1.
- Using only L=x gives p|y,z. The converse holds for composite q, given the coprimality.
- H¹(G_{ℚ,S},μ_M) over ℚ, with the sign at ∞ killed and valuations ≡0 at S∖L, is (ℤ/M)^N. M even makes −1 a nontrivial class. Principal units at q are M-th powers since q∤M.
- On a compatible cell with r_i² generating H, the residual lies in H. The equation is Σc_i z_i=τ in ℤ/(M/2) with every c_i a unit. Correct.

**§2A (2).**
- P(B)=T_d(1−2(B−1)/(N−1)) is multilinear of degree ≤d in the bad-indicators, using idempotence.
- Each nonconstant monomial is an all-bad event on ≤d digits. It is disjoint from the legal box, so it has zero ν-mass. Hence ∫P dν=P(0).
- On a miss, B∈[1,N] maps into [−1,1], so |P|≤1.
- The concatenation argument at 2d≥N is correct. A nonzero atom of the common pushforward has legal preimages on both sides.

**§2B existence.**
- K^⊥ = {λc}. Since all c_i are units, every nonzero element of K^⊥ has full support n.
- Characters of support ≤d therefore stay distinct on the kernel coset when 2d<n. Restriction is injective, so the functional is well defined.

**§2B variation bound (3).** I rechecked each step:
- The single-coordinate correction exists because c_i is a unit.
- g(j) is the mean over uniform j-subsets. A degree-a monomial has mean C(j,a)/C(n,a), so deg g ≤ d.
- g(0)=U, |g(1)|≤V, and |g(k)|≤U at integers.
- Markov on [0,n] gives |g′| ≤ (2d²/n)‖g‖. Rounding to the nearest integer gives ‖g‖ ≤ U/(1−d²/n).
- Hence U−V ≤ 2d²U/(n−d²), i.e. U ≤ V(n−d²)/(n−3d²). Hahn–Banach and ℓ∞/ℓ¹ duality finish the proof.

**(4).** cosh u = 1+2/(N−1) gives u² = 4/(N−1)·(1+O(1/N)). So C(N,d) = 1+(2+o(1))d²/N uniformly for d=o(√N). The upper bound gives 1+2d²/(n−3d²). With n=N−O(1) they match. Negative mass is (‖ν‖−1)/2. Correct.

**Gram converse.**
- PSD gives ν(S=a) = ‖1_{S=a}‖² ≥ 0 for |S|≤s.
- A zero bad singleton is a sum of these nonnegative terms, so each vanishes.
- Cauchy–Schwarz then kills pairings, so all ≤2s marginals are legal, and §2A applies at 4s≥N. Correct.

**Repetitions.** The upper bound (tensor of minimizers) and the lower bound (tensor of a norming test, via duality) both give exactly R^j. Correct.

**§5.1.**
- Class arithmetic: 12D−p is a unit mod 72D; q≡3 (8), q≡2 (3), m≡1 (6), x_q=3Dm.
- Signs: (p/q)=(q/p) because q≡3 (4) and p≡1 (4). And (r/q)=(−q/r)=(p/r)=(r/p)=−1.
- Sieve densities: g_l ≤ 2/(l−1) for l∤W. For l|D, q≡1 is impossible because r∤p+1, and exactly one of the l lifts mod l² is excluded, so g_l=1/l.
- (5) holds under GRH with modulus ≤ Wdp.
- The block Bonferroni minorant ∏U_i − Σ_i R_i ∏_{j≠i} U_j is valid pointwise: 0 ≤ S_i ≤ U_i, U_i − S_i ≤ R_i, R_i ≥ 0, then telescope.
- Coefficient moduli are ≤1 because at most one block can have size exactly 2h_i+1.
- The independent-model mean is ≥ ½∏s_i.
- The error is Σ_{d≤p^{1/4}} τ(d)√p log²p ≪ p^{3/4} log³p, against main ≍ p^{1−η−α}/polylog. Fine.
- Removing non-squarefree m costs p/(Dz), which is negligible since η<δ.

**§5.2.**
- Double counting: #bad q ≤ T²·p^{θ/s+o(1)} / (T²/p^{1−δ}). Negligible since θ/s < δ/4 and α+η < 0.15δ.
- Each subgroup containing a nonresidue has odd index. A nontrivial odd index is >z and contradicts |S|>p^{1−δ}.
- At most 1/δ maximal subgroups of odd prime index, each containing ≤s−1 letters. So ≤(s−1)/δ nonprimitive letters. Correct.

**§5.3.**
- Substituting l_*≡p/(12Du) gives the stated V.
- v₂(V)=−2j forces j=0, then unique factorization.
- log|num(V∓1)| = O(E log p) gives O(E) prime divisors above Q ≥ p^{1−η}.
- Counting: (4E+1)^{n₀+O(1)} = p^{αA/6+o(1)} words, times ≤ p/(Dz) values of u. Negligible since η+αA/6 < δ.
- Excluding ±1 at width 2E gives both injectivity and the miss.

**§5.4.** Pigeonholing over p^{o(1)} exceptional sets, then a greedy pass at cost O_δ(Q/z) per pick, gives ≥ p^{δ−α−o(1)} ≥ p^{δ/2} rows. Correct.

**§6.**
- T even and coprime to (q−1)/2 makes each r_i^T a generator of G_q². CRT over pairwise coprime odd parts gives one equation in ℤ/K with unit coefficients.
- §2B applies verbatim. The lower bound follows by pushing forward to any single row, since legal images stay legal.
- With all side digits zero, t_q=−1 and (−1/q)=−1 for all q, so the parity requirement is consistent (odd).

**§7.2.**
- On a miss, Φ|_D factors through G/Z.
- On a hit, the bit-switch label lies in W(Φ⁻¹Z) after subtracting a quiet constant.
- This uses "joint functions of quiet functions are quiet". I confirmed that this is an entailment rule in I:36170–36180.

**§7.3.**
- The three axioms used in (8) and the equality e(A:E)+δE=δA match I's entropy-topology proposition (I:30540–30582): δX ≤ δY + δ(X×_Y∗); e(A:C) ≤ e(A:B)+e(A∩B:C); e(A:B)+δB ≤ δ(A−B).
- The forward direction is correct: mA⊂K and gK=gA (m odd). Without (10), g kills E∩K. Then δE ≤ δA − δK + δK − δ(gA).
- The converse is the bit map −1↦πw shifted by πd′. It does not need the exponent hypothesis. Correct.
- (11): ⟨2w⟩ ⊂ ker Φ, and ord(w) is even. Correct.
- No-hidden-directions:
  - ker f′ ⊂ ker g uses exactness of W and Φ(R_paid) ∩ Z = 1.
  - Doubling is injective on {0,…,v_i} when 2v_i<o_i.
  - 2B ⊂ ker ḡ.
  - For prime q, a paid letter of even order has o_i/2 ≤ v_i, and the order-2 hit works.
  - The q=7 normalization example is correct.

**§8 family.**
- (12) follows from p ≡ 4rsT ≡ −4g²T (mod q).
- Case analysis:
  - Exponent k≠0 in [−4,4]: excluded by the choice of g, at most 108 values of g.
  - k=0, c≠0: forces 4^{±1} ≡ −1, so q=5.
  - k=0, c=0: leaves exactly r/s and s/r.
- 2, 3, 5, 7 ∤ T follow from the congruences. q∤T is automatic since q∤p.
- The sieve error is P^{3/4} log³P against main ≍ P^{4/5}/log²P. The removals are negligible.
- ord_R(w) = lcm(q−1, (q−1)/2) = q−1, since ord(−g) = (q−1)/2 when q≡3 (4). So the cost is (q−1)/2. Correct.

## Independent controls (not the authors' engine)

1. **LP for §2A/§2B.** I solved exact minimum-ℓ¹ LPs (scipy HiGHS) for a signed measure on {Σz_i=1} ⊂ (ℤ/m)^n matching the order-d marginals of δ₀. Legal set {0}, so the box misses.
   - Cases: (m,n,d) ∈ {(3,3..8,1), (5,4..5,1), (7,4,1), (3,5..7,2), (5,5,2)}.
   - Every optimum lies in [T_d(1+2/(n−1)), (n−d²)/(n−3d²)].
   - The lower bound is attained at (3,4,1), (3,7,1) and (3,7,2), so (2) cannot be improved in general.
2. **Brute force for the finite hidden-subgroup lemma.** Primes q ∈ {7,11,19,23} (all ≡3 mod 4), random letters and budgets, all generated kernel subgroups L₀, cyclic A=ℤ/k with every admissible f, and every shift d′.
   - I compared "∃ test with |E|·|gA| > |A|" against (10).
   - 171 cases, 0 mismatches. This covers only cyclic A for the forward direction.

## Required fixes (all cosmetic or attribution; none fatal)

1. **Attribution, §2 (cosmetic but recommended before any external use).** §2A and §2B are, in substance, approximate inclusion–exclusion and the dual of the approximate degree of OR. The Chebyshev witness T_d(1+2/(N−1)), the √N threshold, and the Markov-type upper construction from d-wise intersections are classical. From memory (I did not look these up during the review): Linial–Nisan, *Approximate inclusion–exclusion*, Combinatorica 1990; Kahn–Linial–Samorodnitsky 1996; and Nisan–Szegedy and Paturi for the approximate degree of OR. §0 makes no priority claim, but §2 should cite this lineage. Then "sharp" reads as a known extremal fact transplanted to F, not a new inequality. The arithmetic content of §2 is only the full-support property of K^⊥ (unit coefficients).
2. **§2 "Repetitions", the clause "Even without fixing λ…".** The multiplied-P lower bound C(N,d)^j needs the *joint* marginal on the union of one ≤d-set per copy to be legal, for every such choice of sets (P reads all N digits). Rewrite "legal joint tables for one set of ≤d digits in each copy" to say this explicitly.
3. **§3, rectangle converse.** "Use each affine factor in B as a width" is valid only because χ on rectangles is the *signed* product ∏w_i (I:833–845, "On rectangles…"; star formula (intro:rr)), not the clipped length max(w,0) of I:357–389. Cite I:833–845 at that sentence. Alternatively use the indicator-spanning argument given right after, which needs only nonnegative widths.
4. **§5, the "O_A(1) further prime factors" claim.** The bound is really O_δ(1) with δ absolute: ≤ 2+(s−1)/δ+1/δ. Saying so is stronger and clearer. Also state in item 2 that n₀ − |J| ≤ (s−1)/δ.
5. **§0 label hygiene.** §7's results are formal relative to the I axioms, while §§5, 6 and 8 rely on GRH. The current Label line does say this, but run-on. Consider separating "§7: formal deduction from I:30472–30582, 36161–36242 axioms (finite version elementary)" from the PROVED rel. GRH items, so that "PROVED" for §7.3 isn't quoted without the axiom qualifier.

## Residual uncertainty and parts I skipped

- **Inherited interfaces.**
  - I used Dirichlet GRH in the explicit form PNT for characters with error O(√X log²(Xf)); it is reported Lean-checked, `notes/z84/LIT_SCOUT.md` §2. I did not check that verification.
  - Mertens, quadratic reciprocity, Markov's inequality and Hahn–Banach are standard.
  - Manuscript axioms: I confirmed only that the quoted statements appear in I:30472–30582 and I:36161–36242, and that the cost formula appears at II:18165–18254 (Prop. "Uniform box bound for projectors", `C B((S/H)log(2+H/S))^{1/3}`). I did not verify their proofs, and the note correctly marks them as unverified.
- **Not independently checked:**
  - the other source readings in §3/§7.1 (I:596–735, 9799–9852, 33634–35646; II:119–526, 13940–13965, 15191–15384, 29933–30402);
  - the comparisons with `notes/z108/POWER.md` §7, `notes/z117/CAT4.md` §9 and `notes/z117/MACH386.md`;
  - the §9 Assessment narrative.
- **CERTIFIED items** (§§4, 8) were re-run on the authors' single engine. My controls exercise the §2B and §7.3 statements, not the 18 rows or the paid scans. So the "no independent replay" caveat still holds for those rows. Spot arithmetic I did by hand all checked out: 3361 at x=850 (5+34=39), 2521 at x=638 (2+29=31), and the window counts.
- **Not reproduced:** the §8 family (needs large GRH-scale parameters) and a full Bonferroni constant check. I checked the structure and inequalities only, not explicit values of C, K and δ. This is fine for an ineffective "sufficiently large" statement.

**Net:** §§1–9 are mathematically sound as scoped, with attribution and wording fixes 1–5. There is no ES, B2 or STATUS consequence. Recording R1 as BARRIER-SCOPED (a FRONTIER §6 line) is appropriate.
