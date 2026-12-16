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

## 5. Screens, labels, why not ES
* F1–F4 table: accurate. F2 is exercised for real (A at 8/241, B at 8/131): everything in A–D that holds at h=4 also holds at numerator-8 failures, so none of it can be evidence for E(4,p). The note says so.
* Why not ES: A gives conics that provably are not deep pairs; B is a counterexample to a weakening; C and D are rigidity theorems whose positive conclusion (E(h,p)) requires an actual deep sequence, which nobody supplies. p is fixed throughout; no averaging; tied modulus (FRONTIER §4 item 4) is untouched: the missing input is exactly the phase at the unknown prime factors of `ab`.
* Labels: A "PROVED rel. Dirichlet + QR" — agreed. B "PROVED (finite examples)" — agreed. C "PROVED (using CONTACT §11)" — agreed. D "PROVED rel. number-field Subspace Theorem and quadratic units" — agreed, internal review only, novelty not claimed and not checked.

## 6. Leads inventory (`MIRROR.leads` as of 02:16 UTC; 12 entries)
1 mixed-sign Pell phase/Jacobi (in note §1); 2 unequal multipliers + recurrence (B, §7; identities hand-checked); 3 shallow equal-k (open, not in note); 4–5 reverse construction (A); 6 terminal generalization, Artin/Lenstra variant (RETIRED by author; not in note at pin 3); 7 growth obstruction (C §7.1); 8 interior-determinant minimum / fold with example q=22,r=5,s=9,p=193 (**not in note; unreviewed**); 9 two reciprocal units (C §8, D §10.1); 10 complementary representations `p=eda²−usa′²=udb′²−esb²` (**not in note; unreviewed**); 11 two-scale S-unit (D); 12 repaired terminal prime t under Dedekind ERH (in progress, unpinned at time of writing).
Requested 02:22 UTC that 3, 6, 8, 10 be preserved in a short appendix labelled Assessment/unreviewed.

## 7. Outstanding / limitations
* Result A wording (§2.3). Presentation items (a)–(e).
* Lead 12 / Theorem E (ERH-conditional) not yet pinned; unreviewed.
* Reviewer lost ~70 min (01:05–02:19 UTC) to a runaway replay process; pins 2–3 were therefore reviewed 40–20 min after posting, not live. No pin is unreviewed.
* A provider error on the solver (`WebSocket closed 1012`, 02:19:00Z) was recorded in `ALERT-z111-mirror` and announced; handled by the director.
