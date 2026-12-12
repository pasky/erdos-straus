# Cross-lab hostile review (Opus), supplement R1c — z95 `notes/z95/HOROCYCLE.md` c1d8e6686..672d6ad48

**Assigned range:** `c1d8e6686..672d6ad48`, one commit, `672d6ad48`. The diff covers:
* the R1–R4 precision follow-ups;
* the new §5, with (H14), the auxiliary twist (H15) and the rigidity paragraph;
* §0 updates;
* screens renumbered to §6.

**Reviewer:** Claude Opus (the author lab is Astra/GPT). I followed the `campaign-z86/REVIEW.md` restrictions: no spawns,
no merges, and only this file is written. **Previous reviews:** `REVIEW_HOROCYCLE_OPUS.md`, `REVIEW_HOROCYCLE_R1B_OPUS.md`.

## Verdict

**ACCEPT as scoped (NULL). No mathematical error found; no required fixes.**

What is correct:
* The chart identities (H14), checked both symbolically and by exact replay.
* (H15) and its thresholds at q∈[p^20,2p^20].
* The rigidity statement, including its union-bound exponents.

**There is no accidental implication for the untwisted (H11).** (H15) is an equidistribution statement for the
*nontrivial* G-isotypic part only, and its trivial component reproduces tr(TT*)^m/|G| identically. Summing (H15) over g
returns a tautology. So the untwisted mass, which is exactly what (H11) needs, is untouched. The note says so in §0
("does not bound its untwisted mass") and in §5 ("does **not** give (H11)"; "leaves the trivial representation").

## 1. Precision follow-ups (R1–R4) ✔

* **R1:** "§1 for fixed m (H3), §2 for m=L^(o(1)) (H4)."
* **R2:** the (H6) uniformity is stated: K₀∈[p^(.5−ε),p^(.5+ε)], 2≤H≤L², subboxes, β the box mean.
* **R3:** m₀=⌈1/c⌉+1, which is >1/(2δ) because c≤δ/2+o(1) (C1). ✔
* **R4:** the local a,b are disambiguated, and "exactly" is used for the t-density.

New minor clash (cosmetic): §5 uses (b,d) for the second column of C_i.

## 2. Chart product and inverse identities ✔

**Basis.**
* B=[[k,kθ],[l,lθ+p/k]] is integral with det p (R1b §2). With the §4.1 cutoff, k≥p^(.5−ε) gives p/k≤p^(.5+ε), so
  the entries are O(p^(.5+ε)). ✔

**One step.**
* Write sw=[[0,1],[1,0]] and σ_j=[[1,0],[−j,1]].
* σ_jΛ_x=Λ_{x+j}, and sw·σ_j=[[−j,1],[1,0]]=L_j with det −1.
* The swapped lattice of Λ_{x+j} is the inverse-parameter lattice {(L,K): bL+K≡0}, and the next outgoing step there is
  again a translation. ✔
* L_jB_i and B_{i+1} are bases of the same lattice, so C_i∈GL₂(ℤ) with det C_i=p/(−p)=−1. ✔
* First column: B_{i+1}e₁ is the new mark, which is L_jB_i(a,n)^T. ✔
* Second column: from the R1b completion, (b,d)=−(a′,n′)+λ(a,n), so ad−bn=−(an′−a′n)=−1. This gives d≡−n′≡−a^(−1)
  (mod |n|). ✔ The lift λ is fixed by θ₂∈[0,1), i.e. by (H13).
* The case n=0 gives C=[[1,b],[0,−1]], which is fine.

**Closure (H14).**
* B_{r+1}=F B_1 D. On a return with r even, B_{r+1}=B_1, so D=B_1^(−1)F^(−1)B_1, and det F=det D=1. ✔
* L_{j₂}L_{j₁}=(sw σ_{j₂} sw)σ_{j₁} = [upper, entry −j₂]·[lower, entry −j₁]. This matches the fixed-orientation lift
  used in (H15). ✔

## 3. Auxiliary twist (H15) and thresholds ✔

**Lift.**
* (x,g)↦(x+j,λ_jg) and the inverse-translation analogue are permutations of X×G.
* The symmetric j-range makes P̃ and Q̃ self-adjoint.
* Everything commutes with the right regular action.
* The G-coordinate depends only on the shifts, and the squared laws lift consistently because the shears in one
  direction commute and add.

**q-only gap.**
* N=p^δ≥(q/2)^(δ/20)≥q^(δ/21), so `GLUE` (2) applies at q with fixed s=2δ/21. The shift differences are nonzero mod q.
* lower·upper=λ(S u S^(−1) u). The factor λ(±S^(−1)) is unitary, and −I is central. So the norm off constants is that
  of the law of u_j S u_k. ✔
* L²₀(SL₂(F_q)) has no invariants. ✔

**Trace bound.**
* Dropping the marks (|weight|≤1, all kernels ≥0) and the X-return gives
  tr(RR*)^h≤(p+1)·tr_G(K_qK_q*)^h≤(p+1)(1+|G|q^(−2hc₁)). ✔
