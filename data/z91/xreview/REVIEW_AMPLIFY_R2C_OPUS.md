# Hostile cross-lab supplement (Opus): z91 AMPLIFY R2c, `7f27c0d17..42090633b`

**Scope.** This supplement covers the exact commits in that range:
* `df47646ab`: the S4/S5 fixes.
* `42090633b`: new §§15–16, `scripts/z91_amplify_shift.py`, and the §0 update.

I reviewed them through `git show`/`git diff` only.

**Bottom line.** Everything stated in §§15–16 is correct:
* the Fermat-quotient evaluation (15);
* the coset-rigidity theorem and its inversion extension;
* the sharp linear test;
* the finite inference at 3361, which I replicated with an independent engine.

The inference is genuine in its direction, from high rows to low rows. Its 24 forced directions have rank 9 with heavy
redundancy. As the note itself says, it is **table recovery**, not hit-forcing. At a hypothetical failing p the same
constraints would recover the true table and its nonzero predictions. Triage NULL with no STATUS delta stands. ES remains
open. There are no required fixes.

## 1. Previous fixes (`df47646ab`)

* **S4:** §13 now states that the display, including C≠0, is **equivalent** to the absence of diagonal hits. Done.
* **S5:** §14 now notes that the class g/2 survives for even g, and §0 says "§14's obstruction requires odd g". Done.
* The Review line is accurate.

## 2. §15: exact evaluation through Fermat quotients (correct)

**Inputs.** Q(r+pc)≡Q(r)−c/r and Q(uv)=Q(u)+Q(v) both hold for integers, before reduction. Q(p−r)=Q(r)+1/r, since
Q(−r)=Q(r).

**Derivation.**
* From xy=1+pg: g≡−Q(x)−Q(y).
* j≡(x+1)/g and k≡j/x.
* From xk=j+pL: L/j=Q(j)−Q(x)−Q(k).
* Subtracting 1/j=g/(x+1) gives (15) exactly.
* z_y=−z_x follows from a≡−xb and x/j=1/k.
* C=∏_{x∈N} b_x=∏ a_x=∏ j·z_x, because inversion permutes N.

**Replay** (true Q computed from r^{p−1} mod p², all negative x at p=1201, 2521, 3361 and 4513):
* g matches its formula, and so do 1/j and 1/k;
* z_x·j equals a_x=L−1;
* z_x+z_y=0.

All of these assert. C=0 at all four primes, consistent with their hits.

**Global cancellation (correct).**
* ∏k=∏j over N, and ∏x≡1 (p) because n is even. Together these give ΣL/j≡(∏x−1)/p.
* Pairing x with y gives Σ1/j=(1/2)Σg, since x+y+2≢0. Also −ΣQ(x)=(∏x−1)/p.
* So only Σz=0 results.

The even-moment remark is a correct triviality.

**Coset rigidity (PROVED, checked).**
* The homogeneous system forces D to be even with D(1)=0.
* Induction on a: the circular-gap step gives b<a and c<p/a with br≡±c. Then
  D([ar])=D([b·ar])=D(±ac)=D(a)+D(c)=D(a)+D(r).
* Iterating through ord(a), which divides p−1 and so is invertible mod p, gives D(a)=0.
* The converse is direct.
* Independent exact-elimination replay at p=97, 193, 241, 313, 337, 409 with A=2,3: the nullity always equals
  #cosets−1. For example, (241, A=2) has 10 cosets and nullity 9; (337, A=2) has 8 cosets and nullity 7.

## 3. §16: the inversion extension and the sharp linear test (correct)

**High-region pairing.**
* The only problematic case is x<p/8, y>7p/8. Doubling x and halving y (2∈H) terminates:
  * if y is even, y/2∈(7p/16,p/2), and negation makes the pair high;
  * otherwise (y+p)/2 stays above 7p/8, while x doubles.
* So D(1/x)=−D(x) on the whole coset group.
* Replay: with the high inverse constraints added, the nullity equals the number of non-self-inverse coset pairs at every
  prime tested (241: 4; 337: 3; the others 0).

