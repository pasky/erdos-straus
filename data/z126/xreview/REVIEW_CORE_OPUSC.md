# Review C of `notes/z126/CORE.md` R2 (§§7–10) at `0e1f20b1d`: independent hostile cross-lab review (Opus 5.5)

**Verdict: ACCEPT-WITH-FIXES.** The fixes concern form, labels and scope. I found no mathematical error.
**Triage:** I agree with NULL for master-file purposes (STATUS delta none, no FRONTIER edit). R2 is a positive re-encoding
of the classical additive Type I criterion inside a depth-five A arm. It also gives explicit sufficient progressions.
It is not a supply theorem, and ES on the §9 progressions is already trivial: they are polynomially solvable classes.
**No CLAIMED proof of ES. No major flaw.**

Read: `git show 0e1f20b1d:notes/z126/CORE.md` (all of it; §§7–10 line by line), plus `scripts/z126_core_r2.py` and the
parts of `scripts/z126_core.py` that it imports (`K`, `E`, `matrix`, `joins`, `cuts`, `divisors`). The diff
`7490ccd99..0e1f20b1d` touches only these two files. The R1 sections §§1–6 were reviewed in A and B; I used them here only as
dependencies.

## 1. Hand checks (all pass)

Notation: `F=(u,v,w)`, `G=(s,t)`, doubled continuants `K`, and `E(F,G)=K(F)K(G)−pK(F₁..)K(G₁..)`.

* **Labels of the arm.** `E₂₀=R=4uv−1`, `E₁₁=e=4us−p`, `E₂₁=2(ve−s)=2b`. The neighbor
  `y=E((u,v,w),(s))=2sK(u,v,w)−pK(v,w)` expands to `16uvws−4sw−4us−4pvw+p`, which equals `4wb−e`. So the transfer's y
  *is* the state neighbor y of (4).
* **(12).** `Ke−4ws=y` holds identically. The condition `d=2` holds iff `ty=1+wR−u=uK−w+1`, using
  `d=2ty−K(u,v,w)` and `K(u,v,w)=2wR−2u`. Correct.
* **The equivalences `y|s ⇔ y|K`, and `y|w−1`.** The forward direction uses `gcd(s,e)=gcd(s,p)=1`. The backward direction
  uses `gcd(K,4w)=1`. `en=4m+1` follows by dividing `y=Ke−4ws` by y. For `w|u²H ⇔ m|X²`, note that `m|X²` means
  `w|u²y²H`, and `gcd(w,y)=1` because `y|w−1`. Correct.
* **(13).** `r|g` follows from `gcd(r,a)=1` and `m|X²`. I re-derived `ez=a+pr` from `4Dra=p+e`, and `4Drz=pn+1` from
  `en=4m+1`. Then `1/(Daz)+1/(pDrz)=ez/(pDarz)=e/(pX)=4/p−1/X`. The unit claims follow from `p∤X` and `p∤z`.
* **Inverse (14).** u, v and b are integral; for b this uses `4w | n(e+y)` and `gcd(n,4w)=1`. `ve−s=b` follows from
  `4w(ve−s)=y(ne−4m)+e=y+e`. t follows from `d=2`, and `y≡1 (4)` from `e≡n≡3 (4)`. The y=1 clause holds: `r|w` follows from
  `r | aw` and `(a,r)=1`. Also `K(u,v,w,b)=Re−4ub` and `p=eR−4ub` hold identically, so `y=1 ⇔ p=K(u,v,w,b)` (the K4
  locus). Correct.
* **§8.** `ne=4wH+1`, `ve−s=b` and `H | np+1` are all correct. Conversely, every arm that passes (11) arises from (15)
  with `4v≡1 (y)` and `w≡1 (y)`.
* **§7 rigid D arm.** `K(1,1,1,c)=8c−3=q`, and `d=2fq−p(3q+1)/4=(qQ−p)/4=4`. The neighbors are `q` and `8f−3p=Q`, and
  the inward label is `K(1,1,1)=4`. Correct, provided `p≡1 (8)`.
* **§9 constants.** `H=11d` and `e=1271+2420j`. `123e=4·11²d+1` holds in both coefficients (156333/156332+1 and
  297660). Every d is ≡323 modulo each prime of `T·491·983` and has `gcd(323,615)=1`, so the d's are prime to
  `123T·491·983`. The progression is reduced and compatible. I checked `gcd(3835969,T)=1`, and `220d | p+e` via
  `3837240=220·17442`. `11∤u` holds since `17442≡7` and `d≡4 (11)`. `gcd(14,55d)=1` since `d≡1 (7)` and d is odd. The D arm
  works with q=5, since `p≡9 (40)`. The parameters are `(D,a,r,z)=(d,5u,11,615u−11)`. The y=1 exclusion holds under both
  orderings: `44∤124` and `4z>124`. The reduced ratio `pr/a` makes the decomposition unique.
* **The Dickson clause.** Half-sum 2 is impossible: `p+4` is a prime ≡1 (4), and `A+C=2` has no divisor ≡3 (4). At
  half-sum 3 the divisors ≡3 (4) are 3 and `(p+8)/3`, both ≡3 (8), and (1) then forces A–D. Admissibility holds at
  primes of T, of the d's (via 491 and 983) and at all other ℓ≥5. Correct.
* **Winding one.** `2399` is prime, `2399≡−1 (16)` and `2399 | 3836001=p+32`. Test (1) at depth one, with neighbors 1 and
  half-labels 2 and 4, holds. Correct.
* **§10 K4 reduction.** `X_j=U(Vj−B)` with `B|S_j` (outer case), and `(pj+1)/4=(jB−V)(jU−W)` with `V|S_j` (inner case).
  All three conventional labels are `<p`. I checked these algebraically, and also on 1000 random K4 instances.

