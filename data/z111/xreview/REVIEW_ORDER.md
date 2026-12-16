# REVIEW_ORDER — independent hostile audit of `notes/z111/ORDER.md`

Reviewer: Claude (Fable), cross-lab to the author (director Astra). Single audit, time-boxed (02:05–02:32 UTC, Dec 16 2026).
Reviewed pin: `893902daad5cf5342db8c39980d8c3a4be058232` on `campaign/z111-order`
(`git show 893902daad5cf5342db8c39980d8c3a4be058232:notes/z111/ORDER.md`; scoped diff since
`0421c518db074e47580d6bcfcd2d5f2c0c8d274a` is exactly this one file, +147 lines, no scripts or data).

## Verdict

**ACCEPT, with minor revisions R1–R5 (none affects a statement).** I found no error in §§1–6. The label
"PROVED rel. the inputs" is appropriate for signed U-models. The secondary "in fact IOpen + Bézout + (Sep) + Gram LLL
suffices" sentence is correct by my own inspection of the cited passages, but note that the z110 reviews of
BRAUER/QUAD/HOLZER covered U-models only, so that sentence has this one review and no other (R2).

Not a result about ES: no existence of (G), of the lattice or of the algebra is proved in any nonstandard model;
`(G) ⇒ (G)_b` is proved only under the short-vector hypothesis; nothing is claimed at composites, for numerator 8, or
for a restricted menu. No CLAIMED item. Triage METHOD-CX / BARRIER-SCOPED and "STATUS delta: none" are right; this is
a reformulation of the RISE target plus a quantitative shortening, not a new theorem about ES.

## What was checked, and how

### A. Exact base of the cited inputs (read at the sources, not from summaries)
* `notes/z110/HOLZER.md` §1 (box lemma): uses density of F in K via integer parts, rank-d Gram LLL on a rational
  approximant, discreteness, and one real-closed-field transfer over a finite ordinary list. Nothing else from U.
  ORDER uses it in rank 2 with a K-matrix (`diag(T/√m, √m/T)` times a kernel basis), which the lemma allows.
* `notes/z110/BRAUER.md` §1 (division corner, rigidity, `Br(R)=0`) and §2 (statement (A), gluing): Bézout (free
  modules), discreteness, density, rank-4 Gram LLL for the quaternion order, `Br(ℤ)=0`, and (Sep) of z79 §8 for the
  clopen partition of `V(g)`. No all-squares hypothesis, no character from §3 onwards.
* `notes/z110/QUAD.md` §10, "Local convention" and "Filling a pole" only: valid for any prime element p (convention)
  and used here at the ordinary prime 2 (`H_2=ℚ₂` by ordinary remainders) and, for the convention only, at P. The
  all-squares hypothesis of the §10 theorem enters only in the last sentences about `H_P`, which ORDER does not use.
* `notes/z79/IE1_BASE.md` §12 "unit progressions from (Sep)": `h>1, (a,b,h)=1 ⇒ ∃ 0≤s<h, (a+bs,h)=1`; proof uses
  Bézout rows, (Sep), CRT and one remainder. ORDER's two uses match the hypothesis exactly: §4 with `(l,m,e)=1`, and
  §6 with `(g, 4t/γ, f)=1`, which follows from the displayed `(f,g,4t)=1` because `4t/γ | 4t`.
* `notes/z109/MODEL.md` §1 and `notes/z110/RISE.md` §1: (G) is `n+d=4tu`, `(d,t)=1`, `r²≡−t (d)`, all positive, n,d
  odd; `(G)_b` adds `d≤2n`, `0≤r<d`. ORDER's item 1 and its "cutoff" sentence agree (the root can be reduced mod d).
  "A U-model with such P and no algebra refutes IE₁ ⊢ ES" follows from RISE Thm 2.1(a),(b) since no (G) implies no
  `(G)_b`.

### B. Paper verification, section by section
* **§2, 1⇒2.** `det L = 4ut−d = P`, leading minors `d,t,P`; `e₃` is primitive of norm 4u. Correct.
* **§2, dyadic equivalence.** Characteristic vector c of a nonsingular odd-rank form mod 2 has odd norm, so
  `Q(w)≡0 (4)` gives `w≢c`, hence y with `B(w,y)` odd, `Q(y)` even exists. `Q(w+2zy)/4 = Q(w)/4+zB(w,y)+z²Q(y)` has
  odd derivative; Hensel applies. The evenness of `Q(y)` is genuinely needed (otherwise the reduction is `c+z+z²`)
  and is supplied. Hyperbolic plane splitting correct.
