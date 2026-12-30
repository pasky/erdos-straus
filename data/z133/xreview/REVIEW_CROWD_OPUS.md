# Hostile cross-lab review: z133 `notes/z133/CROWD.md` at c4ee8cc52 (Opus)

Reviewer: Claude Opus (side agent z133-rcrowd), 2026-12-30. Author lane: Astra.
Object: `git show c4ee8cc52:notes/z133/CROWD.md`. The diff `64dabdfcc..c4ee8cc52` is this one file (126 lines). There are no
scripts or data to replay.
Context read: `REFRESH.md` at d1473cfc5 (§§0–4), `RECIP.md` at 911640503 (§§0–3), z132 `QUADRATIC.md` §§1–6 and `SMOOTH.md`
§§2–3 at 64dabdfcc, z131 `MESH.md` §5.

**Verdict: ACCEPT-WITH-FIXES.** There is no CLAIMED proof of ES and no major flaw. In the parts I checked I found no
mathematical error. The fixes are about labelling, scoping, notation and context.
**Triage:** I agree with **NULL** and **STATUS delta: none**. The note moves the open input from (B) to (RL₀), which is
just as open. It neither supplies nor pays anything.

## 1. What the note does, restated

1. **§2, common suffix.** Call the last ≈9w^.98/(hw) medium blocks "high". Their primes lie above
   Y=exp(L e^{−2w^.98}) (last block) and above exp(L e^{−10w^.98}) (lowest high block). Split each label part P=H·B,
   where H is the high part. At a fixed c, the high hits of F_g(c) number O(T_i), so there are exp(O(T_i)) possible H.
   Grouping the crowd at (c,q) into cells with a common H therefore costs exp(O(T_i)), which is within the step budget.
   Inside a cell, m=qH is a common composite cofactor, and the q-mark expansion is run only on the low blocks
   (low marks keep K≤Z=exp(L e^{−8w^.98})). The dropped high part of I is charged through (1), wI_high ≪ T_{i−1}.
2. **(B₀).** This replaces (B). It counts c with mW | F_g(c), summed over all admissible m=qH in a progression mod K.
   Only Λ(W) for the low/band lcm appears, with no 1/L.
3. **§3.** (B₀) ⇒ (5) ⇒ ≥(X_i/E)exp(−wI′−O(T_i)) distinct c, with a fixed constant.
4. **§4, list lemma.** This is RECIP §2 redone with a composite modulus d=m/l, where l is a last-block prime of H.
   The open test (RL₀) ⇒ (B₀).

## 2. Line-by-line checks (what was verified and how)

