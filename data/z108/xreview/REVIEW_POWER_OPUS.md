# REVIEW_POWER_OPUS — hostile cross-lab review of z108 POWER (commit 679b7b398)

Reviewer: Claude Opus (Anthropic). Author lane: POWER (GPT). Scope: `679b7b398:notes/z108/POWER.md` and
`679b7b398:scripts/z108_power.py`, read via `git show`; sources were the pinned TeX in `D/sources`, the cktang88 snapshot
in `D/news` (ct1 = PairedNorm.md, ct7 = PairedNorm.lean, ct8 = ScaledFrame.md) and `ESC/ScaledFrame.lean@0b5819d`
(read-only fetch). I did not execute any fetched code. No ES claim arises. No STOP was seen.

## Verdict by claim

| claim | verdict |
|---|---|
| §1 algebra: X,K,c, uniqueness of the two c's, `⌊√p⌋=12t²`, every split | **CORRECT.** Checked by hand: there are 6 units × 4 choices in ℤ[ω], ±1 survive in ℤ[√−3] for odd norm, and `D=j−i` |
| §1 "whenever p,X,K are prime … these really are two misses" | **FALSE for the second miss. MUST-1** |
| §1 point example: 26 primes all positive, least nonresidue 13, QuickII hit at 7, Lucas | **REPRODUCED** with the author script and independently (coreutils `factor`, Euler criterion, sympy BPSW). It does **not** satisfy PairedNorm's hypothesis (MUST-1) |
| §2 citations: Gaps `I:main`, `I:gap`, `A:simple`; Beal `thm:beal`, `thm:catalan`, `thm:repunit` | **Match the pinned TeX** (lines 238, 257, 14056; 115, 3462, 3178), with γ=χ and S=P renamed. The applications are valid: `gcd(p^b+4qe,4q)=1`, U is odd, `N>D`; Catalan forces (9,−8), so `−1/c²` cannot be the square term |
| §2 block bound `V>(p/4)^{mγ}/(1173^m L_m^{3m} rad R)` | **CORRECT.** It multiplies m independent pointwise triple bounds; a repeated simple prime must be <3m; the large primes of R appear once; `R≪p^8`; `108γ−8=1.237`. SHOULD-2 |
| §3 Thm items 1–4 (CONDITIONAL on Schinzel H) | **Logic checks out** in every step I tested (below). In item 1 and §0, "both sources" inherits the scope error of MUST-1 |
| §6 F1–F4 | OK |

## MUST-1 — the "two misses" claim is false (replayable)

PairedNorm's checked implication (ct1) assumes that `(p+3)/4` fails **and** that `¬ScaledFrame.At p 3 2`, where
`At p L t := ∃ s a b d A, 0<s ∧ p+s=4Aad ∧ b²+dt²=Ls ∧ s.Coprime t ∧ (2ab)²≡t² [MOD s]` (ScaledFrame.lean l.16).
`ScaledFrame.first` proves only `¬At ⇒ Confined3(K)`, using the b=a=1 case. The converse is not available, and it fails
in this very family:

* **The point example `t=66598700` has an At hit** `(s,a,b,d,A)=(159, 3767104423807045491457551063830, 17, 47, 4)`.
  With `v=(A+pa)/s`, the denominators `(Aad, Avd, pavd)` give an exact ES solution, checked with `Fraction`.
* Every t ≤ 19240 for which p, X and K are all prime (t=11505, 15625, 18845, 19240) also has an At hit. Note that
  `5|t` is forced.

Consequently, the §1 point "counterexample" and Thm item 1's "both PairedNorm sources entirely positive" are proved only
under the necessary consequences `Confined3(X) ∧ Confined3(K)` (Frame/Split exist). They are not proved under
PairedNorm's actual hypotheses. At the point example the scaled construction itself already solves ES. The H
construction does not force `¬At(p,3,2)`, which is an unbounded Type-I-type family.
**Fix:** in §0, §1 and §3 item 1, replace "two misses" by "Confined3(X), Confined3(K) (necessary for the two misses;
`¬ScaledFrame.At p 3 2` is not imposed, and fails at the point example)". The §0 Result should then read "…can be
entirely positive at primes with both Confined3 conditions…". The METHOD-CX is weakened accordingly: it shows that
Confined3 alone does not force a negative source prime, and it gives no counterexample inside the PairedNorm residual.
Replay: `data/z108/xreview/review_power_opus_scaled_hit.py` (`--search` reruns the t ≤ 19240 scan, ~10 min).

