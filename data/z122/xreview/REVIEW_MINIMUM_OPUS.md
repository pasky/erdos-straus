# Hostile cross-model review: z122 MINIMUM (Opus 5.5, of Astra work)

Target: `git show f90e6f480:notes/z122/MINIMUM.md` (diff `b417d43b5..f90e6f480` contains only that note: no scripts and no data).
Context read: z121 CROSS §§2–4, z107 POTENTIAL §§1–2 (donor and depth definitions), FRONTIER §2.1 (★), and the STATUS §1D g(p) row.

**Verdict: ACCEPT-WITH-FIXES** (the fixes are minor and concern form and scope; there are no mathematical errors). Triage: **METHOD-CX** (preferred over BARRIER-SCOPED, consistent with CROSS). It gets one FRONTIER §6 clause, merged into the existing z121 CROSS/ESCAPE line. STATUS delta: none (agreed).
No CLAIMED proof, no major flaw and no service issue.

## 1. What was checked, line by line

**§1 set-up.**
* Checked the slot table (X: h=wu−p, N=pX; C: h=wC−1, N=pC; Y: N=Y). I re-derived the lowest-terms claims.
* Checked the two-unit-fraction criterion (ab|N, h|a+b, displayed g) and the donor clause 4h|a+b. N is odd, so a,b are odd and 4|g iff 4h|a+b.
* Checked the no-p² argument for both w. For w=4 the interval (p/4, p/4+O(1/8)] is empty. For w=2 only (p+1)/2 survives, and 2p/(p+1) lies in (3/2,2).
* Checked the h mod 4 classes.
* Checked the reciprocity sign identities: χ_p(ABh^i)=(−1/AB) on donors, and (p^iAB/h)=−1, (AB/h)=1 on targets.
* Confirmed that the depth condition (both even slots divisible by 4) is *equivalent* to (−1/AB)=−1, since A,B are odd and p≡1 (4). So the "deep donor" population of §0 is exactly z107 POTENTIAL's depth ≥2 one-odd donors. Without depth, the E=1 states (h=1, A=B=1) appear, as the note says; my replay confirms this as a positive control.
* **Coverage of the minimisation space:** w=4 covers every positive 4/p triple with any distinguished slot, with repeats allowed. w=2 covers every deep one-odd 2/p donor. The legs are written p^iA, B with p∤AB, and p may sit in g freely. At Y, i=0 is forced because N=Y is prime to p. The note leaves this implicit, but its §2 argument never needs i=1 at Y.

**§2 exhaustion (decisive).** I checked every case.
* (h,QR)=1 and (AB,QR)=1 is impossible by wAB|h+1 and h|A+B.
* Slot C is impossible whenever (h,QR)=1.
* J|AB with j≥1 gives ab≪P^{0.1}, l≪P^{0.1}, then b=13l at X and 13b=l at Y. That forces (b,l)=(13,1) or (1,13). Both have l odd, so 4h∤A+B, so the state is not deep. The target condition 52j|14+jJ leaves j∈{2,14}, and the residues 34,18,30,22 are all ≠38 (mod 52).
* At h=13, AB|7QR. Of the residues 1,7,17,35,23,15,37,5 mod 52, only {Q,R} is a coprime opposite pair; 15+37 is excluded since 7Q and 7R share 7.
* J|h:
  * If the other prime divides AB, there is a genuine nontrivial linear relation with coefficients ≤13P^{0.1}+O(1) ≤ P^{1/4}.
  * Otherwise wABd=h+1. The three size subcases are correct (sign, factor 13, parity). The case A=1, B=13 is not deep, and 4h∤14 anyway. On the target side the residues ρm mod 52 never equal 51.
* The case split is complete: (h,QR)=1 with (AB,QR)=1; (h,QR)=1 with J|AB; J|h.
* The least-nonresidue claim holds: (−13/Q)=1 and (−13/R)=−1, and every other prime below R is ≤10L with p≡1.

