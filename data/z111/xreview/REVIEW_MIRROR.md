# REVIEW_MIRROR — z111 paired hostile cross-lab audit of `notes/z111/MIRROR.md`

Reviewer: RMIRROR (Claude, cross-lab to the GPT "Astra" author `z111-mirror`). Base `0421c518db074e47580d6bcfcd2d5f2c0c8d274a`.
Role: independent audit only; no co-authored mathematics. Reviewer replay code lived outside the repository
(`campaign-z111/RMIRROR-scratch/{a1,a2,a3,c1}.py`); its logic is described below so it can be rewritten.
**ES remains open. Nothing reviewed here is a proof, disproof or supply for ES or E(h,p).** No CLAIMED item was raised by the author.

## 0. Verdict table (updated through every pin)

| pin | full author SHA | content | verdict |
|---|---|---|---|
| 1 | `0f4bf4267adef94f81eb974a4213de456f7ef494` | A §§1–5 (reverse recurrence, local/dyadic supply), B §6 (unequal-multiplier deep pairs) | **ACCEPT** math; **REVISE wording** of Result A (vacuous negative marks, see §2.3) |
| 2 | `8628bb2b826353ea58dd45e10574ff230a49e7eb` | + C §§7–9 (conic saturation, no polynomial family, curve sources specialize) | **ACCEPT** (PROVED; C.2 rel. z110 `CONTACT.md` §11.2) |
| 3 | `57cffa01a6619d9a41df898d6bacc04d92b898e0` | + D §§10–13 (two-scale S-unit rigidity) | **ACCEPT** as PROVED rel. number-field Subspace Theorem + quadratic units; presentation requests (a)–(e) in §4 |
| 4 | `f59f879cafa1676811d7c788e97b2639feedbfe0` | A/C/D wording fixes per reviewer R3–R5; + E §§14–17 (sign moved to the ordinary side; prescribed prime factors with signed marks) | A–D **ACCEPT** (all requested fixes applied, verified in diff). E **ACCEPT as CONDITIONAL** on GRH for the Kummer fields `ℚ(ζ_r,p^{1/r})`; **REVISE** the hybrid §0 label and three scope sentences (§4b) |
| 5 | `bbb72d10ba0ca062fcaa6b1afcbbc83bf1addb53` | §0 label/scope of E fixed per R6; §17 strengthened to exact valuations on any of the four split columns; §18 two open leads | A–D **ACCEPT**; E, §17 **ACCEPT as CONDITIONAL** (label now correct); §18 **Assessment/leads** with one requested sentence (hypothesis `min D≥2` has no known instance) and lead #3 still to be recorded |

Triage agreed: METHOD-CX / BARRIER-SCOPED; `STATUS delta: none` is correct. No STATUS or FRONTIER §3 promotion is supported.

## 1. What is and is not claimed (reviewer's reading, checked against the text)

Setting: z110 `CONTACT.md` §§10–12, orientation `μ=p`: marks `hAB | 1+k p^{M+1}`, `hAB | p^{M−1}+l`, `k,l | A+B`, `(A,B)=1`, `p∤ABkl(A+B)`.
* **A** (p≡1 (8), h=4; p≡1 (16), h=8): for every dyadic `L≥h` and finite prime set S there are equal-multiplier conic points `p²k²−1=2hqAB`, `A+B=Fk`, split `A=aa′,B=bb′`, `(pk−1)/2=qab`, `(pk+1)/2=(h/2)a′b′`, with `a≡1+2L, b≡1 (4L)`, `(a/p)=−1,(b/p)=1`, no prime of `S∪{q}` dividing `ab`, and both marks holding modulo the `S∪{2,q}`-part of `hAB` for some M with `2^{v₂(M)}=L`.
  It is **not** a deep exact pair: (i) the marks at the remaining prime factors are untested; (ii) by the note's own remark `e=q`, `p∤2q+1`, so no A-conic can satisfy z110 (20) with full marks; (iii) `H=(h/2)qF²` is astronomically larger than L.
