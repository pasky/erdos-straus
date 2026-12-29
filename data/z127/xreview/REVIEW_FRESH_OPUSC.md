# Hostile cross-lab review: z127 FRESH (`notes/z127/FRESH.md` at a00e2e83d)

Reviewer: Claude Opus (independent; other lab than the Astra author). Scope of reading: whole note, with priority on §§4–7
(simultaneous assembly, fixed-h theorem, error budget, hypotheses). Cited sources read: UNROLL §§1, 7–7.3, 11. Not read:
WILD §7, TRACE, GEOM_LATTICE, EXTRACT, CRITICAL (cross-references only).

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES. I found no mathematical error in §§1–6. The fixes are about
wording, scope and triage. **Triage: NULL** (WAVES line only). **STATUS delta: none** (agree).

## 1. What the note really proves (substance)

After the walk coordinates are eliminated, every payment in §§1–6 is the classical congruence at a single modulus:
* II: `q | hp+2`, `h | q+2`, `e=(q+2)/h`, `8q | p+e`;
* I: `q | 2p+h`, `8q | pe+1`.

The walks only supply the fact that **q divides `u_j` and `A_m` at one common index pair**. The genuine extra content is:
* (a) `(p/q)=(P/q)=−1`. By (3) this is automatic for the sign chosen from σ.
* (b) λ has full order mod q.
* (c) The index class of the norm-walk hit agrees mod 4 across all q. This is the CRT compatibility, because `4‖q+1`.
* (d) The sign `VS≡ε`.

(c) and (d) together cut each q-event to about a quarter of the p-class. My replay gives 0.246 (below). So the §2 theorem
reads: "for almost all `p≡1 (8)`, there are ≫R classical type-II moduli and ≫R type-I moduli whose index classes are
mutually CRT-compatible." It is correct, but it does not move toward a pointwise statement. The note itself says so
(§0 Scope, §7), and it does so honestly. The exceptional bound `X exp(−c√(log X/log log X))` is weaker than the classical
ES almost-all bounds. The note makes no improvement claim, and that is correct.

## 2. Line-by-line checks (all PASS unless noted)

**§1 identities.**
* `q|u_j` gives `V²≡−p (mod q²)`, because `q²|u²`. Likewise `q|A_m` gives `−pS²≡1 (mod q²)`. So `VS≡±1 (mod q²)`.
* `V/S≡−p·VS`. The cross tests are equivalent to `p≡−2/h` and `p≡−h/2`.
* `e≡7 (8)`, because `q+2≡5`, `h≡3 (8)`.
* Both reciprocal sums reduce to `ph+q+2=8qhD` (II) and `pq+2p+h=8qhD` (I). Both are exact.
* `h≠q+2` by residues mod 8, so `0<h,e<q`.
* The `2:q` ratio makes the payments distinct.
* (3): `(h/q)=−1` by Jacobi reciprocity, since `(−2/h)=1` for `h≡3 (8)`. The `(P/q)` formulas are right.
* No paying q divides `3p+2` or `2p+3`: substitution gives `q|h−3` or `q|3h−4`, and h=3 is excluded by "h−2 nonsquare".

**§1.1.** (T) gives `q|hp+a` at the + orientation. Both rows multiply out to `hp+a=qb(4ahD−1)` and `hp+a=qb(4ahD−p)`.
"At a failure of both types every divisor of W avoids both classes" is just the contrapositive. It is correct but
classical, as the note admits.

**§4 Frobenius chain.**
* With `(p/q)=(P/q)=−1`, Frobenius gives `z^q=−z`. So `z^(2i)=−1` and `C_i=0` at `i=(q−1)/2≡1 (4)`.
* For `m=ki` with `m≡1 (4)` we have `k≡1 (4)`, so `z^m=z^i`.
* The norm of `ε/S_i` is `1/S_i²=−p₀`.
* The coset `(ε/S_i)⟨λ⁴⟩` has `(q+1)/4` elements when the order is full.
* `λ^((q+1)/2)=−1`, and `(q+1)/2≡2 (4)`. So the `λ²`-coset carries the opposite sign. Requiring `4|j` is what makes the CRT
  over `q+1=4·odd` consistent. Correct.

