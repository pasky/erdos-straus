# Hostile cross-lab review — z126 WILD2 §§0–4 (Opus 5.5)

Object: `notes/z126/WILD2.md` and `scripts/z126_wild2.py` at `05299fa0e` (author: Astra). Diff `c284767f2..05299fa0e` is only
these two files. **Scope of this review:** §0 (as it bears on §§1–4), the screen table, §1 (frame criterion and
decoder), §2 (exact reach from the q-plane family), §3 (short-plane lemma and count (5)), §4 (same-lattice repair,
price argument, two-orbit separation). §§5–9 are the complement and are reviewed separately; I touch them only where
§0 quotes them.

**Verdict: ACCEPT-WITH-FIXES** (all fixes are presentation or scoping; no mathematical error found in §§1–4).
No CLAIMED proof of ES; nothing escalated.

## 1. What I checked line by line (by hand)

**§1 frame algebra.** From `(W,Z)=0`, `Z=W+2dU`: `Q(W)=−2d(W,U)`, hence `(W,U)=−2b`, `Q(W)=4bd`, `Q(Z)=4d²H−4bd=4td`,
`b+t=dH` ✓. `(U,l)=0` from `(l,W)=(l,Z)=1` ✓. Completion `v,l` of the saturated plane with `(W,v)=0` and
`U=Iv−2bl` (coefficient of l is `(W,U)=−2b`; primitivity ⇔ `(I,2b)=1`) ✓. `(U,l)=0` ⇒ `I(v,l)=2bQ(l)` ⇒ `Q(l)=gI`,
`(v,l)=2gb` ✓. Gram (1) ✓; `H=I(kI−4gb²)` ✓; `det=4gabd−k` ✓; `4gbt=pI+a` ✓; leading minors `k,ga,p` ✓. Parity
consequences use `p≡1 (4)` (inside scope) ✓. Converse from the last line of (2) ✓ (I re-derived `p=4gabd−k` from
the three equations).

**Normalization (3).** `δ=(I,a)` divides `4gb²` and is prime to `2b`, so `δ|g` ✓; all of (2) is preserved under (3) ✓.
`I₀=1 ⇔ I|a`, `a₀=1 ⇔ a|I` ✓, so "either divisibility suffices" is exactly right. Both decoded triples clear to
the identities `4g₀btd₀=pd₀+b+t` and `4g₀btd₀=d₀(pI₀+1)` ✓. "H a prime power ⇒ pays" ✓.