## 2. Independent replay

I used my own continuant, E, matrix and Miller–Rabin code, without importing the author's arithmetic. The only exception is
the §9 join, where I called the author's `joins` formula to *construct* the word and then verified it with my own matrix
code. Scratch was in `mktemp -d`, with `ulimit -v 1e6` and runs under 90 s.

* **Author script.** `scripts/z126_core_r2.py` runs green.
* **§10 transfers.** All four transfers reproduce the states, `(e,n,D,a,r,z)` and triples exactly, and the triples are
  verified with `Fraction`: 2521 ×2, 4545, and 3835969, which gives `(959310, 2895284790, 452475739654543)`. The labels
  are `1271, 11577303191, 123`. `p`, `p+4` and `(p+8)/3` are prime. The 4545 label `E₂₀=111` shares a factor with 4545,
  and 4561 is prime. The D states are `(4,5,767197,4)` and, at 2521, `(4,509,5,6)`.
* **K4 exclusion at 3835969, by a different method.** Instead of the divisor-pair test, I solved directly for the
  remaining K4 variable over all `(W,B)` or `(V,W)` with `WB=S_j` or `VW=S_j`, for `j=1271` and `j=123`. There are no
  K4s with either label. `(909,96,3,1)` is a K4 at p.
* **The §9 family, actually instantiated.**
  * M=3, with `j∈{0,J,2J}` and `J=T·491·983`: I built the CRT progression and took a 51-digit probable prime in it.
    All three A arms have state `(2;x,5,29+55j)`. The transfer gives `n=123`, and the parameters match the claimed
    `(d,5u,11,615u−11)`. The contents are 1, the triples are distinct, and the joins with the rigid D arm return. I
    checked the return relation `c≡0 (p)` and `M(G)=(d,c/p,pb,a)` with my own matrix code, and 3 is a depth-6 cut.
    `2399 | p+32`.
  * M=2: the same checks on a 35-digit probable prime for which `p, p+4, (p+8)/3` are all probable primes. This is a
    numerical instance of the Dickson clause.
* **F1 falsifier screen (bounded).** I enumerated every (3,2) label-2 arm passing (11) through the §8 parametrisation,
  in the box `v,w≤300` (b is bounded by the size of u). The counts were:

  | n | arms found |
  |---|---|
  | 2601, 3025, 9409 (odd squares) | 0 |
  | 2521 | 6, all with y=1 |
  | 3361 | 6, 2 of them with y>1 |

  This is consistent with ET Prop. 1.6. It is a bounded screen, not a proof.

## 3. Findings and required fixes

* **R1 (§0 R2 label line, form).** "§§7–10 PROVED … §10 finite example EVIDENCE" is self-contradictory.
  * Write instead: "§§7–9 PROVED (§9 infinitude rel. Dirichlet; the minimality clause CONDITIONAL on Dickson)".
  * §10 should be CERTIFIED. It consists of exact integer identities plus the §10 reduction for the K4 exclusion, and it
    now has an author engine and this review's independent engine, with brute-force K4 coverage.
* **R2 (§0 R2 result and §9, scope).** All primes in the §9 progressions have *unrestricted winding-one* solutions
  (`2399 | p+32`). So §9 never instantiates the motivating "hypothetical global odd minimum three".
  * This is disclosed only at the end of the §9 body. State it in §0.
  * Explain why 2399 is in T. It plays no role in any step: 220, 7, 11², 9 and 40 do all the work. Alternatively, drop
    it; the proofs are unchanged, and only the min-one remark is lost.
  * Either way, §9 is evidence about how A-arm refits *combine*, not about the hard regime.
* **R3 (§8, rigor).** "In the presence of the D arm these form returns, so no additional no-wrap filter is needed at a
  prime" is asserted without proof or reference.
  * Cite the lemma (that labels on a return at a prime are units), or prove it.
  * Otherwise say: "the ES identity holds regardless; it is Type I with unit factors iff `p∤X`, which is checked".
  * The §7 proof uses `p∤us` only for `gcd(s,e)=1`. §8 constructs (12) and (11) directly, so only the Type I *label* is
    at stake.
* **R4 (§0 R2 result, precision).** Change "pays Type I even off the K4 locus" to "from an arm off the K4 locus
  (`y>1`, i.e. `K(u,v,w,b)≠p`)". The triple-level statement (no K4 exposes the triple) is shown only at 3835969.
* **R5 (§7, form).** The terms "prices", "A—D—D", "no-wrap" and "contents" are used without definition or anchors.
  Add pointers into MIN §§2–3 and TILT §§1, 4, 6. "Prices 3,4,3" is not used by any deduction and can be dropped.
* **R6 (§0 Review).** Record this review.

Two remarks need no fix.
* The 2521 additions are both y=1, i.e. K4-locus arms, so they are formal winding-one payments in disguise. The note says
  "Both have y=1", which is fine, but it could add that this means K4.
* §§7–8 are honestly scoped as divisibility tests on actual divisors, not supply ("not a way of forcing their
  existence"). The Gap paragraph is accurate.

## 4. Coverage, and what I did not check

**Checked:**
* §§7–10 line by line, by hand.
* All finite claims in §10, independently.
* The §9 construction, instantiated at M=3 and M=2, including the Dickson clause.
* The F1 screen, in a bounded box.

**Not checked:**
* TILT, EISEN, MIN and MINWIND themselves.
* The R1 claim that test (1) is sufficient. It was used, not re-proved. The §9 joins were checked only as matrices
  built by the author's formula.
* Priority: the elementary Type I divisor test is classical, as the note concedes.
* §§1–6 (R1, reviewed in A and B), except where §7 depends on §1 (2).
