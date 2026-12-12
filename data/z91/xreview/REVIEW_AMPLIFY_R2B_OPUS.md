# Hostile cross-lab supplement (Opus): z91 AMPLIFY R2b, `0144aa2c5..7f27c0d17`

**Scope.** This supplement covers the exact commits in that range:
* `fbb667f05`: credits and replay records.
* `7f27c0d17`: new §§13–14, `scripts/z91_amplify_grid.py`, and the §0 update.

I reviewed them through `git show`/`git diff` only. Dependency consulted: `DEDEKIND_ES.md` Thm 4.5 / Cor 4.6. R2c is not
covered here.

**Bottom line.** Every stated claim in §§13–14 is correct, and I replayed all of them independently. However, the "exact
necessary identity" of §13 is, verbatim, equivalent to its own hypothesis: the product equals `(∏b_x)(Z^n+1)`, and
`∏b_x≢0 (p)` simply says that no b_x vanishes, i.e. that there is no hit. The polynomial adds no information. §14's
perturbation result is an immediate corollary of this. The "what is lost" observation applies only to odd g, which is
about half of the hit cells. Triage NULL with no STATUS delta stands. ES remains open. There is no required mathematical
fix; there are two scope "shoulds".

## 1. `fbb667f05`

* §12 now cites `notes/z90/JOINT.md` §5, as requested (S3).
* §§9–10 are relabelled as Opus-replayed (O5).
* The Review line is accurate.

## 2. The arithmetic HJ application (correct)

* For x∈N with xy=pg+1, g|x+1 ⟺ g|y+1, because xy≡1 (g).
* With j=(x+1)/g and k=(y+1)/g we get p=gjk−j−k. Then p/x=[[k,g,j]] is a length-3 Hirzebruch–Jung word, with:
  * j,k≥2, because x>g forces j≥2 (and likewise y>g forces k≥2);
  * g≥2;
  * (x/p)=−1.
* `DEDEKIND_ES.md` Thm 4.5 (for n≡1 (4)) then gives one of its five ES cells.
* g=1 means x | p+1 with x a non-residue, which is the λ=2 boundary certificate of Cor 4.6.
* Replay: all primes p≡1 (8) below 30000 (5,642,916 negative x). Every one of the 26,158 hit cells satisfies p=gJK−J−K, and
  the Thm 4.5 five-condition disjunction (4|x, 4|y, 4|g, 4|J or 4|K) holds with **0** failures.
* The note correctly does not claim that this family covers all solutions.

## 3. §13: CRT digits, bounds and the product

**Checked by hand and replayed for every negative x, p<30000:**
* The first lattice has p+1 points and the second g+1. Diagonal adjacency holds ⟺ g|x+1.
* j=[(x+1)/g]_p and k=[(y+1)/g]_p.
* L=(xk−j)/p and M=(yj−k)/p are integers in [0,x)×[0,y), with gj=L+xM and gk=M+yL.
* L=0 would force M−1≡y (p) with M−1∈[−1,y−2], which is impossible. Likewise M=0 is impossible, and so is the top corner
  (gj=pg).
* So a=L−1 and b=M−1 are the unique CRT digits.
* a+xb=p·t_x with t_x=[−(x+1)/p]_g.
* a=0 ⟺ b=0 ⟺ g|x+1, by the mod-p congruence.
* Swapping x and y swaps (a,b).

All of these assert.

**Product (correct, but tautological).** a_x≡−xb_x (p), and N is the root set of Z^n+1. Hence ∏(a_x+Zb_x)=(∏b_x)(Z^n+1).
* Since 0≤b_x<y<p, `C≠0` ⟺ every b_x≥1 ⟺ every t_x≠0 ⟺ there is no hit.
* Moreover b_x=⌊p·t_x/x⌋ with t_x=[−(x+1)/p]_g. So evaluating C mod p "independently" means deciding whether any
  g|x+1, which is the original question. The Z-dressing (degree, internal coefficients) is forced by the congruence alone.

