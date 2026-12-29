# REVIEW_BANK_OPUSF — hostile cross-model review of z127 BANK §6 end (2521 window), §7, §8

Reviewer: Claude Opus (independent of the Astra author), 2026-12-29. Object: `notes/z127/BANK.md` at `270c969b7`
(diff `99ac3e9ce..270c969b7`: commits `1245d2758`, `270c969b7`; no BANK scripts or data in the diff).
Scope of this review: **only** the "Even exact full generation can miss" paragraph at the end of §6, §7 and §8.
§§1–6 were not reviewed here (separate reviews). Dependencies read: LEAST §§1–3 (at `270c969b7`), REMDESC §1 and
§19.2 (floor construction). Not re-audited: LEAST §2's Burgess/Mertens/Brun–Titchmarsh mass argument (reviewed in
LEAST Opus A/B), Linnik, the content of the §7 external sources.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof, no major flaw. The mathematics of §8 and of the 2521 window is
correct line by line; the fixes are about attribution within the repository and the §0 block.

## 1. §8 line by line

Setting: `p≡1 (8)` large, `H≥1` Linnik exponent, `δ=ε/(10H)`, F = product of odd primes `≤(δ/2)log p`, ℓ omitted.

* `F≤p^δ`, `ω(F)≫ log p/log log p`: Chebyshev/PNT, `log F=(δ/2+o(1))log p`. ✓ (Chebyshev suffices; PNT is overkill.)
* **Branch ℓ≤p^δ.** ℓ is an odd prime (`(2/p)=1`). Prime `k≡−p (4ℓF)` exists with `k≪(4ℓF)^H≪p^{2Hδ}=p^{ε/5}`;
  `k≡3 (4)`; `ℓF|x`; k is not ℓ or a prime of F (else it divides p). `(ℓ/k)=(−1/ℓ)(k/ℓ)=(−k/ℓ)=(p/ℓ)=−1` since
  `(k−1)/2` is odd. ✓ As k is prime, for each `d|F` exactly one of `d, ℓd` makes `−p/G` a QR mod k. ✓ Count `2^{ω(F)}`,
  `G≤ℓF≤p^{2δ}`, squarefree, `G|x`, `(G,k)=1`. ✓
* **Branch ℓ>p^δ.** LEAST §2 with `κ=δ<θ` is applicable (`ℓ>p^κ`) and gives q with `p^δ<q≤p^{θ+ε/2}`, `(q/p)=−1`,
  and an odd prime `b≤B(δ,ε)` with `(b/q)=−1`; b is bounded, so `b<ℓ`, `b|F` (also after shrinking). ✓
  Shrink: cutoff `(δ/(2H))log p` gives `log F=(δ/(2H)+o(1))log p≤(3δ/(4H))log p`, so `h≪(4F)^H≪4^H p^{3δ/4}<p^δ<ℓ≤q`
  eventually (`ℓ≤q` because q is a nonresidue). Without the shrink `h≪p^{Hδ}` need not be `<ℓ`: the shrink is
  genuinely needed and correctly placed. ✓ `h≡−q (4)` ⇒ `k=qh≡−q²≡3 (4)`; `h≡−p/q (F)` ⇒ `F|x`; h is odd, `h∤F`,
  `h≠q`. ✓ `k≤p^{θ+ε/2+3δ/4}O(1)≤p^{θ+ε}`. ✓
* Signs at `(q,h)`: x: `(p/q)=(q/p)=−1`, `(p/h)=(h/p)=+1` (h<ℓ) ✓. b: `(b/k)=(−k/b)=(p/b)=(b/p)=1` (b<ℓ), so
  `(b/h)=(b/q)=−1` ✓. Any `r|F`: `(r/k)=(p/r)=(r/p)=1` (r<ℓ) ⇒ equal signs ✓. `−p`: `(−p/k)=(−1/k)(p/k)=(−1)(−1)=1`
  ⇒ equal signs ✓. Hence `−p/G` has signs `(s,s)` for every `G|F` and toggling b flips s: exactly `2^{ω(F)−1}` good G. ✓
* Odd index: branch 1, ℓ maps onto `G/G²` (k prime); branch 2, x and b span `F₂²`. With LEAST §1 ("onto `G/G²`
  suffices"). ✓
* State: `x/G≡−u²` mod k from `4Gu²≡−p`, `4x≡p`, `(G,k)=1` ⇒ e integral. Floor ⇒ `0≤e<u`. `j≥1` needs
  `x/G>k²/2>ku`, i.e. `p>2Gk²`; `Gk²≤p^{2θ+3ε}=o(p)`. ✓ Then `v≥k−u>k/2>u`, `k|u+v`, and `4G(uv+ke)=4x=p+k`. These are
  exactly REMDESC §1 Type II states with squarefree G and the §19.2 compact shape `0≤e<u<v`. ✓
* "Last payment test `u|x/G`": `x/G=uv+ke≡ke (u)`, `(u,k)=1` since u is a unit root, and `0≤e<u`; hence `u|x/G ⇔ u|e ⇔
  e=0`. ✓ Correct and sharp, and the note correctly declines to infer that it ever succeeds.
* Growth: `exp(c log p/log log p)=p^{c/log log p}=p^{o(1)}`. This is optimal up to the constant c, since
  `2^{ω(x)}≤exp((log2+o(1))log p/log log p)` bounds all squarefree divisors of x. So "many" is near the divisor-bound
  ceiling but subpolynomial; the commit subject "exponentially many" means exponential in `ω(F)`, not in log p. The
  note itself states the exact rate, so this is not a fix.
* Label: PROVED rel. LEAST §§1–3 (hence Burgess, Mertens, BT, QR), effective Linnik, PNT/Chebyshev, REMDESC §19.2
  (elementary). Correct; nothing from (G), the large sieve or §§1–6 is used. All inputs are effective; the note may
  say so (optional).
* Screens: F1 — at an odd square N, every prime r of x has `(r/k)=1` for `k≡3 (4)`, so `−N/G` is a Jacobi nonresidue
  and **no** compact II state exists at any such k; the construction correctly depends on ℓ and q. F2–F4 as in LEAST
  §4. "Unchanged" is acceptable.

**Main critique (attribution, required fix F1).** The sentence "This is a p-form improvement for compact launch cost
versus z116 §19" credits §8 with something that is a two-line corollary of LEAST §3 alone: in LEAST §3's branch ℓ≤p^κ,
`G∈{1,ℓ}` makes `−p/G` square at the prime k; in the q·h branch, `−p` has equal signs and b is `(−,−)`, so
`G∈{1,b}` works. With REMDESC §19.2's floor this already gives **one** compact II launch with `e<k/2≤p^{θ+ε}`,
bounded-size G. §8's genuinely new content is the **multiplicity** (`≥2^{ω(F)−1}` distinct squarefree G at one level,
all `≤p^ε`) together with simultaneous odd index. The note should say this explicitly.