## Checks of the H construction (no defect found)

* **Uniform hypotheses.** Both uses of H involve fixed finite systems (the first in q; the second in w, with
  `z=z0+Qw`), with positive leading coefficients. No uniform or quantitative H is used: each q gets its own system.
  Fixed divisors are handled correctly. The L-primes are units because G(Lz)/G(0) ≡ 1. At q and at the fresh primes,
  exact valuation is achieved by avoiding the Hensel lift. Other primes are covered because the total degree and the
  number of forms are bounded independently of q and all primes below q lie in L.
* **Positivity of fixed readings** (Hilbert in `ℚ(β)`, `β⁴=−144`). `x⁴+144` is irreducible and the field has no real
  places. `N(1−tβ)=P(t)`, `β≡1/t` at π, and `z=β^{2h}G(1/β)` is integral. π is a local square at the places above
  2N(z) once t is deep. Hence `χ(G(t))=1`; this is correct.
* **Choice of q.** `(a/q)=(q/a)=(r/a)=−1` holds since a≡1 (4). `q≡2 (3)` is exactly what keeps `3∤4q−a`. Both
  `k_i≡−a` and `l_i≡−1/a (4q)` are ≡3 (4) and are the first lifts. The q-valuations at b are `iq` and
  `(E/4+a(i−1))q`, and the cross terms are q-units because `a²≢1`.
* **Irreducibility.** Eisenstein at the growing prime of `H_k`/`W_d` works for X, Y, A and B. For `N_d`, Capelli
  applies over `ℚ(√−qd)` with norm `W_d/144²`, which is not a square, so the degree is 8. The constant ratios make the
  forms pairwise non-associate.
* **Misses at moving k.** Here p≡1 (t≡0 mod k), `q≡a/(4i)` or `1/(E+4a(i−1))`, `r_j≡R_j` or `aR_j`, and the last prime
  is ≡ 1/4 ÷ (known factors). Every divisor therefore lies in a finite positive-rational set that does not depend on q.
  Correct.
* **Misses at fixed levels.** Every budget prime satisfies `(r/k)=(−k/r)=(p/r)=+1`. The case `2|budget` forces k≡7 (8),
  and the primes of `H_k` satisfy k≡−1 (r). Correct.
* **Item 3.** `(4U−p)(4V−p)=p²+4qd`, where T>0 forces both factors positive and `qd|pUV` forces `q|U,V`. I checked
  the bottom line against GEOM_LATTICE Thm 1 (II.b, II.d) with `ef²` or `eb²` = qd and q|e. ROTATE §11 needs
  s≡−p (q). All three are correct.
* **Chebotarev.** The exponent of S₈ divides 840 and m is odd. For `k_1` the splitting field is unramified at k (its
  discriminant is ∝`36³H_k³`), so the intersection with `ℚ(ζ_k)` is trivial. The negativity check
  `(aR_j/k)=(a/k)=(q/k)=(−k/q)=−1` is correct; `R_j` is an even power of 2. The later hit at f (`r_*≡−1 (f)`, a
  divisor pair `(1,r_*)` of `pX_f`) is correct.
* **Numerics.** `C³−C=12t²(3t+1)(6t−1)(6t²−3t+1)C` was verified. Since `t²=L²z²` contributes nothing simple,
  `S(c³−c)≍t⁷=c^{7/3}`.

## SHOULD

1. §4: with `q≡2 (3)` imposed, `3 | 1+4q` always holds. So "prime `1+4qd` not admissible for J≥2" should read
   "for any J≥1 under q≡2 (3)".
2. §2: the "≫" hides the constant `1173^{108}·∏_{r≤324}r^{324} ≈ e^{9.8·10⁴}`. The bound `V>p` is therefore effective
   only for `log p ≳ 7.9·10⁴`, and m=106 (318 slots) already suffices. State this so that "explicit length" is not read
   as practical.
3. Item 2, "subgroup contains −1": add the reason. Since `k_1≡3 (4)` is prime, `(k_1−1)/2` is odd, so any nonresidue
   has even order and its powers contain −1.

## Not covered
I did not check the QuickII ↔ index `(k+1)/4` identification with cktang88 STATE.md. I did not check the
`notes/z102/RECORD.md` §2 / z106 determinant-one coordinate conventions beyond the T identity.