| item | method | result |
|---|---|---|
| §1 lift: A₀=bs, u=(A₀/g)c, k=(p+4gu²)/(4A₀−1) integral, k≡3 (4), x=A₀V, (4A₀−1)V=p+(A₀/g)c², (V,c)=1, credit G·(u,x/G)=bs, debt c | hand (×4g, 4A₀≡1); numeric replay of 1203 random instances (p∈[10⁶,10⁷], p≡1 (4), g∈{1,2,3,5,6,7,10}, actual roots of F_g mod 4bs−1) | all identities hold |
| §1 easy ranges: c-first gives M·Lφ(K), q-first gives M(1+ERQ/X) | against QUADRATIC §2 | correct |
| §2 scales: low medium log ≤ L e^{−10w^.98}; last block > Y; bands below the cutoff; O(w²) low factors < Z^.01; H=p^{o(1)}; K, EW ≤ Z with 100nw marks | hand, from the SMOOTH §2 range [L^{10⁹}, exp(L/e^{w^.98})] with block width hw in log log, and bands exp(w^.7)·16^{≤w^.3} | correct |
| (1) at launch | MESH §5 identity I−Δ=∑_pref h[𝒟(t−a)+𝒟(a)]+∑_off h𝒟(t) and 𝒟(a+y) ≪ 1+𝒟(y): ∑_high h ≈ 9w^{−.02} gives wI_high ≪ w^.98=T_1 | correct |
| (1) later | REFRESH §3: G_* ≤ .001T_i plus the same inequality | correct, with an absolute constant |
| Cell count exp(O(T_i)) | Total high hits ≤ C(9w^.98+.001T_i), so 2^{O(T_i)} subsets. The constant is absolute, so REFRESH (8)'s C₁ can be reset once (since (C₁+2)T_{i−1}=o(σ_i) holds for every fixed C₁) | correct |
| Fixed-r variant k_*=⌊√(σ_iT_i)⌋ | With SMOOTH α's: k_*=w^{(α_{i−1}+3α_i)/4}, **identical** to QUADRATIC §4's β; Markov loss exp(−Ω(k_* log(T_i/σ_i))) | correct. Why it is needed: QUADRATIC's "regular" test only gives wI_high ≲ wδ_i/log w ≫ T_i, so the switch to the good-profile test is necessary for (1) |
| (3) and the m-coordinate | 16s²F_f(b)=(B m+1)²+64pfs²; m is a unit at every low prime (q giant, H high); distinct (B_a,s_a) give distinct complex root pairs | correct |
| (4) | QUADRATIC §3 on the low blocks only; the omitted wI_high ≪ T_{i−1} enters as O(nT_{i−1}) | correct; costs only O(T_{i−1})=o(σ_i) after the n-th root |
| (5): Δ_low(y) ≤ I′ | H_a(z)−1=𝒟(z)−𝒟(a)−𝒟(z−a) ≤ 𝒟(z) (verified the identity by hand); 𝒟 is increasing on [1,∞); a≤y_v≤u_v | correct |
| (5): matrix sum on the low prefix only | re-derived the SMOOTH §3 pivot/partial-summation bookkeeping (saving hw∑_{v≥2}r_v, entropy ≤ κw(Δ+h)) with the tail spaces truncated at the end of the low blocks | correct. This works only because the high blocks are a **suffix**; the commit title is apt |
| §3 Hölder over cells and the C<2n branch | against REFRESH §4 and QUADRATIC §6 | correct: D^n cancels, w/n ≪ T_i, the cell loss is divided out once |
| §4 dyads: 2X ≤ dAU, D₀=p^{.05+o(1)}, U ∈ [Y/2, exp(L e^{−w^.98})] | hand (SX_{i−1}/X = L^{log2+o(1)}, since (i−2)w^.98=o(w)) | correct |
| §4 composite orthogonality: ∑_z \|∑_l b_l e_d(jz·inv(Al))\|^{2k} = d·∑_{tuples: d\|jN} ∏b | numeric replay at d∈{105,143,385}, including j sharing factors with d (j=5,21,13,35), k=2,3, random complex b | exact match. "No invertibility of j" is right and needed: lower high-block primes (≈exp(L e^{−10w^.98})) are **below** Z^{260}, so (j,d)>1 really occurs |
| Diagonal lemma (N=0 ⇒ equal multisets when k<min l) | hand (reduce mod each l: l \| a−b with \|a−b\|≤k); toy check, k=3, primes 5…37: no collisions | correct |
| Off-diagonal: log\|jN\|=O(L); O(1) prime factors at scale q; ≤O(L) primes; d has O(w^.98) factors | binom(O(L),O(w)) = exp(O(w²)) | correct |
| (6) bookkeeping | Diagonal D₀²k!(2U)^k·8^k Z^{520k}/U^{2k} ≤ D₀·e^{O(k log k + k log Z)} using U^k≥D₀; off-diagonal D₀e^{O(w²)}16^k Z^{520k}; k ≈ .05e^{2w^.98}, so k log Z ≈ .05 L e^{−6w^.98} | correct |
| Joint lists | Union over (A,y,K,v,j, prefixes, dyad pairs) ≤ Z^{264+o(1)} choices. W, the tag tuple and n are all absorbed into A=EW, so a single list per d serves every crowd | correct; a real merit of the construction |
| (RL₀) ⇒ (B₀) | Bad d: ≤2 c per (l,z,y) gives ≪ M Z^{−118}2^{O(w)}; good d: errors U Z^{−110}·D₀·2^{O(w)}·Z; main term ∑_l ρ(l)/l ≪ 1/φ(K) per l-dyad by BT (K ≤ Z ≪ U^{1/2}), ∑_d ρ(d)/d ≤ exp(O(w)), O(L²) dyad pairs; Λ(W)=0 gives J=0, otherwise Λ(W) ≥ 1/Z | correct |
| §0 honesty: "I cannot infer (RL₀) from (6)" | average list size D₀^{o(1)} = Z^{Θ(e^{2w^.98})} ≫ ρ(d)=2^{O(w^.98)} | correct and properly flagged |

**Not checked (inherited, taken as cited):** SMOOTH §§3–4 apart from the pivot bookkeeping above, MESH §§1–4, the
resultant/exceptional-prime details of QUADRATIC §3, REFRESH (5)–(7) and (9)–(11), INTERSECT (9), SIDESTEP (4), Hughes
arXiv:2612.15815v1, and the GRH-based block masses. I did not run any sweep, and none is applicable.

## 3. Challenges and debate

* **C1. Is anything gained?** The open input is now (RL₀), an avoidance statement with the same shape as RECIP's (RL):
  the actual roots of z²≡−4pg must miss lists of size D₀^{o(1)} per modulus. The genuine gains are (i) no auxiliary
  prime is inserted, so the label population is the original one, and (ii) the free factor l≫K lets BT on l supply
  the 1/φ(K) saving that blocked (B). Against this, the modulus is now composite with 2^{≈9w^.98} roots instead of 2.
  (RL₀) is neither implied by RECIP (RL) nor implies it. The note should say so. By a union-bound heuristic, the
  expected bad count is ≈∑_d|𝔈_d|ρ(d)/d ≤ e^{O(Le^{−6w^.98})} ≪ D₀Z^{−120}, so (RL₀) is not heuristically falsified.
  It is still a statement about the equidistribution of roots of quadratic congruences whose discriminant (≍p) is
  larger than the modulus (≍p^{.05}) by a power of about 20. Duke–Friedlander–Iwaniec and Hooley-type equidistribution
  is not uniform in that regime, which is QUADRATIC's own "large-discriminant" barrier. No route to (RL₀) is offered.
  NULL is the correct triage.