* **B**: two exact opposite-chart pairs with `k≠l`, fixed labels and arbitrarily dyadically divisible M (h=8,p=131; h=4,p=193). Sharpness of `k/l→1` in z110 Thm E at `μ=p`. 8/131 is a true failure of numerator 8, so no hypothesis-free "deep pair ⇒ E(h,p)" exists.
* **C**: on the 7-coordinate admissible set, every fixed algebraic set contains, with finitely many exceptions, the whole fibre conic through each of its admissible points; no nonconstant polynomial (one-puncture curve) family through an admissible point; a sequence of actual pairs with `L→∞`, `k/l→1` on a fixed algebraic curve gives E(h,p) via bounded H and z110 §11.2 without (18). E(h,p) is an **output** there, not supplied.
* **D**: bounded sums of rational S-units (even with `o(X)`-height coefficients) for both labels force bounded labels; over a fixed number field (with `o(log H)` coefficients) force bounded H; converse by two quadratic S-units. Restriction on short additive recipes only.

## 2. Pin 1 — audit

### 2.1 Hand verification (all steps re-derived)
Norm form and shift (`N(k₁,Ck₁−p⁴k)=p⁴N(k,k₁)`); terminal data `w=p^{4i}−K`, `F=p²(P²−1)/K−1` from `b_*=−1,t=1`; `F` odd and `≡−1 (p)`; backward integrality from the norm and `p∤k_{j+1}`; p-unit at `j=1` from `(K/p)=−1`; `B_{j−1}=A_j/p²`; `K A_jB_j=p²k_j²−p^{4j}`; `(A,B)=1`; equivalence of (1) and (3); the Jacobi rule `(ℓ/p)=(−1)^{(ℓ−1)/(2L)}` and its multiplicativity on `1 mod 2L`; §5 q-adic and unipotent cases (`d₀` odd from `q≡3 (4)`, `(q/p)=−1`; `P≡−1 (q²)` from `qd₀ | 4n+1`). No error found.