**Error form.** The error of z′ is D(j)−D(k)−D(x), with j·k⁻¹·x⁻¹=1.
* For an odd D on a cyclic group, a zero sum over three elements whose product is the identity requires an identity
  entry. Non-self-inverse entries cancel only in inverse pairs, which forces the third entry to be 1. At most one element
  has order 2, and three copies of it multiply to itself, not to 1.
* Coefficients lie in [−3,3] with p>3.
* "Fewer than p hyperplanes cannot cover F_p^n" is correct for n≥1.
* Replay at 3361: the error form is zero ⟺ x, j or k lies in H, for every negative row. This also asserts in the script.

**Boxes (16) are necessary.** j·z_x=a_x∈[0,x−2] and −k·z_x=b_x∈[0,y−2] for the true table, and they are non-strict at 0.

## 4. The finite 3361 inference: independence and rank

**Script replay** (0.16 s):
* 1201: dimension 1, rank 1, all 5 zeros fixed by H.
* 2521: dimension 0; the zeros are fixed because j=2∈H.
* 3361: |H|=168, 20 cosets, dimension 9, 24 forced directions, rank 9. The four zeros (29,3,116), (34,5,99), (99,5,34),
  (116,3,29) are **not** fixed by H, and all low-row predictions match the actual floors.

**Independent replay.** I wrote a separate engine:
* the origin is the true Fermat-quotient table, not the script's doubling-orbit construction;
* cosets are labelled via a primitive root (index gcd(log(−1), log 2, p−1)=20);
* parameters are odd functions on Z/20 (9 pairs);
* boxes are imposed only on rows with x≥p/8;
* each direction class is filtered over all p values.

The results match: 25 directions, 24 reduced to a single value (true value 0 retained in all), 1 multi-valued, **rank 9**.
The four non-fixed zeros all have x≤116<p/8=420, so no box is used at them. Their reversals are excluded too, because
the loop uses only x<y, and these rows have x<p/8.

**Rank robustness.** Removing any single forced direction never lowers the rank below 9 (0 of 24 cases). The inference is
heavily over-determined, not knife-edge. Filtering each direction separately is a relaxation, so a forced value is
necessary for every table satisfying the high boxes. The conclusion "every table fitting the high rows gives the same
low-row evaluation" is therefore valid.

**Independence of hits.** The constraints used are:
* universal identities: doubling, reflection, and the high-pair inverse relations;
* floor boxes true at every p.

None encodes a low-row hit. The inference is genuinely high→low. But it determines Q′=Q on the relevant cosets. At a
failing p the same procedure would determine the true (nonzero) predictions. So this is rigidity of the
Fermat-quotient/floor table, not a mechanism that forces a zero.

Context (optional to note): that floor data determine Fermat quotients is classical in spirit (Lerch-type floor-sum
formulas for q_p(a)). The strong rigidity at 3361 is therefore expected rather than surprising.

## 5. Changes and verdicts

**Changes (none required):**
* O7 (optional): mention the classical floor-sum expressions for Fermat quotients, to set expectations for §16's rigidity.
* O8 (optional): mark §16's finite test as two-engine EVIDENCE (this report).

**Verdicts:**

| item | verdict |
|---|---|
| S4/S5 fixes | adequate |
| (15) Fermat-quotient evaluation | PROVED, elementary; replayed at 4 primes |
| coset rigidity | PROVED; nullity replayed at 6 small primes × A∈{2,3} |
| inversion extension | PROVED; replayed |
| sharp linear test | PROVED; iff replayed at 3361 |
| 3361 high→low inference | EVIDENCE, replicated independently; rank 9, robust; table recovery, not hit-forcing (as the note states) |

There is no promotion and no candidate proof or disproof.

**Not checked:**
* I did not test joint (non-direction-wise) box filtering.
* I did not test primes other than 1201, 2521 and 3361 for the box inference.
* I did not check whether high boxes suffice for rigidity in general. The note does not claim this.
