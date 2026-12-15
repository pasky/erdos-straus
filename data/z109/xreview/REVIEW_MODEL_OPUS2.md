# REVIEW_MODEL_OPUS2 — independent Opus hostile review of z109 MODEL

Target: `notes/z109/MODEL.md` at `4b5acd88ef1a45029f0c8ee90c80eddb537764de`. Range `main..4b5acd88e` = `26b31ec59` (R1)
+ `4b5acd88e` (R2); only that file changes (154 lines, no scripts/data). Base `022a2180d`. Read via `git show`; no
checkout. Author: OpenAI Codex GPT-6.3 Astra (xhigh), per the orchestrator's check of the session model. Reviewer: Claude
Opus, so this **is a cross-lab review**. It is the second independent Opus review: the separate R1 review covers
`26b31ec59` (§§1–5), and this one covers R2 (`4b5acd88e`, §6 and its dependencies). (Correction: the first version of this report
wrongly named the author as Claude and the review as same-lab.) Replay: `rev_model2_replay.py` → `rev_model2_replay.txt`
(this directory; plain Python, <1 s, <100 MB).

## 0. Verdict

| claim | verdict |
|---|---|
| §2 lattice lemma: in every model R of U, a fixed-rank integral symmetric `A` with `det ±1` is `GL_k(R)`-congruent to an ordinary matrix, so `w·w ≡ sign(A) (8)` for characteristic `w` | **CORRECT rel. z84 `IE1_ALGO` §4 + §4.1 first paragraph (Gram LLL in U)**, both branches re-derived |
| §3 rank three: (G) ⇒ `−t` nonsquare mod n | **CORRECT** (rel. §2, positive case only) |
| §4 first paragraph (gcd normalization, `−1` square mod g ⇒ `g≡1 (4)`) | **CORRECT**, but **not needed** for §6 (S1) |
| **§6: U ⊢ K of `notes/z108/COMPLEX.md` §2.1, no norm hypothesis** | **CORRECT rel. §2 and van der Blij; U proves full K.** All pairings, determinant, signature, characteristic vector and mod-8 square re-derived by hand and replayed |
| §5 consequences (in U, ES at an odd prime gives an explicit nonsquare; U ⊢ ES ⇒ U ⊢ nonsquare existence at odd primes) | **CORRECT** as scoped; note the nonsquare already follows from §3 (R1), §6 adds the other sign |
| §0 label "PROVED rel. z83–84, z108, van der Blij" | acceptable; dependency list should be sharpened (S2) |
| §0 triage TARGET / STATUS delta none | **understated** (M1) |
| priority | **missing repo prior art** (M2) |

No ES claim, no restricted-family overclaim. No STOP file seen. No provider errors.

## 1. §2 (the only bridge from ordinary lattice theory) — checked

* **Majorant.** `A=PᵀDP` over the ordered fraction field F, `S=Pᵀ|D|P`, `det S=|det A|=1`. The inequality
  `(xᵀAy)²≤S[x]S[y]` needs no square roots in F: triangle inequality then weighted Cauchy–Schwarz via Lagrange's identity
  `(Σ|d_i|X_i²)(Σ|d_i|Y_i²)−(Σ|d_i|X_iY_i)²=Σ_{i<j}|d_i||d_j|(X_iY_j−X_jY_i)²≥0`. Also `|A[x]|≤S[x]` directly. ✓
* **LLL input.** z84 §4 (U-loop, re-derived in `data/z84/xreview/REVIEW_IE1_ALGO_OPUS2.md` §1) with the §4.1 Gram clause:
  for positive definite integral `cS` the partial determinants `D_i` of `UᵀcSU` are positive **integers**, the swap
  ratio `<3/4` drops the product by ≥1, and coordinate bounds come from `|v_i|²≤(S⁻¹)_{ii}S[v]` with adjugates. The
  reviews of z84 checked §4 and the §4.1 symbolic descent, not this one-paragraph Gram clause; I re-derived it here
  and accept it. Alternatively, K is universal, so by z83 §10 (Kaye conservation) it suffices that IE₁ proves it. ✓
