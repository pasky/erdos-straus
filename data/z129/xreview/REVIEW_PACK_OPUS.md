# Hostile review: z129 PACK at `66a562316` (Opus)

Reviewer: Claude Opus (Pi side agent z129-rpack), a different lab from the Astra author. Object: `git show 66a562316:notes/z129/PACK.md`
(96 lines; the commit adds no scripts or data). Dependency: `397dfcfb6:notes/z129/RELAY.md` §§1–4. Out of scope: `notes/z129/PIVOTS.md`
(changed in the same diff range) and the later main commit `a2adea26c`, which adds PACK §4 (blocking number). That commit fixes the
Markov wording below to `U³V²`, but §4 itself is **not** covered by this review.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–3. The fixes concern the label, scope, priority and wording.
**Triage: RECORD-minor**, a new scoped structural theorem on the repository's side. It supersedes no STATUS row, and the
log³ *count* it contains is already in STATUS (z79/z80). **No CLAIMED proof of ES.**

## 1. What is claimed, restated
On `H<p≤2H`, `U=log H`, `V=log U`, `Y=U^K`, `Z=H^c`, the construction is `m=sr=4gdj−1 | p+4gd²`, `C=(pj+d)/m`,
`(x,y,z)=(gdC, pgdj, pgCj)`. Outside `o(π(H))` primes, at least `U³/V^B` hits survive, with `gdjC` squarefree, `2∥j`, all odd
primes other than p above Y, and no odd prime shared between the products of two hits. The upper side, "maximum packing
≤ f_II(p) ≤ (log p)^{3+o(1)}", comes from Elsholtz–Tao and Markov.

## 2. Line-by-line checks (by hand unless marked replayed)

**Arithmetic of (1).** `p+k = 4gd(pj+d)/m`, so `x=gdC`. Also `kj = C+d`, which is equivalent to `4/p=1/x+1/y+1/z`. `x<p<y`,
`z/y=C/d≫1`, C is odd, `v₂(y)=v₂(z)=1` and `p∤gdCj` by size: all correct. *Replayed* (exact rationals, 2551 random small instances
with `j≡2 (4)`): the identity, `4x=p+k`, `4y/p−1=m`, `x<y<z`, C odd, `m≡3 (4)` and `(−p/m)=1` (the F1 screen) all hold.
Distinct r give distinct y, hence distinct triples: correct, since r is the unique prime factor `>√m` of m.

**Disjointness at a fixed r.** `4gd²≤4Z^.06<r`, so the residue determines `gd²`. g is its squarefree kernel (the
decomposition is unique without needing `(g,d)=1`), and s is determined by `s<4gd` and `sr≡−1 (4gd)`. Correct. *Replayed* at
`r=1000003` over 413 small indices: no residue repeats. Hence `Var(N|digits)≤Λ` (Bernoulli sums, independent across r in the
CRT model, disjoint within each r). Correct.

**(2), upper bound.** The g progression mod s on `[Z^.01,Z^.02]` has harmonic mass `O(L/s)` since `s≤Z^.002`. BT on
`(Z,Z²]` with modulus `≤Z^.05` gives `O(1/φ(4gd))=O(V/(gd))`. Total `≪U³V`, uniform in all digits, because `4gd²≡−p (s)` has
exactly one g-class whenever `(s,2d)=1`. Correct.

**(2), lower bound (the priority item).**
* At 3, j must avoid 0, `1/(4gd)` (r is a unit) and `−d/p`. These classes coincide exactly when `3|p+4gd²`, so the extra
  mod-3 condition is necessary and sufficient. *Replayed* (the equivalence holds on all samples).
* At `l≥5` at most 2 of `l−1` unit-lift classes of j are excluded, so the product is `≍_K V^{−2}`. The d, s and g masses
  `≫_K L/V`, `L/V` and `L/(sV)` follow from Brun's pure sieve plus Möbius on squares above Y. The `O(√D)` error is fine since
  `√D≥Z^.005>s`.
* The Bonferroni tail: the order is about 100V, the density sum `≤2log(KV)`, and the term count and moduli are
  `exp(O_K(V²))=Z^{o(1)}`. *Replayed:* `log[(2log KV)^k/k!]` lies well below `−100V` for `K∈{100,1000}`, `V∈[2,30]`.
* Net exponent: `Λ≫_K L³V^{−5}`. B is absolute and the constants depend on K and c, as stated.

**BV error with sieve multiplicities.** The nonzero Bonferroni terms are (a, one event per prime of a), so there are at
most `2^{ω(a)}≤τ(q)` classes per `(g,d,s,a)`, with `q=16gda≤Z^.11`, below the BV level at `x=Z`. Then
`T(q)²≤τ(q)⁴ΣF²`, where the number of factorizations is `≤τ₃≤τ²`. Since `1/φ(q)≪V/q`, Cauchy splits the sum into
`Στ⁸/(gda)` (Euler products, `U^{O(1)}`; the a-sum over Y-smooth squarefree a is `≤∏(1+2⁸/l)`) and `ΣF⁴/(gda)`. For the
latter, each four-tuple of s gives one g-class mod `w≤Z^.008<Z^.01`, so its cost is `O(L/w)`, and `Στ(w)⁴/w=U^{O(1)}`. Then
`ΣT·E≤(ΣT²/φ)^{1/2}(ΣE)^{1/2}≪U^{O(1)}L^{−N/2}`, with the O(1) independent of N. Correct. Maximal-endpoint BV (for partial
summation against 1/r) is the standard form. "Ineffective" is right, via Siegel–Walfisz inside BV.