* **§2, 2⇒3.** Even Clifford algebra is Azumaya over `R[1/(2P)]` and over `W=R_(2)[1/2]`; `C₀⟨a,b,c⟩=(−ab,−ac)`
  splits over `ℚ₂` iff the ternary is isotropic there; QUAD's filling gives a V-order **inside the same W-algebra**
  (I checked that the filling proof constructs an order, not merely a class), so patching applies.
* **One-prime patching.** `(q)` is maximal in a Bézout domain, so `B/q^e = B_(q)/q^e`. The glued module is finitely
  generated (also at q=P, where `R/P^{2e}` is infinite: generators of the V-lattice plus the lower bound suffice),
  torsion-free, hence free; its localizations are the prescribed ones because every maximal either is `(q)` or avoids
  q. Change-of-basis entries lie in `V[1/q]`, so an **ordinary** e exists. Correct at q=2 over `R[1/P]` and q=P over R.
* **§3, 3⇒2.** Trace-zero lattice unimodular off 2P (`B_Q=−trd(xy)/2`); Gram determinant a K-square
  (`−a,−b,ab`). At 2: `−x²−yz` restricted to `y≡z (2)` is `−x²−r²+s²`; integrality and unimodularity of the
  index-2 V-sublattice are congruences mod 2, hence read off the specialization. At P: units of `W_P` are
  `P^k·(V-unit)`; a K-square `εP^k` with ε a V-unit forces k even (coprime numerator/denominator argument; I checked
  it without assuming a ℤ-valued valuation). Zero P-entries ⇒ `C₀=(−ab,b)=(a,b)` extends over `R_(P)`; with the given
  extension over `R[1/P]` this puts the class in every `E_M`, so BRAUER (A) kills it — contradiction with
  definiteness. Hence valuations `0,1,1`; glued Gram G has `det=P²` (unit at every maximal, positive). `P·G⁻¹` on the
  dual is integral (locally `diag(P/ε₁,1/ε₂,1/ε₃)` at P, unimodular elsewhere), determinant P, positive, and its
  `ℚ₂`-space is a scaling of the split pure form. Correct.
* **§4 Lemma.** Kernel basis `(−B',A'), m(p,q)` has determinant `−m`. `m|gh ⇒ h=(m/g₀)e`, `1≤e≤g₀`; primitivity of
  `(h,l+mj)` from `h|me`, `(h,l,m)=1`, `(l+mj,e)=1`. Bounds: `|X|≤|v|m+|t'|·mg`, `|Y|≤|u|m+|s'|·mg`, so
  `|X|≤3mT`, `|Y|≤2m²/T` (≤`4mT`, `3m²/T` for the `j+e` variant). Coordinate cases correct (needs `T≤m` for
  `|Y|≤m≤m²/T`). Second pair: determinant `±hme`, and `h,m,e<P`.
* **§5 (7).** Standard: `a=b₁*`, `b≍b₂*`, `c≍b₃*`, `Q(v)≥min b_i*≥a/4`, `a³≤8P`; survives the swap making `b≤c`.
* **§5 dyadic changes.** `e,f,e+2h−2b₀f` are isotropic and span `⟨e,f,2h⟩`; a primitive functional has valuation
  ≤1 on one of them (if φ(e),φ(f) are even then φ(h) is odd and either φ(e) or φ(e)+2φ(h)−2b₀φ(f) is 2 mod 4). In
  the basis `u/2^{r+1}, 2^{r+1}v, h'`: (i) `2x` has coefficient `B(x,u)/2^r` (a unit) on the second vector;
  (ii) `2n` is integral and a unit on the first, an isotropic vector. Globalization by a subgroup of `(ℤ/16)³`
  is legitimate (finite ordinary list of rational base changes, determinant unchanged).
* **§5 main construction.** Content of the row of w divides `(P,m)=1`. `B(v,w)=0`, basis `v,l,w`,
  `B(w,l)≡l₁Y−l₂X=1 (m)`. Shape of §2 with `u=a`. `gcd(d,t)|P`; if `P|d,t` then v is radical mod P; the radical is a
  line since `P²∤det`; the two lifts are independent mod P. (8) and both cases of T verified:
  `d≪a^{5/2}√P≪P^{4/3}` uncapped, `d≪m²c≪a²c≪P` capped (`c/b≥m²`). Bounded P: `(−P/d)=−(d/P)=1`, `(d,t)=1`. Correct.
* **§6.** `P=Q(w)t−(Ag²−2Cfg+Df²)`; `(f,g,4t)=1` (odd part divides P and `t<P`; 2 excluded by `Q(w)≡0 (4)`);
  `f≤4γ`, `|g|<(4t/γ)f≤16t`; `d≤2g²A+2f²D≪a t²+a²b≪a³b²`; `min(1/ρ,ρ²κ)≤κ^{1/3}`. With `a≪δP^{1/5}`:
  `d/P≪δ^{5/2}+δ^{5/3}`. The threshold for "large P" does not depend on δ, so δ can be chosen afterwards. Correct.