**§3 (ν, quadratic).**
* Re-derived the donor equations, all six paid denominators, the formulas (2), and the claim that all of them are 3 mod 4. I checked these numerically at actual primes (§2 below).
* X: re-derived Kj=p²+4Dc², and c/a≤(K+p)/(K−1), which gives j∈{13,14}. Both are excluded because j≡3 (4).
* C and Y: re-derived Kj=p+4Da² and Kj=1+4Db², and j=O(1) via 4Dea=O(p) and 4Deb≤2p+o(1). Then j/13−1/(4De²)=O_P(1/p). This is impossible for an integer j≥3, since 13/(4De²)≤3.25.

**§4 (λ, μ, affine) against z121 CROSS §4.**
* (3) is correct. (q,α)=1. g=(α,C) divides i−1 (row 1) and is 1 (row 2). |C/g|≥P/2 (tight case |i|=4 gives 0.58P). C/g divides 14−i or 168−13i, both nonzero and <P/2.
* X type II: the forced α|q contradicts α>1 (it replaces CROSS's parity step).
* X type I: Cb=pt+qc, b≍a, Dc|t|=O(1), and e | 4Dt²+(q+α)². The t=0 case gives (a,b,c)=(α,q,C), and C|α+q contradicts the bound above.
* C slot: the unequal case forces α=4DCb² or C=4Dαa², which contradicts the gcd bounds; row 1 needs T>|i−1|, which holds. The equal case uses p≡1 mod a; a=C/g is prime to QR except for λ at i=0, and a≤P²≤10L. In the exception, M odd gives 2D=M, impossible.
* Y slot: I re-derived the eliminated identity, the nonvanishing (no divisor of q that is ≡3 (4) and below B; j≥B gives C≥αB>|C|), the divisor-bound branch, and G(a−b)²=lK²+CK−α. The Pell spacing gives O(1+J) per (D,e), with J≪N^{1/3}. The total is N^{2/3+o(1)} per label against ≫_P N/log N primes.
* This is a faithful adaptation of CROSS §4 with correct new obstructions, and the attribution is present.

**§5 (CONDITIONAL).**
* Every relevant slot number factors as ((h+1)/w)·(prime ≡1 mod 4h), and the size test then kills every split.
* I recomputed the subset products of {7,17,35,43} mod 52. They match the listed 16 values. Only {17},{35} is a disjoint opposite pair.
* The admissibility checks are correct: at Q,R, f and f′ the forms are nonzero mod those primes, and outside the modulus the number of forms is far below l. The forms are pairwise non-proportional (F_1=G_1 is discarded). The quantitative prime-tuples form is genuinely needed to beat the §4 Y-slot exceptions; the note says so.

**§6 (commentary).** I checked the ★ triple: 4·4·B·C−4−B=p with B=(p+4)/f, C=(f+1)/16. X_f is divisible by QR, t is odd, and the f′ narrow test passes. No overclaim: the note states explicitly that a proof still needs B2.

## 2. Independent replays (scratch code in /tmp, not committed; ulimit −v 2 GB, one process, under 1 min each)

1. **Modular exhaustive replay of §2 (C, my own code).** I modelled p by its congruences: p≡1 mod every n≤10L prime to QR, p≡−13 mod Q,R, Q,R∥p+13. For both w and all three slots, I enumerated every h≤L with the right class mod 4. I took every divisor n0 of (h+1)/w prime to QR, times every Q^aR^b (for C, every divisor of (h+1)/w), with hAB≤L, every coprime split, i∈{0,1} (i=0 at Y), the h-condition prime by prime, and depth. Q^2- or R^2-level conditions were flagged as unknown.
   * The literal L=P^{2.1} is useless at feasible P: 13QR≤P^{2.1} needs P^{0.1}≳16, i.e. P≳10^{12}. So I replayed with L=K·QR.
     * (Q,R)=(3137,3259) at K=14 and 50.
     * (Q,R)=(5009,5443) at K=14.
     * Both pairs are ≡(17,35) mod 52 and have no linear relation with |coefficients|≤P^{1/4}.
   * In every run the sublevel is **exactly** the four ordered entries (Q,R,0),(R,Q,0),(Q,R,1),(R,Q,1) at w=2, X, h=13, which is the three stated states. The only flagged item was Q²|p+13 or R²|p+13 at h=13, which the exact valuation in (1) excludes.
   * Positive control: dropping depth yields the E=1 states.
2. **Toy replay of §§3–4 at actual primes (Python/SymPy).**
   * Setup: (Q,R)=(641,607), P=600, H=6, so i∈{−4,0,4}. The primes p≈10^{24} satisfied p≡1 mod 8·9·25·49·∏_{11≤l≤37} l and p≡−13 mod QR exactly; this is a weak form of (1).
   * The script asserts both donor identities, integrality of (2), and that the paid denominators are pC_λ, pY_μ and X_ν.
   * It then fully factored the three slot numbers at all 18 labels K and searched every coprime split. Result: **no hit** on any of the 3×18 slots at 6 primes.
   * This is evidence only: P is small, i is restricted to three values, and the C-slot equality case relies on p≡1 mod a, which is not imposed here.

**Not checked:**
* the asymptotic Y-slot count numerically;
* PNT and prime-tuples inputs (standard);
* §5 numerically (that would need simultaneous primes);
* the sublevel at L=P^{2.1} literally (out of reach);
* priority against external literature;
* any global ES search.

## 3. Critique and required fixes (by location)

1. **§0 Label.** List the divisor bound, used in §4 Y, among the inputs; CROSS lists it. Quadratic reciprocity is a theorem, not a hypothesis; "elementary" suffices. Say that the result holds for each sufficiently large P, with p tending to infinity after P is fixed.
2. **§0/§1 Scope: add scale and objective.**
   * Since P is fixed first and p≡1 mod lcm(n≤10L), we have L≪log p. The trapped optimiser therefore sits at height ≪log p.
   * The "unbounded factor" is L/(13QR)≥P^{0.1}/16. It is nontrivial only for P≳10^{12}, so the statement is purely asymptotic.
   * The theorem minimises the note's own height E=hAB. It is **not** about MIRROR's D-minimum or ESCAPE's restricted minima. State that the CROSS gap "minimality unused" is closed only for this objective.
3. **§2 "Neither is deep".** This is true, but give the reason: l∈{1,13} is odd, so A+B is odd, which is incompatible with AB|N odd; equivalently 4h∤A+B. Readers will otherwise look for a sign computation.
4. **§2, target residues "17,35,29 or 23".** The value 29 (Q², R²) is redundant, because h|p+13 and Q,R∥p+13 force ρ|QR. Harmless, but say "ρ|QR".
5. **§5 priority.** The w=4 part of the strengthening (no ordinary label h≤H) is a form of the already-recorded "unbounded finite g CONDITIONAL on Dickson" (STATUS §1D). Cite it, and state that the novelty is the joint donor sheet plus the companion-level exclusions.
6. **Notation collisions:**
   * N: denominator in §1, dyadic scale in §4.
   * C: slot in the table, affine constant in §4.
   * g: leg scale in §1, gcd in §4.
   * J: exceptional prime in §2, norm in §4.
   * a,b: reused for cofactors in §2.

   Rename at least N and C in §4.
7. **§1, "These computations work for an indivisible odd square input on units too."** This is unclear: rephrase it as an F1 statement or delete it. Also make explicit that i=0 is forced at Y.
8. **Triage/Review fields.** Update Review to point to this file. METHOD-CX is preferred.

**Falsifier screens F1–F4:** adequate. There is no square, composite, 8/p or fixed-line inference.

**Overall assessment.**
* The theorem is correct as scoped, the mechanism is the familiar CRT "p≡1 locally" trap, and the new content is real but modest:
  * an exact global sublevel on both sheets;
  * a donor/target crossing;
  * robustness of every paid companion under all three slots and displacement through P/100.
* It does not touch B2 or ES.