* **C2. Hidden 1/L in (B₀)?** The heuristic size of J(W) is XΛ(W)/(Eφ(K))·L^{−1}·∑_HΛ(H) ≈ e^{9w^.98−w}·XΛ(W)/(Eφ(K)).
  So (B₀) has ample slack, and its only nontrivial content is the 1/φ(K) saving, exactly as in (B). Without the
  progression, (B₀) holds trivially with e^{O(w^.98)}. This is consistent with the note's remark that "all integers m"
  would suffice.
* **C3. Could most of a crowd be spread over distinct H?** Yes, but that case falls into the "C<2n" branch and is paid
  for by the exp(O(T_i)) cell count. This is exactly why the high suffix must be o(w) wide (9w^.98 ≪ T_i·const). The
  choice is tight in one direction: widening the suffix to make H bigger would break the cell budget, and narrowing
  it would push the low primes above Z.
* **C4. Label scope.** §0 says "PROVED (inverse reduction …)". The implication (B₀) ⇒ (5) is unconditional given (1),
  but the distinct-c conclusion in §3 also uses REFRESH (11)–(12), and the nongood-c deletion (REFRESH (6)) uses the
  open single-tag (A′). §0 does place the "iteration handoff" under CONDITIONAL, but "inverse reduction" may be read
  as covering §3's last paragraph.
* **C5. Prior art.** The reciprocal moment (∑±1/l_i ≡ 0 mod d, with a diagonal from distinct primes) is Karatsuba's
  method for Kloosterman-type sums over primes. Korolev handles composite moduli, and Bourgain–Garaev bound sums of
  reciprocals in prime fields. No priority is claimed, but neither RECIP nor CROWD cites this lineage.

## 4. Required fixes (by location)

1. **§0 Label.** Split it explicitly:
   * PROVED: list lemma (6)–(7); (RL₀) ⇒ (B₀); (B₀)+(1) ⇒ (5).
   * CONDITIONAL: §3's distinct-c bound and the handoff. These are on REFRESH (6), (11) and (12), hence on (A′),
     SMOOTH (Q)/QUADRATIC inputs, INTERSECT, SIDESTEP, Hughes and GRH.

   Also update `Review:` to point to this file. (C4)
2. **§0 Result.** Cut it to one sentence (AGENTS §2 format), for example: "Grouping crowds by a common high-block
   suffix reduces (B) to an exceptional-list avoidance test (RL₀) at composite moduli, proved sufficient but open."
3. **Notation collisions (whole note).** These are serious for a hostile reader:
   * H is the high product, but also H(R) (the count) and H_a.
   * M is the m-dyad, but also M(R).
   * B is the low product, but also (B) and B_i.
   * j is the Fourier frequency in §4, but also the quota j.
   * k is the moment order, but also the direct level k (and k₀, k_*).
   * D₀ is a dyad here, but REFRESH's D₀ is (u,x/G).
   * C(c,m) clashes with the constant C.
   * n equals SMOOTH's N.

   Rename them, for example Π_hi, 𝔐, Π_lo, ν, κ_mom and Δ_d.
4. **§2 (B₀).** State explicitly that (m,K)=1 and (m,EW)=1 hold automatically (high primes and q are disjoint from the
   low, band, bank and multiplier primes), and that K includes k₀. Note that (B₀) is applied after summing the (4)
   weights over the classes v.
5. **§4.** List the union parameters (A,y,K,v,j, prefix, dyad pair) and their count Z^{264+o(1)}. Say why j may share
   primes with d (lower high blocks lie below Z^{260}).
6. **§4, "Remaining sufficient test".** Add the C1 assessment: (RL₀) is independent of RECIP (RL); it has 2^{O(w^.98)}
   roots per modulus; it lies in the large-discriminant root-equidistribution regime; and the heuristic union bound
   is not falsifying.
7. **§4 proof.** Add a one-line pointer to the Karatsuba/Korolev/Bourgain–Garaev reciprocal-sum method (C5),
   saying there is no novelty claim for the lemma's technique.

Optional: in §3, say that the cell decomposition happens *after* REFRESH's good-profile pigeonhole, which uses (A′).

## 5. Replay details

Scratch directory `/tmp/tmp.qbBmxoSH5i` (`mktemp -d`), one process, `ulimit -v 2000000`, `timeout 45`,
`uv run --offline --no-project --with sympy`. The script `chk.py` was inline and is not committed; it is fully
described in §2. It ran in a few seconds and exited 0.