**§3 order sieve.**
* The Kummer involution `τ: √2↦−√2, ζ↦ζ⁻¹, β↦β⁻¹` is **central**. I checked this independently by composing
  `(s,c,a)`-automorphisms: `στ=τσ`. Bad q ⇔ `Frob=τ` ⇔ q splits completely in the degree-`r(r−1)` Galois fixed field.
* The ERH Chebotarev error, summed over `r≤T^.01` and `h≤T^.002`, is `≤T^.556`. Even the stated degree-squared form
  suffices.
* Middle range (6): the progression length is `≥T^.48`, the sieve has dimension at most 2, and the factor `1/log K` comes
  from the small-prime exclusions. Without that factor the middle range would cost `ηT` and break (5). With it the cost is
  `O(ηT/log K)`, with an η-free constant. Correct.
* Sign split: the squarefree kernel of `h−2≡1 (8)` is `>1` and is not 3, so there is a prime `l≥5` with odd valuation. At
  l=5 with `−1` excluded the split is 1:2, so "≥ a third" holds.
* The `h/φ(h)≤C₀` cut is justified by `∑1/φ(h)≪log x`.

**§5 assembly.**
* The greedy failure event lies in `⋃_B{B⊂Succ, Succ∩(list∖(B∪N(B)))=∅}`, and `N(B)` is deterministic given B.
* Independence gives `e^{−.9M}∏_Bρ`.
* `∑_{k≤.02M}(4M)^k/k!≈exp(.126M)≤exp(.2M)`, which checks numerically.
* Neighbour mass is `O(ML·(L²/K+Y^{−.09}))=O(M/L⁵)`. The `K=L^8` choice suffices.
* Bonferroni tail: `(e/15)^{30M}≤e^{−10M}`.
* Moduli: `exp(64ML)` with `ML≍2κb² log X`, so `≤X^{1/4}` for small b.
* Box counting over **all** pairs, with an injective normalized pair per prime, avoids any uniformity assumption on the
  normalization. That is correct.
* `M≍R` and the index bound are right.

**§6 fixed h.**
* `|𝒫|≫X/log^{3/2}X`. Semilinear `f(s)≍√(s−1)`, `s−1≍δ`, BV at level `X^{.5−δ/2}`. The two-large-factor tail is
  `O(δ^{3/2})` against the `√δ` main term. Correct.
* Local densities δ_l and `∑δ_l=(3/2)loglog z+O(1)` are right.
* Successes at q are disjoint from the exclusions at q.
* Bonferroni through 100W: `(3e/100)^{100W}`.
* Moduli are `≤X^{.102}`.
* List mass `≫W/(φ(h)(B+10)log W)` needs `φ(h)≲W/(log W)²`, which matches H.
* The `U_h` bookkeeping makes the middle-range loss `O(η)` relative to (9) uniformly in h. This is the key uniformity
  point and it is correct.
* Compatibility: `∑_{r>K}m_r²≪H²W²/K=O(W^{−B−6})`. Union over `2H` lists. Indices are `X^{o(1)}`.
* Events at the same q in different lists are disjoint: the block fixes the type and `p₀(h)` is injective in h.

## 3. Independent replays (CERTIFIED for the listed items)

Scratch: `mktemp -d` → `/tmp/fresh_rev_fa7Q`. Run with `uv run --offline --no-project --with sympy`, `ulimit -v 2000000`,
`timeout 90`. Each run took about 2 s.

* **§1 example, p=583689289.**
  * Checked: `≡169 (840)`, p, `3p+2` and `2p+3` prime, `16619²−2·20735²=−p`.
  * At `j=5227, m=19045` the residues mod q² match the table exactly, for both q=587 and q=131.
  * Signs: + at 587 and − at 131, the latter with `VS≡q²−1`.
  * σ is +1 and −1 respectively, and `(p/q)=(P/q)=−1` at both.
  * `D=124295` and `3898688`. Both triples satisfy `4/p` exactly (Fraction).