### C. Independent replay (reviewer's own code, ordinary integers only)
Scripts in `D/RORDER-scratch/` (outside the repository), run with
`uv run --offline --no-project python -B`, `ulimit -v 2000000`:
* `lemma4.py 70`: the §4 proof followed literally for **all** `m≤70`, all residues `(A,B)` with `(A,B,m)=1`, five
  values of T each: 483,600 cases. Every pair coprime, congruent, both lifts with determinant exactly `hme`;
  observed `max|X|/(mT)=1.86`, `max|Y|/(m²/T)=1.99`.
* `chain.py`: for primes `P≡1 (4)`: (G) → §2 matrix → exact Gram LLL → Hensel isotropic vector and hyperbolic
  splitting mod `2^24` → change (i) and change (ii) (lattice generated mod 16, Hermite basis) → §5 main construction
  with the §4 lift → §6 alternative. Asserted at every step: new Gram integral with determinant P; `2x` is the
  primitive generator on the x-axis; triangular `U,V` with coordinates ≤2 in absolute value; `B(v,w)=0`, `B(l,w)=1`,
  `P+d=Q(w)t`, `t>0`, `d≡3 (4)`, `r²≡−t (d)`, `(d,t)=1` for one of the two lifts; in §6 `2n(w)=1`, `Q(w)≡0 (4)`,
  `(f,g,4t)=1`, unit progression found below f, same t. Runs: `5 3000` (211 primes), `100000 104000` (171),
  `3000000 3002000` (63) from the least-d certificate (short first vector), and `5 2000 0.9` (147),
  `100000 101500 0.8` (64) from certificates with large d and `u∈{3,…,13}` (`a/P^{1/3}` up to 1.44). **No assertion
  failed.** Observed `d/P^{4/3}≤22.9` in §5 and `d/(a³b²)≤2890` in §6 (`t<P` held in 651 of 656 runs).
  The replay confirms the algebra and the dyadic step; it says nothing about nonstandard models, and it does not
  exercise §3 (3⇒2), patching, filling or BRAUER (A), which are paper-checked only.

## Requested revisions (all minor)
* **R1 (pointer).** §0 cites "`BRAUER.md` §§1–3 (division corner, trivial Brauer group and local patching)". Those
  three items are §1, §1 and §2; §3 is the character on formal pieces and is not used. §3 of ORDER correctly says
  "BRAUER §§1–2". Fix the §0 pointer.
* **R2 (base sentence).** State the LLL hypothesis exactly: positive integral Gram matrices of ranks 2 (box lemma),
  3 (§5) and 4 (BRAUER rigidity for the quaternion order), with the output conditions actually used (`b*_{i+1}≥b*_i/2`,
  size coefficients ≤1/2). Say that the reduction of the U-level inputs to this base is by inspection of the cited
  passages and was not part of the z110 reviews. I agree with the inspection (§A above).
* **R3 (quantifiers).** Items 2 and 3 of §1 should begin "There is …"; as written they read as universal statements
  about every such matrix/algebra. Also say once that items 2⇒1 and 3⇒2 use that P is a prime element, while 1⇒2⇒3
  do not.
* **R4 (constants).** The absolute constants are far from 1: the replay sees ≈23 against `P^{4/3}` and ≈3·10³
  against `a³b²` (the proof gives roughly `2·16²·4²·4`), so δ is very small. The note says only "absolute δ>0",
  which is accurate; do not let a summary line suggest `d≤2P` from a vector of norm about `P^{1/5}` without the
  constant. `ORDER.ready` ("small const") is fine.
* **R5 (replay).** The note has no command section ("proofs are on paper"). Either say explicitly that there is no
  script, or point to this report's §C.

## Coverage statement
Independent: full paper re-derivation of §§2–6 against the sources named in §A; own-code replay of §4, the dyadic
changes and both constructions over ℤ. Same-engine: none (the author supplied no code). Limitations: one reviewer,
about 25 minutes; the internal proofs of BRAUER §§1–2, QUAD §10 filling, HOLZER §1 and z84 §4.1 were read for their
hypotheses and the exact statements used, not re-refereed (they have their own z110/z84 reviews); nonstandard-model
steps are checked on paper only. No `ORDER.leads`, `.live` or `.done` file existed at review time; nothing unpinned
was found. This verdict is not an unqualified promotion: for any master-file use keep the scope "prime P≡1 (4),
signed U-models, equivalence of unbounded (G) with the lattice/algebra, `(G)_b` only under the short-vector
hypothesis".
