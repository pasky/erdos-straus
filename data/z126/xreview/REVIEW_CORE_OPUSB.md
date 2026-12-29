# Hostile cross-lab review of z126 CORE (Opus 5.5, reviewer B)

Reviewed: `notes/z126/CORE.md` and `scripts/z126_core.py` at `c643580e5` (the diff `c284767f2..c643580e5` contains only these two files; no data).
Focus: §§5–6, all conditional claims and new quantifiers, with §§1–4 checked where §5 depends on them.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof, and no major flaw in §5 or §6. Two of the stated sub-claims are false: §0's "entire cut matrix" and §1's "h=1". Neither is used by §4's finite result or §5's theorem, provided "primitive" means only that the shrink gcd g is one. Both need to be fixed before export.
**Triage:** I agree with METHOD-CX / BARRIER-SCOPED and with "STATUS delta: none". At most this is one merged FRONTIER §6 line.

## 1. Coverage

All runs used a fresh `mktemp -d` scratch directory, `uv run --offline --no-project`, `ulimit -v` ≤ 1 GB and one process per run; each run took under 90 s.

| item | how checked | result |
|---|---|---|
| script replay | ran `z126_core.py` at `c643580e5` (0.26 s) | all assertions pass. 9 triples, 21 pivot labels, 71/27 arms, 7,668 joins, 12,853 middle labels (first three 3, 843, 1263), 2,520 all-cut misses, 64 common-b=3 records, and `{43,59}`, `{23,111}` paid at half-sum 6: **all match §4** |
| ES triples at 2521 | independent brute force over x and y with `Fraction` | 9 triples; the 21 pivot labels are recomputed and equal the script's |
| §3 exit | exact arithmetic | `1/748+1/4004+1/42899857=4/2521`, `Y₂₇=17017=7·11·13·17`, `17+91=4·27` ✓. Hand check of L′ from (5)–(6): `v=2`, `5047=103·49`, `u=13`, `s=49`, `e=27`, `t=9`, `w=3` ✓ |
| (5)–(6) completeness | refits implemented independently from divisor arithmetic only, compared with the walk's (3,2) arms | equal on all 46 states (x,y,b) at 2521 |
| walk completeness (§4) | hand proof of the step bound. On a minimum-sum prefix shuffle, an increase δ≥√p propagates under both (9) inequalities, which contradicts an endpoint ≤4. The script's range includes `1+k⌊√p⌋` | sound |
| identity (3) | 70 instances of `E(i,k+j)E(i+j,k)−E(i,k)E(i+j,k+j)=pK·K` on the L word | 0 failures. The `(p+8)/3` class step and the Type II offset bound were checked by hand |
| §1 g-primitivity | the script's `gcd==1` assertions, run over 35 primes `p≡1 (8)` below 8000 | never violated |
| §1 h claim | the same run, measuring `h=gcd(F[1::2],G[0::2])` | **false**, see F2 |
| §0 cut matrix | full rectangles of the L and L′ joined words | **16 of 45 cells change**, see F1 |
| (2,14,159),(318,7,4) | the triple `(636,70588,5611746)` is in the brute-force list; labels 23 and 111; half-sum 2+4=6 | ✓ |
| 4545 pair (F3) | shear product `c≡0 (p)` and matching G matrix | ✓ |
| §4.3 example arms; Type-A miss at 2521 | both arms are present with b=3; 4×4×4=64 joins. No label-2 (1,4) arm with t=k=1 exists | ✓ |
| §5, line by line | by hand; details in §2 below | sound |
| §5 numeric instances | p = 9241, 13441, 21001, 74761 (≡1 mod 840, with r≡5 (8), r∣2p+1 and r′∣p+1; the (7)/(9) primality conditions are **not** imposed) | arms have labels 2 and 4, `x≡y≡1 (4)` on the left and `X≡Y≡5 (8)` on the right, `xy−dz=p`; all 4 joins pass the shear check with 3 in the middle; the peel Type II triple `(X_R, 2pX_R, 2pX_R/r)` sums exactly to 4/p |

**Not checked:**
* EISEN §10 realization and EISEN (7) in general (one instance only);
* §4 item 2, the trace test (MINWIND §7 and OFFAXIS §1 conventions);
* §3's rigidity proof ("whole-matrix scaling cannot change a higher winding to one");
* the F4 cross-reference to TILT §5 at 3361;
* López naming and priority;
* any prime with global odd winding three.

## 2. §5: the deductions, step by step