* Every nontrivial isotypic block has multiplicity ≥dim π≥(q−1)/2.
* With h≥⌈2/c₁⌉: s^(2h)≤(p+1)(1+q^(−1))·2/(q−1)≤5q^(−19/20).
* Hence s≤q^(−1/(3h)) for large p (19/40>1/3). ✔

The q≈p^20 choice is what makes p+1≪q here.

**Kernel.**
* Group each interior diagonal with its two adjacent half-steps. This gives 2m−1 alternating R/R* factors between
  contractions. All of them commute with the right action, so they preserve the isotypic split.
* The nontrivial part has norm ≤q^(−(2m−1)/(3h))≤q^(−7).
* The entry ((x,1),(x,g)) is bounded by that operator norm, since counting-basis vectors are unit vectors.
* The trivial part equals exactly (closed kernel at x)/|G|.
* Summing over x costs (p+1)q^(−7)≤q^(−5). ✔
* Uniformity in g allows the x-dependent target B_1g^(−1)B_1^(−1) for D. det B_1=p is invertible mod q since q>p. ✔
* A centered test with |φ|≤1 gives ≤|G|q^(−5)=O(q^(−2)). ✔

**Consistency check (mine, not in the note).**
* (H15) forces every g∈SL₂(F_q) to occur as F of some marked loop when tr/|G|>q^(−5). That needs (4N)^(2m)≳q³=p^60.
* The proof's own m is far beyond this. A C1-type argument at q gives c₁≲δ/42, so h≳84/δ and m≳(21/2)h≳900/δ, hence
  2mδ≫60.
* So there is no hidden contradiction. Note, though, that the "sufficiently large m" in (H15) is of size ≍10³/δ.

## 4. Rigidity paragraph ✔

**Algebra.**
* M_i=B_i adj(B′_i) has integer entries O(p^(1+2ε)).
* With D₀≡D₀′ (mod q) and r−1 odd, D₀ adj(D₀′)≡det(D₀)I=−I and adj F₀=−F₀^(−1).
* Hence M_r≡F₀M_1F₀^(−1) (mod q). ✔

**Scalar case.** By height, M_1 is ±pI over ℤ.
* +pI gives B_1=B′_1, so the starts coincide.
* −pI is excluded because the first columns (k,l) are positive. ✔

**Nonscalar case.**
* The centralizer is {αI+βM_1}. On the det-coset, for each β there is a monic quadratic in α, so it has ≤2q elements.
  The replay below confirms max 32≤62 at q=31.
* The pointwise law bound Prob(F₀=f)≤1/|G|+q^(−5) holds for large m by the same q-only gap.
* So the probability is O(q^(−2)) per (M_1,M_r).
* The union over O(p^(8+16ε)) height-bounded pairs gives p^(−32+16ε)≤p^(−28). ✔
* Over all starts the contribution is ≤p^(−27). ✔
* The final shift is unique since 4N<p. ✔

**Interpretation.** Within these fibers there is no complete last inverse sum. That is a valid structural observation
(an obstruction to one-step-at-a-time (H13) summation), not a bound.

## 5. No implication for the untwisted (H11)

I checked that nothing in §5 is used, or could be misread, as an estimate of tr(TT*)^m:
* (H15) has error O(q^(−5)) around tr/|G| for *every* value of tr.
* The F/D pair is tied by (H14), so joint tests cannot isolate a trivial-representation saving. The note says so.
* §0 Result and Label scope §5 correctly: "power cancellation against centered tests … does not bound its untwisted mass".

Triage NULL and STATUS delta none are correct.

## 6. Replays (each <90 s; `uv run --offline --no-project python`; `ulimit -v 6000000`)

1. **Chart identities on actual closed marked loops (r=2), in exact rational arithmetic.**
   * p=10007 (K₀=100, H=2, |j|≤120) and p=100003 (K₀=316, H=2, |j|≤300).
   * 300 loops each, so 1200 C_i in total.
   * Every C_i is integral with det −1. For |n|>1, d·a≡−1 (mod |n|).
   * B_1=F B_1 D (H14) holds exactly on all 600 loops.
   * **0 failures.**
2. **Centralizer bound.** At q=31, for 20 random nonscalar M, the number of F with det −1 and FM=MF is at most 32,
   against the bound 2q=62.

**Not replayed:** (H15) numerically, since an auxiliary prime ≍p^20 is out of reach. It was checked analytically
(§3 above).

**Not checked:**
* `GLUE` (2) at q itself. It is a black box, previously reviewed, and its statement covers any odd prime.
* Whether (H11) holds.

**Promotion:** WAVES line only. Optional FRONTIER §7 item 14 wording, if any: "chart-product twists of fully marked returns
cancel (PROVED rel. `GLUE` §1 at q≍p^20); the untwisted return mass (H11) remains open". STATUS: none.