### 2.2 Independent computation (reviewer's own code; not the author's script)
* **Exact §§2–3**, 57 cases (h=4: p∈{17,41,73,89,97,113,193,241,409}; h=8: p∈{17,97,113,193,241}; up to four q each; n≤40): `Fraction` arithmetic so any non-integrality would surface; k-recurrence and the two split recurrences computed separately and compared (`b_jb′_j=B_j` at every j, `A=aa′`, `pk∓1` factorizations, positivity, monotonicity, `(b/p)=1`, `(a/p)=−1`). All pass.
* **§4 bit lifts**: separate modular engine (matrix powers modulo `2^40`, cross-checked against the exact engine at 2-adic, ℓ-adic and q-adic moduli). 300 random 2-adic `(q,n)` for each of 12 `(p,h)` incl. (241,8), (257,4), (257,8): `b≡1 (4)`, `a≡1 (4u)`, `b′` even, `a′` odd; `q↦q+2^j` toggles bit j of b with a fixed mod `2^{j+1}`; `n↦n+2^j` toggles bit `j+1+δ` of a, `Δb≡0 (2^{j+1+δ})`, `v₂(Δb′)=j+1` exactly. All pass.
* **End-to-end §§4–5 recipe** (dyadic class search, class of q mod ℓ by the scalar/unipotent rule, Miller–Rabin prime q, CRT for n) for `(p,h,L,S)` = (17,4,4,{3,5,7}), (41,4,8,{3,5,7,11}), (241,8,8,{3,5,7}), (17,8,8,{3,5}), (97,8,16,{3,5}), (73,4,4,{5,7,11,13}), (17,4,16,{3,5,7,11,13}), (409,4,8,{3,5,7,11}): signatures, `v₂(b′)≤m+2−δ`, avoidance of `S∪{q}` in `ab`, and both marks on the tested part for three M of exact dyadic part L. All pass. Legendre signs of a,b were checked only in the exact engine (the modular engine is prime to p).
* **B**: both rows replayed by direct powering with the order of p computed by brute force (131: order 9804, unique class 8772, 2^t | M for all t≤59 by CRT; 193: order 30, unique class 22). Additionally **no** divisor d of `A+B` gives `hAB | 1+pd` or `hAB | p+d` in either row (slightly stronger than the note's statement about the displayed multipliers).
* **Same-engine**: the author's `scripts/z111_mirror_check.py` replayed at pins 1 and 3 (passes; includes the exhaustive 8/131, 8/241 failure check, which I did not re-implement — it is the z110-reviewed computation).

### 2.3 Issue (wording, REVISE)
In all eight end-to-end runs the odd S-part of `hAB` was empty; by construction (`F≡0 (ℓ)` when `P≢±1`) the S-primes divide no label, and no S-prime ever divides `ab`. Hence the nontrivial mark `p^M≡−1` is satisfied at S only **vacuously**; only `p^M≡1` can be non-vacuous (at `ℓ | a′b′`, `P≡±1 (ℓ)`; the author's p=17,q=3,n=5 example has 43,151 there). Result A is an **avoidance + signature** theorem. The §0 sentence "both actual marks at every preselected finite set of primes" is literally true but invites the reading that negative phases are realised at chosen primes. Requested rewording sent 02:23 UTC. Also `ℓ(ℓ²−1)` → `ℓ(ℓ−1)` (unused factor; the author's working tree already changes this).

## 3. Pin 2 — audit of C

Hand-verified: admissibility from the marks; (8); `H>4p²` for `A>B`; iteration (9) (norm multiplies by `p⁴`, `N_{j+1}=HB_j−p²N_j`, p-units, `F,G | N_j`); real descent (`c<0`, `x_j<x_{j−1}/ρ`), first flip `i`, `1≤A_i|B_i|≤p^{4i}/K`, `F,G≤|N_i|`, `H≤p^{8i}/K`, `B≥(ρ/p²)^{i−1}`; §7.2 (rational-coefficient reduction, resultant in B nonzero by geometric irreducibility of the nonsingular conic and leading coefficient `p²`, Cauchy root bound polynomial in H); §8 degree descent (`d+a_j+b_j≤2max`, `A_jB_{j+1}=p²B_j²−p^{4j}T`, `deg T≤d`, termination contradiction; unit factors constant on a one-puncture curve); §9 (`H_CONTACT=H/4` bounded ⇒ (20) eventually; `F=G` eventually from `k/l→1`; the output point lies on the same conic since `K(e+1)/u=4e(e+1)=p²k₀²−1`).
Independent computation: brute force of **1019 admissible tuples** (p∈{5,7,11,13,17}, h∈{4,8}, `B<A<400`, all `k,l | A+B`, unequal allowed): identity (8), `H>4p²`, `H(H−4p²)` nonsquare, every descent invariant at every step, and all flip inequalities. All pass (max flip index 30). The author's pin-3 script addition (large A-pair descends to `(F+1,−1)`) replayed, same-engine.
No error found. C.2 inherits z110 §11.2 (reviewed in z110; not re-audited here beyond checking that its hypotheses `k=l`, positivity of (19), (20) are met).

## 4. Pin 3 — audit of D

Hand-verified: §10.1 (`(B−ρA)(ρB−A)=ρT/p²`, `(U−1)²/U=(H−4p²)kl`; ρ irrational: squarefree kernel `z | 2`, `z=2` impossible mod 8, `z=1` forces `H=(p²+1)²` and `(p²A−B)(A−p²B)=T≤(p²+1)²/4`, contradiction); §11 Lemma (projective Subspace Theorem with the r coordinate/sum forms, omitted maxima give `−rh+o(Z)` against `−(r−1/2)h`; induction through a minimal vanishing subsum and merging of two terms; nondegeneracy preserved); Laurent consequence (small-monomial exponents form a saturated subgroup; distinct exponents cannot have small ratio); §12 first scale (unit factors of a nonzero constant are monomials with opposite exponents; Galois swap over J forces ρ∈J); second scale (`ht ρ≍Y`, `ht U≍X`, independence, `(U−ρ)A=(ρU−1)B`, `(ρ−1) | A−B` by distinct roots, `T=p²(ρ−1)²(W²−AB/ρ)`, `H=p²(ρ+1)²/ρ` unit where `ρ−1` is not, hence `ρ−1` almost unit; `1+(ρ−1)−ρ=0` contradicts the Lemma). §13 example `p=17,h=4,A=6,B=1,k=l=7,K=2360` checked.
No error found. Limits of this audit: the Subspace Theorem is used as a black box in its standard projective S-form (no S-integrality needed — the note should say so); the "sequence/subsequence" bookkeeping was checked for logical order, not rewritten; no computation can test D.
Requests sent 02:22 UTC (presentation/scope, not gaps): (a) disclaim novelty of the Lemma (Evertse-type almost-S-unit statement); (b) state that the coefficient heights are `o(Y)` hence `o(X)` and that supports are fixed before the univariate division; (c) put `k/l→1`, `L→∞` in the sentence "over ℚ the marks specialize on the very same labels" (B's 131 row shows it fails otherwise); (d) keep "does not preserve marks" adjacent to D's converse; (e) say in §0 that E(h,p) is an output of C, no new source.

## 4b. Pin 4 — audit of E (§§14–17) and of the revisions

Revisions: Result A now reads as avoidance of S by the negative component plus the positive mark at S; `ℓ(ℓ−1)`; Evertse-type disclaimer and projective Subspace form; `o(Y)⊂o(X)`; fixed supports; `k/l→1`, `L→∞` in the ℚ-specialization sentence; "S-unit expressions, not marks". All verified in the pin-3→pin-4 diff. `git diff --check` clean on `0421c518..f59f879c`. Author script replayed (same-engine; passes).

**Theorem E as audited.** `u=(h/2)q`, `(q/p)=−1`; fixed `e≡3 (4)`, `e≡−1 (q)`, `e≡−1/2 (p)` (so `k₀=(2e+1)/p≤4hq`, `C₀=(e+1)/u∈ℕ`, `(e/p)=1`, `(K/p)=−1` for `K=4eu`); terminal prime t with (12); then for each finite S and all large dyadic L, split conic labels with `(pk−1)/2=eab`, `(pk+1)/2=ua′b′`, `a≡b≡1 (4L)`, `(a/p)=(b/p)=1`, `ab` prime to `S∪{ℓ | 2eu}`, marks on the tested part. §17: with e allowed to depend on the data, prescribed primes `R₋ | b` (order condition `v₂(ord_ℓ p)=m+1`) and `R₊ | b′` with their signed marks.

Independent computation (reviewer's own ℓ-adic engine with tracked precision and asserted exact divisions; not the author's script):
* **§14.1, exact big integers**, general integer `t | p^{8n+4}−K`, `t≡−P (2e)`, `t≡P (2u)`, p∈{17,41,73}, n∈{1,3}, `e<90`, `u<60`, `t<3·10⁵`: with `(K/p)=−1` all **68** instances give integral positive split labels with every identity of §§2–3 (`B_i=−1`, `KAB=p²k²−1`, `A=aa′`, `B=bb′`, both factorizations, coprimality, p-units). With `(K/p)=+1`, 14 of 182 instances have p dividing a label: the hypothesis is used and is what the proof says it is.
* **§14.2**: 250 random 2-adic `(e,t,n)` for each of 9 `(p,h,q)` incl. (241,8,7): parities of `X,Y,F,a′,b′`; `a≡1 (4·2^δ)`, `b≡1 (4)`; the e-, n- and t-toggles with their exact valuations, incl. `v₂(Δb′)=d−δ`. All pass.
* **§15**: both displayed formulas at `ℓ | e` and at `ℓ | u`: 1104 random instances, exact agreement. Generic `ℓ∤2peu`: in 9031 random instances at least one of `t≡±P (ℓ)` avoids `ab`.
* **§16 control** (`p=17,h=4,q=3,e=263,u=6,t=8877593,n=3461552387`): t prime (Miller–Rabin), 17 a primitive root (full factorization of t−1), all of (12), residues `(a,b,a′,b′,F)≡(1,1,7,4,5) (16)`, no odd prime below 1200 dividing `ab`, exactly 3,5,13,43 dividing `a′b′`: reproduced exactly. **§17 control** (`e=168359,n₀=3,t₀=23610323897`): `41 | b` (order 40), `5 | b′` (order 4), `a≡b≡1 (16)`: reproduced.

Hand audit of §16: `(e/t)=(t/e)=(−P/e)=−1` and `(u/t)=(P/q)=−1` (Jacobi reciprocity with `t≡1 (8)`, `e≡3 (4)`, `(e/p)=1`), so the cyclotomic class fixes `√a₀`; `X^{g/2}−√a₀` irreducible over `ℚ^{ab}` from `v_q(a₀)=1` and non-normality of the real radical fields; `J∩ℚ^{ab}=ℚ(ζ_M)`; Kummer independence of p from `a₀` modulo r-th powers (valuations at q and p); finite-level density bounded below by `∏_{r|M}(1−1/r)∏_{r∤M}(1−1/(r(r−1)))`; three-range Hooley tail (GRH range up to `√x/log⁴x`, Brun–Titchmarsh band, `p^j−1` product). This is the classical Hooley–Lenstra argument with a Frobenius side condition; no error found. I did not re-derive the discriminant bound `log d_{L_r}/[L_r:ℚ]=O(log pr)` (standard).

**Issues (REVISE, wording/labels only; sent 02:31 UTC as R6).**
1. §0 label "CONDITIONAL on the tail in §16, PROVED rel. … Dedekind ERH" is a hybrid; it should be **CONDITIONAL on GRH for the Dedekind zeta functions of `ℚ(ζ_r,p^{1/r})`** (with the repository's standing remark that an external Lean check of Dedekind ERH is reported, unrefereed, not replayed; `notes/z99/LIT_UPDATE.md` §1).
2. Result E must carry in §0 that its conics still cannot be deep exact pairs: the §9 specialization would need positive integers with product `C₀` and sum `Fk₀>C₀+1`. E removes the **sign** obstruction of A, not the **shape** obstruction.
3. §17 is not simultaneous with the frozen `e,u,k₀` of Theorem E (e depends on `R₋,R₊,L`); and it targets `b`, `b′` only.
4. E holds at 8/241, so it is no evidence for h=4 (already stated; keep in Scope).

## 4c. Pin 5 — §17 (four columns), §18 (leads), label fixes

* §0: E is now labelled "CONDITIONAL on Dedekind GRH for `L_r=ℚ(ζ_r,p^{1/r})`", with the shape obstruction and the 8/241 remark in Scope. Items 1, 2, 4 of §4b are resolved; item 3 is resolved by the new §0 sentence that e depends on the lists, depths and L.
* §17. Hand check: with `eu≡p²P² (ℓ^{r+1})` both matrices have trace 2 and determinant 1, so `(J−I)²=0` modulo `ℓ^{r+1}` by Cayley–Hamilton and `J^n=I+n(J−I)`; the b-entries `P/e` and `2un/(Pp²)` were recomputed. Independent computation: **216** instances (4 `(p,h,q)` × ℓ∈{5,7,13,41,43} × r∈{1,2,3} × four columns, random e and t in the prescribed classes modulo `ℓ^{r+1}`, n with the prescribed valuation of n or 2n+1): the assigned column has valuation exactly r and the other three are ℓ-units. All pass. This is a local statement; the existence of the prime t still rests on §16.
* §18, first lead. `ds=euF²−p²`, the four linear relations, `p=eda²−usa′²=udb′²−esb²`, `F=dab′−sa′b`, `ua′b′−eab=1`: verified on four exact big-integer conics from the pin-1 engine (after the swap making `d,s>0`). Identities only; no claim attached.
* §18, second lead ("direct minimum"). The proof that `(D,v)=1` at a minimum `D≥2` was re-derived (case `qg<p`: r,s persist and D drops to `D/g`; case `qg>p`: `g=v`, and `q′=r` has second residue `D/g`, so a smaller determinant). The `D=2` claims were tested on **all 412** pairs `(p,q)` with `p≡1 (8)`, `p<6000`, `D=2`, v odd: q even, `r≡s` odd mod 4; `r≡3 (4)` ⇒ `8 | q` and the displayed Type I denominators give an exact `4/p=1/X+1/y+1/z` every time; otherwise `q=2Z`, `Z≡3 (4)`. All pass.
  **Scope finding:** for every prime `p≡1 (8)` below 6000 the minimum D is 0 (132 primes) or 1 (54 primes), so the branch "minimum `D≥2`" is empty there. By the note's own `DEDEKIND_ES.md` §4 pointer, `min D≤1` is the HJ-length-≤3 (five-slice) criterion; a minimum `D≥2` is a hypothetical failure of that sufficient criterion, none known. The lead constrains a hypothetical object; it is not a route. Requested (R7, 02:41 UTC) that §18 say so and that lead #3 be recorded.

## 5. Screens, labels, why not ES
* F1–F4 table: accurate. F2 is exercised for real (A at 8/241, B at 8/131): everything in A–D that holds at h=4 also holds at numerator-8 failures, so none of it can be evidence for E(4,p). The note says so.
* Why not ES: A gives conics that provably are not deep pairs; B is a counterexample to a weakening; C and D are rigidity theorems whose positive conclusion (E(h,p)) requires an actual deep sequence, which nobody supplies. p is fixed throughout; no averaging; tied modulus (FRONTIER §4 item 4) is untouched: the missing input is exactly the phase at the unknown prime factors of `ab`.
* Labels: E — CONDITIONAL (§4b), not PROVED. A "PROVED rel. Dirichlet + QR" — agreed. B "PROVED (finite examples)" — agreed. C "PROVED (using CONTACT §11)" — agreed. D "PROVED rel. number-field Subspace Theorem and quadratic units" — agreed, internal review only, novelty not claimed and not checked.

## 6. Leads inventory (`MIRROR.leads` as of 02:37 UTC; 13 entries)
1 mixed-sign Pell phase/Jacobi (in note §1); 2 unequal multipliers + recurrence (B, §7; identities hand-checked); 3 shallow equal-k (open, not in note); 4–5 reverse construction (A); 6 terminal generalization, Artin/Lenstra variant (RETIRED by author; not in note at pin 3); 7 growth obstruction (C §7.1); 8 interior-determinant minimum / fold with example q=22,r=5,s=9,p=193 (**not in note; unreviewed**); 9 two reciprocal units (C §8, D §10.1); 10 complementary representations `p=eda²−usa′²=udb′²−esb²` (**not in note; unreviewed**); 11 two-scale S-unit (D); 12 repaired terminal prime t under Dedekind ERH (pinned as E in pin 4, reviewed in §4b).
Requested 02:22 UTC that 3, 6, 8, 10 be preserved. At pin 5: 6, 10 → §18 first lead; 8 → §18 second lead; 13 (four-column valuations, added 02:36) → §17; **3 (equal k at shallow even M) still only in `.leads`** (open question, no result; re-requested 02:41).

## 7. Outstanding / limitations
* Result A wording (§2.3). Presentation items (a)–(e).
* E: label and scope items of §4b resolved at pin 5. Open: §18 scope sentence; lead #3 not in the note.
* Reviewer lost ~70 min (01:05–02:19 UTC) to a runaway replay process; pins 2–3 were therefore reviewed 40–20 min after posting, not live. No pin is unreviewed.
* A provider error on the solver (`WebSocket closed 1012`, 02:19:00Z) was recorded in `ALERT-z111-mirror` and announced; handled by the director.