**§2 transfer.** The Bonferroni brackets are pointwise, so using the opposite bracket on negatively signed terms gives a
valid pointwise upper bound for `(N−Λ)²`. Given the s-congruences, the private congruences and the mod-3 congruence, the
digits at `5≤l≤Y` are independent in the CRT model: s has no prime factor ≤Y and r is larger than Z. This gives a gap of
`U^{−100}·O(U⁶V^{O(1)})`, with the base weights bounded via `E[N₀²]≤E[Λ₀+Λ₀²]` (the disjointness of the untruncated base).
The transfer error is `Z^{11+o(1)}/H=H^{−1+11c+o(1)}`, which is fine for `c≤10^{−5}`. In fact each term is a single residue
class, so the error is `O(1/H)`; the note's "period/H" is a cruder but valid bound. Chebyshev then gives `O_K(HV^{3B}/U³)`
exceptional integers, which is `o(π(H))`. Correct.

**§3 collisions.** Every pair type is covered:
* squares in A: `O(U³/Y)`;
* A–A′: (3) as stated, and my own count gives `≪U⁴/l`, so the note's `U⁶` is generous;
* the same-index cases A–C, C squares, and `l|j,l|C⇒l|d`;
* A–C′, using `l∤m`;
* C–C′ with nonzero `dj′−d′j`, taking the extra digit from the side with the larger `v_l(m)`;
* C–C′ with zero determinant, at most one j per `(g,d,s)`, giving `Z^{−.958}`.

Transfer to the interval uses `Pr≤1/[m,m′]+1/H` on index-only conditions. Pairs at the same r are incompatible. The private
primes and s are not denominators. All losses are `o(1/U)`. Correct.

## 3. Required fixes (by location)
1. **§0 Result and Label, priority and novelty.** At almost all p, "≥(log p)^{3−o(1)} Type II solutions" is already PROVED
   internally with an explicit constant: `f_II(p)≥(1/(896ζ(3))−ε)log³p` (z79 `notes/z79/LOWER_TAIL.md`; STATUS "Other prime
   lower tails"; FRONTIER line ≈2817). The note never cites this. Add the comparison, and state that the new content is
   *disjoint supports, squarefree slots and Y-roughness*, not the count. Relatedly, Elsholtz–Tao's almost-all bound is only
   `(log p)^{0.549}` (ET Thm 1.8), so do not let the abstract read as a count record against the literature.
2. **§0 Result wording.** "there are `(log p)^{3+o(1)}` … triples" is ambiguous. Write "a family of `≥(log p)^{3−o(1)}` …
   exists; the maximum size of such a family is `(log p)^{3+o(1)}`".
3. **§3 last paragraph.** Markov cannot give "`≤U³V` on almost all primes"; it gives `≤U³Vψ(U)` for any `ψ→∞`. Use `U³V²`
   (main `a2adea26c` already does this in §4; the §3 sentence should match).
4. **Label.** PACK re-proves its own mean, BV error and transfer, and uses only RELAY's identity (5) and its method pattern.
   Say "PROVED rel. maximal-endpoint BV (ineffective), BT, Mertens, divisor bound, CRT; ET Thm 1.1 and PNT for sharpness;
   construction and method after RELAY §§2–4", rather than "relative to the private-prime construction". RELAY's eleven reviews
   are all ACCEPT-WITH-FIXES, so the dependency itself is sound.
5. **§1 j-sieve (minor clarity).** When `l|p+4gd²`, the class `j≡−d/p` is the nonunit r-class, which has no primes. Say "at
   most two *unit* classes", and that E(q) is taken over unit classes only.
6. **Triage line.** "RECORD (repository comparison)" names no compared quantity. Use "RECORD-minor (new scoped structural
   theorem; supersedes nothing)".

## 4. STATUS recommendation
The proposed §1D addition is acceptable, at most as one clause appended to an existing §1D line (e.g. next to z120 ARTIN
repeated factors or RELAY's least-missed height). Do not add it as a new row. It must cite z79 for the count. If PACK §4
(blocking number, `a2adea26c`) passes its own review, that is the more natural single STATUS clause and would subsume this
one. This review counts as the one cross-lab review the gate requires; no published record is claimed.

## 5. Coverage
* **Checked:** all of §§0–3 and the falsifier screens F1–F4 at `66a562316`, against RELAY §§1–4 at `397dfcfb6`.
* **Replayed:** with one Python process under `ulimit -v 2 GB` and `timeout 90` (runtime <10 s, scratch
  `/tmp/tmp.jHphxwN1iN`): the identity, sizes and parity; F1 (Jacobi); the mod-3 coincidence; fixed-r disjointness; the
  Bonferroni tail sizes.
* **Not checked:** the internal numbering of the ET theorems (I relied on the repository's `PARITY_AUDIT.md` E2 row, which
  places the prime averages in Thm 1.1); PIVOTS; PACK §4 at `a2adea26c`; and a full numeric simulation of the packing.
  I did no independent rederivation of BV beyond its standard statement, and no external priority search for
  "disjoint-support" packings.