**Toy replay** (Python, own script, one process, <1 GB, <90 s; scratch via `mktemp -d`). Not a test of asymptotics.
* Branch 1: 199 primes `p≡1 (8)` just above `10^24` with `ℓ≤40`, F = odd primes `≤13` minus ℓ: least prime
  `k≡−p (4ℓF)`; verified `(ℓ/k)=−1`, exactly one of `d,ℓd` per `d|F`, and for every good G the full state checks
  (integrality, `0≤e<u<k/2<v`, `k|u+v`, `4G(uv+ke)=p+k`, `j≥1`, `u|x/G⇔e=0`): 3,312 states, 10 with `e=0`.
* Branch 2 algebra: 200 primes above `10^24` with `3,5,7,11` all residues; F=1155, q nonresidue `>10^5` with some
  `(b/q)=−1`, h prime with the two congruences and `(h/p)=1` (the only use of `h<ℓ`, which is unattainable at toy
  size): verified x signs `(−,+)`, equal signs for all `r|F` and for `−p`, exactly 8 of 16 G, and all 3,200 states
  (0 with `e=0`).

## 2. The 2521 window (end of §6)

Replayed by hand and by brute force: `x=(2521+11)/4=633=3·211`, `211≡2 (11)`, order 10, `211⁵≡−1`; `p≡2`. Divisor
residues of `px` (squarefree) are `{1,2,3,4,6}`, disjoint from `{5,7,8,9,10}`. The reduction "a divisor `d|(px)²`
with `d≡−px` ⇔ a ratio `a/b`, `a,b|px`, `≡−1`" is correct because `px` is squarefree. Brute force over all
`d≤px` with `d|(px)²`: none `≡−px (11)`. ✓ Scope sentence (fixed window; not a missing prime, 2521 is soluble; not an
instance of the asymptotic construction) is correct. Minor (optional): the mechanism is the same divisor-residue miss
as the z108 SEEDS `p=2689,u=19` counterexample; a cross-reference would help readers.

## 3. §7 (Assessment)

Label "Assessment" and the "not a priority determination / no external input used" disclaimers are adequate. One
fetch confirmed the three cited URLs resolve to ES-related works with matching subjects (arXiv:2608.24035 "Sieve
dimension and search depth … n≡1 (mod 24)"; Cheng, "… Exact Local Obstructions and Finite-R Sieve Bounds"; Zenodo
"Quadratic nonresidues and the distribution of common divisors …"). **Not checked:** the content of Thm 4.6, Cheng's
text, the Zenodo exceptional set. z108 SEEDS indeed pins the pottertech revision `9c10428`. ✓

## 4. Required fixes

* **F1 (§8, first paragraph).** Replace "This is a p-form improvement for compact launch cost versus z116 §19" by a
  statement that a single compact II launch with `e<k/2≤p^{θ+ε}` and `G∈{1,ℓ}` or `{1,b}` already follows from LEAST §3
  plus REMDESC §19.2; §8 adds the multiplicity `≥2^{ω(F)−1}` of squarefree `G≤p^ε` and odd index at the same level.
* **F2 (§0).** §0 does not mention §8 or the 2521 example. Add a §8 Result/Label/Scope line (its label differs from the
  main theorem: no (G), no large sieve) and record review state ("§8 cross-model reviewed, this file"), triage and
  STATUS delta for §8.
* **Optional:** say "Chebyshev" instead of PNT; note effectivity; note the growth is `p^{o(1)}` and divisor-bound
  optimal up to c; extend to `p≡5 (8)` (ℓ=2, `k≡−p (8F)`) if wanted; cross-cite z108 SEEDS at the 2521 paragraph.

## 5. Triage

§8: corollary in a relaxation (compact launches), not an ES statement; it fails the STATUS test (no STATUS or FRONTIER
line quotes the z116 compact-launch cost, `git grep 53/36` empty). Proposed: **NULL/DATA-level corollary → WAVES line
only**, STATUS delta **none**; optionally one FRONTIER §6 clause merged with the z116 §19 "unpaid digit `u|M/b`" item
("many squarefree G at one level; the last test `u|x/G` is still unforced"). 2521 window: METHOD-CX, merge into an
existing FRONTIER §6 divisor-residue line if at all. §7: Assessment, no master-file entry.