**"Every solution occurs with I=1 or a=1."** The valuation argument (one or two p-multiples; no unique maximum
valuation at any prime, including p) and the reconstruction `gbt,gbd,gtd` are correct; in the Type I branch
`I(4gbd−p)=4gb²+1` gives `k=4gbd−p` integral and `(I,2b)=1` automatically ✓. This is the standard parametrization
(GEOM_LATTICE §2; HSUPPLY §12 under the stated renaming `a,c,J,F,t,d → b,t,g,d,I,a`, which I verified against
HSUPPLY §12's `a+c=Ftd, 4acJ=pt+d`).

**(4) and the sign.** `a≤b+t≤2t≤2gbt` (uses `b≤t`) ⇒ `2gbt≤pI`, `k/p≤3`, `gabd≤p` ✓. `k=3p` would need `b=t`,
`gb=1`, `a=2t` even, contradicting a odd ✓, so `ga<p`. `k≡−p (4ga)`, `g(kI)=(2gb)²+ga` ⇒ `−ga` is a square mod k ✓.
Reciprocity: for odd `r|ga`, `(r/k)=(p/r)=(r/p)` (k≡3 mod 4, p≡1 mod 4); at 2, `k≡−p (8)` when `2|ga` ✓. Hence
`(ga/p)=−1` ✓. **Gap (minor):** `(−ga/k)=1` needs `gcd(ga,k)=1`; this follows from `k≡−p (ga)` and `ga<p`, but is
not stated.

**§2 exact reach.** Forward: plane indices divide step indices (injection `(V∩L_i)/(V∩K)→L_i/K`) ✓; final
determinant `q w²`, w integral by squarefreeness, `w | cost` ✓. Converse: `u=adj(G)n`, `Q(u)=pN`, `n(u)=N`,
`(u,x)=p n(x)` ✓; `K={w|n}` has index w; `L′=K+ℤu/w` integral (`Q(u/w)=pq`) ✓; `p∤w` (from `w<p`) makes `u` a unit
vector at every prime of w, so `L∩L′=K` and both indices equal w ✓; `n/w` is integral and primitive on `L′`, dual
norm `q/p`, plane determinant q ✓. Correct. **Implicit:** all lattices in chains are positive integral of
determinant p (needed for "equal by the determinants"); should be said once.

**§3 table and short-plane lemma.** The four determinants `ga`, `4gIbd−1`, `4bt`, `4bdk` ✓, and the `U,W` plane is
saturated because `(I,2b)=1` ✓. Cauchy `p n(V)²≤N Q(V)` ✓; `ND≥p` for distinct primitive planes via
`adj(adj G)=pG` (Cauchy–Binet) ✓. Not `v,l` ⇒ `ga≥p/N` ⇒ `bd≤N` ⇒ `n(W)=0` once `p>4N²` ✓. Exceptional normals
`(x,y,0)` with `xy r≠0` ✓. `z≤1/(2gIbd)≤N/(2p)` ✓; `b/t≥1/N−(N+1)/(2p)` ✓; I checked `t≤(3/2)Nb` reduces to
`2.5N²≥1.5N` and `H≤N(1+1.5N)≤2N²` for `N≥2` ✓; contradiction with `H≥p/N` at `p>2N³` ✓.
Formula (6): I recomputed `adj G` entries `(4gIbd−1, −8gb²d, 4bdk)` on the `x,y` block and both identities ✓.
`|xy|≤(N/p)√(kgI)≤3N` needs `gb≤gabd≤p` — true but the note's "by (4)" hides this one line. Count (5), both
branches (`a|I`: g from (6) since `r≠0`; `I|a`: `a₀≤N`, `k≤6g₀b²`, `|xy|a₀≤3N`, g₀ from `m=g₀r²+a₀y²`) ✓.

**§4 example.** Both parameter rows satisfy (2) for all j, with `k=71, 383`, `(7,22)=(11,18)=1` ✓. Basis change
det −1 and `CᵀG₁C=G₂` ✓ (polynomial identity in j; third norm `36D−44d=24`) ✓. The first two columns stay in the
`v,l` plane, so the det-13 plane is literally kept ✓. Type I triple `(117D,13t′D,117pt′)` ✓.
Price ≤2 exclusion, checked against SELLING §1's definition (sum of three surviving obtuse-superbase weights):
weights `(1,1,0)` give a path, anything else with sum ≤2 splits a line ✓; split ⇒ unit vector ✓; plane form
`71x²+44xy+7y²=((22x+7y)²+13x²)/7` has minimum 2 ✓; off-plane norms `≥p/13` ✓; two nonzero normal coordinates
would force `2(p/13)²≤ABC≤2p`, false ✓; `AB=14` or `BC=14` force `p≡−2,−7 (13)` while `p≡7 (13)` for all j ✓;
`AC=13` impossible ✓. Holds for the whole family, not just 3361.
Separation: pivot rule `u_i→(u_j+u_k)²/u_i` (HSUPPLY §11) ✓; invariant derivation, new root
`E=p^h4g c_jc_kR_jR_k−p^{e_i}R_i` odd and coprime to `g c_jc_kR_jR_k` ✓; reduced slot numerators and ray components
✓. Initial coprimality at both rows uses exactly `11∤d`, `13∤11t`, `3∤D` ✓. 2-adic slot profiles `(1,1,0)` vs
`(3,3,0)` (need `4|j` and `16|j` respectively) ✓; slot 3: `3|d` keeps 3 out of the old numerator, new one has 9 ✓;
rays: old odd labels have odd `v₅` (`t≡10 mod 25`) or odd `v₁₁`, new odd labels have both even
(`t′≡4 (25)`, `t′≡2 (11)`) ✓.

## 2. Independent replays (fresh code, one Python process, `ulimit -v ≤1.5 GB`, each <85 s, `mktemp -d` scratch)

1. §4 algebra and `CᵀG₁C=G₂`, `det=p`, Type I identity: all 102 primes `p=3361+5148j`, `j<400` ✓. Lattice at 3361:
   shortest vectors norm 2, 7 (no norm 1); the only primitive plane with determinant ≤60 is the `v,l` plane (13) ✓.
2. Separation, exact rational BFS of share pivots (I first coded a wrong pivot that made share i equal 1/2,
   giving a spurious common slot `p/2`; with the correct rule): depth 9 at 3361 (1534 points per orbit), no common
   slot, no common ratio ✓. Same at depth 7 for the first admissible prime `j=33264000`,
   `p=171243075361` ✓. Without the extra congruences (prime `j≤39`), depth 6 also gives no contact: the congruence
   is a sufficient hypothesis for the proof, not visibly needed.
3. Beyond the claim: at 3361 the frame-1 orbit (depth 8) shares no slot or ratio with the depth-6 pivot orbit of
   **any** of the 15 ES solutions. EVIDENCE only; it supports, but does not prove, the stronger reading of §0.
4. §1 criterion: independent frame enumeration (loops over `b,d,g,a`, solve for I) at `p=241,1009,1801,3361`
   (13/34/47/33 frames; 1801 matches the note's 47, with 26 paying). For every frame: det p, `ga` nonresidue,
   `k<3p`, `gabd≤p`, `δ|g`; every paying frame decodes to an ES triple, and the decoded set **equals** the full
   brute-force solution set (8/19/23/15 triples) ✓. Short-plane lemma: all primitive planes with `N<p^{1/2}/2` in
   every such lattice are table rows (no tilts occur at these p) ✓. F2 control `(69,482,33258)` at 241 ✓.

**Not checked:** §§5–9 (complement), apart from the 1801 frame count; `scripts/z126_wild2.py` was not run (it serves
§5.3); SELLING §4's √q comparison quoted in §2; that the price ≤2 notion matches SELLING beyond its §1 text.

## 3. Critique and debate

* **Substance of §1.** The parametrization (2) is HSUPPLY §12's mixed equation; the new content is the lattice
  reading (orthogonal pair + common partner, index I in the saturated plane) and the sign `(ga/p)=−1`. The note says
  so in its screen; fine. "Frame test. I|H" is not a test (H=aI by definition); the test is `I|a` or `a|I`.
* **Weight of §4.** The "repair" is the observation that an unpaid frame and a Type I frame live on one lattice,
  related by a unimodular change keeping the det-13 plane. It is a clean, correct example and a good method-CX against
  "pivot/resplit orbits capture lattice moves", but it is one hand-built family, not a mechanism. The proved
  separation is **between two pivot orbits**; §0's "even across a slot-and-ray obstruction" reads as if frame 1 were
  cut off from all solutions. The body states the right scope; §0 should too (replay 3 makes the stronger version
  plausible at 3361 only).
* **§4 modulus.** `840·11·16·25` is over-restrictive: 7 and 840's 8, 5 are not used by the proof (they keep
  `p≡1 (840)`, which is harmless). Name which factor serves which condition.
* **Labels.** "PROVED (elementary §§1–5.1 …; §4 also Dirichlet)" is right for §§1–4. "No priority claim" is
  appropriate.

## 4. Required fixes (by location)

1. §1, sign paragraph: add "`gcd(ga,k)=gcd(ga,p)=1` since `k≡−p (ga)` and `ga<p`" before the Jacobi step.
2. §1, "Frame test": reword to "Test: `I|a` or `a|I` (equivalently `δ∈{I,a}`)".
3. §2, first paragraph: say all chain lattices are positive integral of determinant p; in the converse, say
   explicitly that `p∤w` is what makes `adj G` invertible at the primes of w.
4. §3, proof of (5): replace "by (4)" with "since `gb≤gabd≤p` and `ag≤p` by (4)".
5. §0 Result: scope the separation, e.g. "… to a Type I solution although the two pivot orbits are separated by
   every single slot/ray resplit (§4)".
6. Notation: P is both the saturated plane (§1) and the dyadic size (§3 onward); W is a vector and later a bound.
   Rename the plane (e.g. Π).
7. §4: list which factor of the modulus serves which congruence; drop or justify the 7. Optional.
8. §1 completeness paragraph: "exactly two" holds only after removing the gcd; put that clause first. Optional.

## 5. Triage

I agree with BARRIER-SCOPED for the note's main line. Within §§1–4: §1 is a re-encoding plus sign (DATA/method);
§2 is the SELLING §6 index observation plus a correct converse; §3 is a correct rigidity ingredient; §4 is a
METHOD-CX/positive-transfer example. STATUS delta: none (agree). Cross-review for §§1–4: **done (this file)**, once
fixes 1–6 are applied.