* **Bounded branch.** Lovász `δ=3/4` with `|μ|≤1/2` gives `b_{i+1}≥b_i/2`; with `∏b_i=1` and `b_1≥1`, every `b_i` lies
  between `2^{1−k}` and `2^{k(k−1)/2}`. Then `S[c_i]` is ordinarily bounded, so all `|c_iᵀAc_j|` are, and integral elements
  of a discretely ordered ring that are bounded by an ordinary integer are ordinary. ✓
* **Isotropic branch.** `b_1<1` ⇒ `A[v]=0`. The row `(v·c_j)` generates the unit ideal (cofactor expansion of `det=±1`).
  Two-entry Bézout columns `(x,y),(−b/h,a/h)` have determinant 1, and the final gcd is `1`. Then
  `w↦w−mv` (division by 2) gives `w²∈{0,1}`, and `x↦x−(x·w)v` kills both pairings. This splits the ordinary plane
  `[[0,1],[1,ε]]` with a unimodular complement. The recursion is external on the ordinary rank. ✓ (Bézout and
  division in U: z79 `IE1_BASE` §4, base and step in IOpen, so one `IR` use.)
* **Mod-8 transfer.** `w'=w₀+8w₁` with `w₀` ordinary. Then `w₀` is characteristic for `A₀` (an ordinary integer that is
  even in R is even in ℤ), and `w'ᵀA₀w'−w₀ᵀA₀w₀∈8R`. Sylvester inertia holds over any ordered field. van der Blij is
  applied only to ordinary data. ✓

## 2. §6 — checked (hand derivation + replay B/C)

`C=[[−nt,−n],[−n,−4u]]`: `det=n(4tu−n)=nd>0` and the trace is negative, so `C` is negative definite and `sign A=1−1−2=−2`,
`det A=−(nd)²`. Next, `e₃·v=0`, `v²=−td` and `Av=−d e₄`. Gram in `X,Y,e₃,e₄`:
`[[ (1−th²)/n,0,−ht,−h ],[0,−(1+tk²)/d,0,−k],[−ht,0,−nt,−n],[−h,−k,−n,−4u]]`, with change determinant `1/(nd)`, so
`det=−1`. The vector `w=(1,1,0,t)` has row `(n,−d,−nt,−4ut)`, which agrees with the diagonal mod 2. Its persistence uses `nd` odd and
`w∈old⊂new`. `A[w]=n−d−4ut²≡n−d−4ut=−2d≡2 (8)` since `d≡3 (4)` follows from `n≡1 (4)` and `4|n+d`. The signature
`−2≡6` gives a contradiction. `h=s⁻¹ mod n`, `k=r·t⁻¹ mod d` exist since `(n,t)=(d,t)=1`. The hypotheses match K
exactly: `d≡−n (4t)` with `n,d>0` gives `u>0`, and `n≡1 (4)` makes n odd. The extension to `n=1` is also right.

Replay (`rev_model2_replay.txt`):
* **A** (EVIDENCE, ℤ only): 75,390 instances of (G) with `n,d≤600` (5,111 with `(n,d)>1`; 29,464 with `n≡1 (4)`).
  0 violations of §3 and 0 of §6.
* **B**: the closed-form Gram entries, determinants and characteristic squares of §§3,6 are exact rational identities
  on 3,000 random parameter sets.
* **C**: 3,960 genuine integral §6 gluings in ℤ exist (necessarily `n≡3 (4)`), including 137 with `(n,d)>1`. All are
  unimodular with signature −2 and characteristic square ≡ −2 (8). This confirms the construction is consistent and
  needs no coprimality.

## 3. MUST fixes