*Should (scope):* §13 should state plainly that the identity is equivalent to nonpayment and is therefore a re-encoding
(B2), not a constraint. The current text ("the unproved part is to contradict nonvanishing from independent information")
is accurate but undersells this.

**Script replay.** `z91_amplify_grid` reproduces the following, matching the note:

| p | hit cells | repaired coefficient |
|---|---|---|
| 1201 | 5 | 798 |
| 2521 | 2: (29,1304,15), (87,1275,44) | 701 |
| 3361 | 4 | 190 |

Independently, computing C′=∏b_x mod p directly over all negative x, with the repaired digits on hit cells, gives the same
values: 798, 701 and 190. This confirms that the expanded polynomial is just C′(Z^n+1).

## 4. §14: the perturbation

**What it preserves (correct).** On hit cells, the note changes the diagonal displacement (1,1) to (1,2) for x<y and to
(2,1) for the reversed orientation. I checked this by hand and in the replay (all 26,158 hit cells, p<30000):
* With x≡−1 (g), the CRT number is p·t where t=[1/p]_g≠0, so both digits are positive.
* a=x−1 would force b=y−1, i.e. pt=pg, which is impossible.
* x≥2g−1 and y≥3g−1 give p/x>2, hence b≤y−3.
* The top corner would need x≡−1/2 (p), which is a residue when p≡1 (8).
* j and k lie strictly in (0,p), and xk−j=pL, yj−k=pM.
* The swap is valid, since b+ya≡0 (p).

All of these assert. The product's form survives. In fact the lesson is stronger: **any** digit change keeping a≡−xb (p)
and b≢0 preserves the identity, and that is precisely why the product cannot see hits.

**What it destroys (correct for odd g only).** j changes from the residue rule (x+1)/g to (1+2x)/g. A symmetric
single-residue rule F_g needs F_g(y)≡yF_g(x) (mod g); at x≡y≡−1 this forces 2F_g(−1)≡0. That gives vanishing for odd g
only.
* For **even** g, F_g(−1)=g/2 is a symmetric uniform alternative. The CRT number is p·t with t≡g/2·p⁻¹ (g), which is
  nonzero, so its digits are positive. It preserves the product form on those cells.
* Empirically 12,412 of the 26,158 hit cells for p≡1 (8)<30000 have even g.

So the "common arithmetic rule" loophole that §14 leaves for a positive argument covers only the odd-g hits. *Should
(scope):* say this explicitly.

## 5. Scope and labels

* The §0 sentence ("An exact product detects any negative diagonal hit, but one-step perturbations on hit cells preserve
  its proposed nonpayment form") is accurate.
* Citing `DEDEKIND_ES.md` Thm 4.5/Cor 4.6 is correct. Thm 4.5 is PROVED by a mod-8 cell enumeration plus a brute-force
  check to 10⁶.
* The screens are fine. Nothing breaks B2.

## 6. Verdicts

| item | verdict |
|---|---|
| HJ application (g\|x+1 ⇒ ES(p)) | PROVED rel. `DEDEKIND_ES.md` Thm 4.5/Cor 4.6; replayed on 26,158 cells |
| §13 CRT digits and bounds | PROVED, elementary; replayed for all negative x, p<30000 |
| §13 product identity | correct, but equivalent to nonpayment (re-encoding; should-fix S4) |
| §14 perturbation (preserved) | PROVED; a corollary of the product depending only on a≡−xb, b≢0 |
| §14 "what is lost" | correct for odd g; even g (~47% of hits) escapes (should-fix S5) |

There is no promotion and no candidate proof or disproof.

**Not checked:**
* I did not re-derive Thm 4.5's mod-8 cell table.
* I did not check whether even-g symmetric repairs stay inside the rectangle for every displacement choice. Only digit
  positivity was argued.