* **§1.1 example, p=3361, q=11.**
  * `(V,u,S,A)≡(40,22,118,88)`, `VS≡1 (mod 121)`.
  * Least h=9, `W=2750`. The divisor residue set mod 36 is exactly as printed. There is no II divisor (35 is absent), and
    `−p≡23`.
  * f=275, b=10, D=101 gives the triple `(909,11110,336066390)`, which is exact.
* **§4 chain, brute force.**
  * Covers q∈{19,43,67,131,139,163,211,283,307,331}: all are `≡3 (8)` with full λ-order and an h with `h|q+2`,
    `h≡3 (8)`. Signs follow σ.
  * Asserted for each: `A_i≡0`, `−p₀S_i²≡1`, `(p₀/q)=−1`, `(P/q)` per (3), and coset size `(q+1)/4` with norm `−p₀`.
  * Over all primes `p≡1 (8)` in `[10⁵,10⁵+4·10⁴]` and the first ten q: event (7) ⇔ direct existence of `j≡0 (4)` with
    `u_j≡0`, `v_jS_i≡ε`. There were 0 mismatches in 122 class-tests.
  * On the 30 hits: `VS≡ε (mod q²)` at m=i, 5i, 9i, and the cross test holds.
  * The hit ratio is 0.246, against the predicted ≈1/4.
* Script digests (scratch only, not committed; per the brief only this file is written): `ex.py`
  `a6a75cfbed4f49fea1f4287065b8dc23`, `chain.py` `79ce1fd677e41a2d769d8e574bfea3bc`.
  * A first run failed one assertion because I applied type I at q=19, h=3, where σ=+1 and the tie does not vanish. This
    was my test's error, not the note's. It confirms the σ-selection rule (3).

**Not checked:**
* UNROLL §11's Kummer degree `2r(r−1)` (cited, plausible, accepted).
* WILD §7 constants.
* The GEOM_LATTICE `II₁∪I_q` identification at 3361.
* The F1–F4 screen prose, notably F2's "131 outside the domain", which is unclear.
* Priority.
* The Lean status of Dedekind ERH. This follows the campaign convention via z99; I did not replay it.
* No numeric test of the asymptotic sieve constants. None is feasible.

## 4. Required fixes (by location)

1. **§0 Triage.** "NULL for pointwise ES; positive restricted almost-all theorem" is not one AGENTS class. Write
   `Triage: NULL`, and keep the almost-all theorem as a remark. It improves no STATUS quantity and changes no barrier.
2. **§0 Result and §2 Theorem wording.** "a single pair of positions … carries ≫R distinct payments" overstates the role
   of the walks. Replace it with words to this effect: "the moduli q of ≫R classical type-II (and ≫R type-I) congruence
   payments all divide one common adjacent pair on each walk". Also state that the payments themselves depend only on
   `p mod 8q` (§1 table).
3. **§0 Result clause on 3361.** "with the old sign entirely blocked there" reads as a failure at p. Write instead: "no II
   exit within the single test `(q,a,h)=(11,1,9)`; II is not excluded at p (§1.1)".
4. **§6 (8).** The range `11≤h` is misleading. h=11 (h−2=9) and h=27 (25) fail "h−2 nonsquare". The first admissible h
   is 19. State this.
5. **§0 Label.** Write the conditional input in the label itself: "PROVED rel. Lean-checked (unrefereed) Dedekind ERH …".
   Note that §§3, 5 and 6 are written at proof-sketch density (standard sieve and Chebotarev constants not tracked) and are
   not formalized.
6. **§6 "Size of the reference set"** (minor). Mention the case `r=t` (`n=dr²`). It is trivially negligible, but the text
   says "the two primes".
7. **§1.1** (minor). In row I/II, "type" assumes `p∤D`. Either note this or say "an ES triple" when `p|D` is possible.

Cross-review: this file supplies the cross-lab review for FRESH. No second review is needed, since no record or headline
is claimed.