* **M1 (triage/export).** "Triage: TARGET, STATUS delta: none" understates a PROVED logic theorem. Proposed triage:
  BARRIER-BROAD (logic screen), with a STATUS §4 item-4 clause such as: *"`U ⊢ K` (z109 `notes/z109/MODEL.md` §§2,3,6, PROVED rel.
  z84 Gram-LLL and van der Blij; reviews …). Hence in U an ES answer at an odd prime yields a nonsquare (`±t`), and `U ⊢ ES`
  would give `U ⊢` existence of a quadratic nonresidue at every odd prime. A U-model with an all-squares odd prime must miss
  (G) there."* Add a FRONTIER §4.18 screen line, and add a pointer at `COMPLEX` §2.1/FRONTIER L1568, where K is presented as an added
  axiom. Note that K is not promoted to a reciprocity theorem there. STATUS item 4's "open: whether IE₁ proves … the QR supplements" should
  say that only the **existence** directions remain open. The universal no-root directions follow by this method (see S4;
  `−1` was already known, z79 §4/Smith 1993). For the AGENTS gate, this report and the separate R1 Opus review are both cross-lab reviews of an Astra author.
* **M2 (priority/overlap, repo-local).** Cite:
  (a) `BRAINSTORM/bsA_wu_rokhlin_sign.md` (O174). The ES sign is the characteristic (Wu) square mod 8 of a positive
  rank-3 lattice of determinant p, with genus `G⁻(p)={w·w≡p+6 (8)}`. This is the same mechanism as §3 in ℕ.
  (b) Weak-arithmetic reciprocity results recorded in `Z66_IE1.md`, `data/z66/ie1/lit_idelta.md` §5 and `Z65_LOGIC2.md`:
  Smith NDJFL 1993 Thm 3.11 (IE₁, one standard prime), Jeřábek MLQ 56 (2010) Thm 5.7 (`IΔ₀+Count₂(Δ₀)` proves QR),
  Cornaros (IE*₂), Berarducci–Intrigila, and the D'Aquino–Macintyre quadratic-forms programme.
  (c) The classical van der Blij/Milgram route to reciprocity (external, unverified here).
  The genuinely new point to state is this: **universal** reciprocity exclusions for arbitrary (nonstandard) moduli in
  `U`/`IE₁`, without counting principles, via finiteness of fixed-rank unimodular lattices. External novelty is unverified.

## 4. SHOULD

* **S1.** §6 does not need the gcd normalization. Integrality, `det=−1`, `old⊂new⊂(nd)⁻¹old` and the mod-8 computation
  never use `(n,d)=1` (replay C, 137 instances with `g>1`). Drop the §4 reference. This removes the binary
  `g≡1 (4)` lemma from K's dependencies, so §6 needs only §2 (the indefinite case).
* **S2.** §0 dependencies: K uses only z79 §4 (Bézout/division), z84 §4/§4.1 Gram-LLL and van der Blij. z108 enters only
  through §5. Name the z84 §4.1 Gram clause explicitly, and mention Kaye conservation as an alternative route.
* **S3.** In §2, spell out `δ=3/4`, the square-root-free Cauchy–Schwarz (Lagrange identity), Sylvester over an ordered
  field, and "an ordinary integer even in R is even in ℤ". These are one-liners. As written they are implicit.
* **S4 (reviewer observation, Assessment, not claimed by MODEL).** The same gluing gives further universal QR
  exclusions in U. For example, with `p,q` odd, coprime and positive, `diag(p,q,−pq)` glued by `(e₁+ae₃)/p`, `(e₂+be₃)/q` (`a²q≡1 (p)`,
  `b²p≡1 (q)`) is unimodular of signature 1 with characteristic square `p+q−pq`. Thus `p≡q≡3 (4)` excludes mutual
  squareness (replay D: 3,520 consistent integral cases, 0 mutual pairs with `p≡q≡3 (4)`). This is worth a short follow-up
  section, scoped as universal no-root statements only.
* **S5.** §0 "hence ES at an odd prime supplies a quadratic nonresidue": say it was already given by §3 (R1). §6's
  new content is the second sign, i.e. K.

## 5. Coverage and non-covered dependencies

Covered: all of §6, §2 and §3, §4's first paragraph, and the §5 decoder arithmetic against COMPLEX §§2–2.1.
I checked the n=3 counterexample in §4 and did not audit the rest of §4's rank-five algebra (superseded; R1 §§1–5 is under
separate review). Taken as given: z84 §4 U-loop (two prior Opus reviews), z83 §10 conservation, the z79 §4 Farey
Bézout, the COMPLEX §2 decoder (Opus-reviewed), and van der Blij's lemma (classical). External priority: not searched
(no external actions).