* **Fixed pivots.** These are j∣A+C and F∣1+4h, with j≤J₀. Since `X_j=S_j·P₁` and `Y_j=S_j·P₂`, with P₁, P₂ and p all ≡1 mod L and j∣L, every divisor residue is a divisor of S_j. Two such residues sum to at most `2S_j=(j+1)/2<j`, so no pair is opposite ✓. All three lowest-terms conditions hold: `gcd(j,S_j)=gcd(j,X_j)=gcd(j,Y_j)=1` ✓.
* **(8).** Every divisor of p+4h that is ≡3 (4) is either a fixed F or `F·T_h` with F≡3 (4), and `J=(1+4h)/F≡3 (4)` so J≥3 ✓. The quantities h≤B² and J₀=1+4B² cover AC≤B²/4 and A+C≤B ✓.
* **(9), the inverse pivot.** `S_F W=Y_q`. Multiplying by `4S_F` makes all divisor residues positive and at most `4S_F²`, hence never opposite for large q ✓. The discriminant `16h²−4J` is a non-square because `J≤(1+4h)/3<4h−1` ✓.
* **(10), the linear moving pivots.** The divisors of pN are d and pd with p∤N, and `p≡−4h (q)`. The gcd cancellation is legitimate because N is coprime to q. The bounds `l≤(J+1)(4h+1)` and "smaller ∣ l ∣ S_F" hold. Bounded data give an affine identity in q, and evaluating it at q=F gives `S_F/l+s≡0 (F)` with both terms at most S_F, which is impossible ✓. For S_q the identity cannot even hold, since its slope is 1/(4l) and k is an integer; this is harmless.
* **Bullet 3.** It follows from bullet 2, because each depth-2 label `4us−p`, `4uv−1`, `4st−1` of a one-turn word is the q of some depth-1 pair and pays at `us`, `puv` or `pst` (EISEN (7); one instance checked).
* **Arms.** By hand: `K((r+3)/8,1,1,1)=r` and the deleted-first value is 4, so `E₁₄=2` or `4`. With `y=(u+3)/2` (left) or `(p+1)/r+3` (right), the classes come out as stated ✓.
* **Peel.** `u=8l−1` and `X_R=lr` with `r=2R−1`, so `1+r=2R` gives the pair. This is a genuine Type II ✓.
* **Minimum three.** It follows from `p+4=5T₁` (no divisor ≡3 (4)), and (2) is forced by `p+8=9T₂` with T₂≡1 (8) ✓.
* **Admissibility.** The values at p=−1/2 and p=−1 are nonzero: all linear forms are, and the (9) roots `F=4(1+4h)/(8h−1)` and `F=(1+4h)/(4h−1)` are both less than 3. Primes up to the degree divide M; the constant term is 1; t≡0 at ℓ∣M stays reachable after the CRT restriction because the r are coprime to M ✓. Schinzel H applies.
* **The linear-forms alternative.** The bounds `dak≪X` and `q∣4da²+1` give k≪a. For a≤X^{1/3} the condition is `b∣Ja²−4hka+k²`, which is nonzero by the non-square discriminant. For a>X^{1/3} one has dk≪X^{2/3}, and the norm equation has right-hand side `16h²+4R>0` because `R≥1−J`. The ideal-count and unit-count steps and the R=0 case (O(√X)) are all sound, giving O(X^{2/3+ε}) bad p against X^{1−o(1)} good ones ✓. This is still conditional, on k-tuples in one variable, and is labelled so ✓.

**§6.** The statements are honest and consistent with the data. The central exclusion holds for all 7,668 records. The outer exclusion fails on 5,148 of them. The successful b=5 uses `2p+5=103·49`. There is no (1,4) t=k=1 label-2 arm at 2521. There is no overclaim.

**Debate point (no fix required).** §5 compares half-sums at different depths: depth-5 cuts for winding three and depth-1 cuts for winding one. At the primes it produces, the exit is already given by the arm's own outer label, R=4s−1. So the theorem refutes only "search the small middle inventories", not "leave the middle". The note's scope sentence says exactly this and should stay.

## 3. Required fixes

* **F1 (§0 Result; also §2, "both depth-two labels").** "Preserves the **entire** cut matrix" is false. In the arm's coordinates the refit preserves the state (4) and every cell with i≥2 and j≥1, and therefore all later runs and the half-sum. It changes row 0, row 1 and column 0. At 2521, 16 of the 45 cells of the joined rectangle change, including the middle-antidiagonal cell (6,0) (1024123 → 2304523) and all three depth-2 labels: `E₀₂=4st−1` (13471 → 1763), `E₁₁=e` (847 → 27) and `E₂₀=R` (3 → 103). Restate accordingly. §4's claim still covers the changed middle cell, because L′ is itself an optimizer.
* **F2 (§1, last paragraph, "So the right arm even has h=1").** This is false. At p=3121 (p+4=5⁵, so the minimum half-sum at exact winding three is 3), the right arm `((3,24,4),(261,31))` has label 4, X=85≡5 (8), g=1 and **h=3**, and it joins straight at 3 with a label-2 arm (shear check passes). Another case is p=2713, with `((1,5,2),(715,3))` and h=5. What the data do support is `X≡1 (4h)`, so h is odd. Delete the claim or replace it with that, and define "primitive" everywhere (§§0, 3, 4.1, 5) as **shrink gcds g_L=g_R=1**. "Both power gcds one" in §3 is a fact specific to 2521 (it is true there).
* **F3 (§0 and §4.3).** "All three-pivot tests at **all eligible cuts**" should read "at all cuts of depths 2, 6 and 10". The script tests nothing at depths 4, 8 or at odd depths.
* **F4 (§5, notation).** H is used both for B² and for (5)'s bound. J is used for J₀, for (1+4h)/F and for TILT's matrix. Rename them.
* **F5 (§0 Review/Label).** The §4 CERTIFIED arithmetic now has a partial independent replay (this file: triples, pivots, refit completeness and the exit). State the coverage as in §1 above. It is also worth writing the peel's Type II triple `(X_R, 2pX_R/r, 2pX_R)` explicitly in §2 or §5.
