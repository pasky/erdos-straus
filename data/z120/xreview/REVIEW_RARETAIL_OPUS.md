> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

# Review: z120 `notes/z120/RARETAIL.md` (cross-lab Opus review of Astra work)

**Pin:** `4e3cc6b047020fe0d9c099e9e07c006f458b6d96`, fresh worktree. **Scope:** the whole of RARETAIL (§§0–9) and `scripts/z120_raretail.py`. I checked it against `notes/z116/WINDSEMI.md` §§5, 7, 11, 18 (the inherited interfaces), `notes/z120/SHORTCORE.md` §§11–12, `notes/z108/HU.md` Extension S (S3) and `notes/z93/GLUE.md` §13 (26). I made no edits, commits or messages, and used no other models. All scratch files are in `/tmp/rt_review/`. Each compute process ran under `ulimit -v 1800000` with timeout ≤ 600 s.

## Verdict summary

| Item | Verdict | Basis |
|---|---|---|
| §1 Lemma (`Σ|J| ≤ Y p^{o(1)}`), `|T| ≤ p^{1+o(1)}` | **ACCEPT** | read line by line; numeric control |
| §2 dual obstruction theorem (blockwise grid certificates) | **ACCEPT** (scoped barrier; label missing) | read; Frobenius and ratio algebra re-derived |
| Theorem A (`R_H ≫ p^{−15/16−ε}`) | **ACCEPT by reading** | (4), (5), (7), (8) re-derived; Katz–Deligne taken as an interface; numerics at feasible p say nothing |
| **Theorem B (57/121 ⇒ ES at p≡1 (24))** | **ACCEPT** (cosmetic scope fix) | proof re-derived; author script replayed; my own end-to-end check on 966,594 labels; exhaustive core boxes; sharpness checked at actual primes |
| Theorem C (S3-conditional, exponent `1/(4√e)`) | **ACCEPT-WITH-FIXES** (one cosmetic constant typo) | read |
| Theorem D + §7 (small-q / GRH forced score) | **ACCEPT** (label wording fix) | read; (19)/(20)/(21) checked independently |
| §6.2 extraction (21), "h ≤ 3 always pays" | **ACCEPT** | algebra re-derived; checked on 8,484 labels |
| Theorem E (thin-arc falsifier) | **ACCEPT by reading** | |
| Theorem F (S3-conditional tail order) | **ACCEPT by reading** (label incomplete) | (26), (27) re-derived; Σ|R_y| numeric control |
| **Overall** | **ACCEPT-WITH-FIXES**: nothing fatal, nothing local to the mathematics, only cosmetic or labelling fixes | |

None of these items claims ES, eventual ES, or a forced score at the 57/121 threshold. The note itself says this correctly.

## Theorem B (§4): checked in full

**Interface generalisation.** The note extends W §18 from H = −1 to all H ≡ 3 (mod 4), using α = H − j, β = H, Ω = 2H − 1. I re-derived this:
- From W (5): α(W_y) = H_p(y) − J_y and β(W_y) = H_p(x) − J_x.
- Right-multiplying by B^{J_x} gives β(Z) = H_p(x) = H_p(y) (W §7).
- The core sign rule gives 2H − 1 = −Σσ_l.

That yields (10): H = (1−Σσ)/2, j = H + Σ_odd z, outer B exponents summing to ν = H + Σ_even z, and E = 4yν − tr(core). The script uses the convention A=[[1,0],[2,1]], B=[[1,−2],[0,1]]; I confirmed it reproduces W (29).

**Independent end-to-end replay.** My own code (`/tmp/rt_review/check.py`, `t1.py`) does the following:
- computes J and H from their floor-sum definitions with an O(log) floor-sum algorithm, checked against direct summation on 7 moduli;
- builds Z = [[p,−2F],[2y,−p−E]] and decomposes it into its own A/B word by nearest-even Euclid, with no use of (10);
- checks every formula in (10) against the directly computed j, E and H.

Over **all** primes p ≡ 1 (24) below 25,000 and all negative-character labels with j > 0 (966,594 labels):
- (10) holds on every label, and every Z lies in ⟨A,B⟩ with sign +.
- Every label with R ≥ 57/121 (7,217 of them, 5,214 peaks) has H = −1 and a three-letter core.
- For each of those I built the explicit W §18 K4 decode and **verified 4/p = 1/A+1/B+1/C exactly**.
- The largest R on cores of length n ≥ 5 is 1102965/2343961 ≈ 0.47056, at core (557,1,1,1,−1), p = 24481. This is the sharpness family, approached from below.
- The largest R with H ≠ −1 is 37/81, at p = 193, core (2,1¹⁰), n = 11. It matches the note's exact formula `(t+1)(33+41t)/(7+11t)²` at t = 1.

**The n=3 decode.** If u, w ≥ 2 then `1−R = 16v²uw(u−1)(w−1)/(y+1)²` gives R < (u+w−1)/(uw). So R ≥ 57/121 forces an endpoint 1 or 2, or an endpoint 3 with partner 3 or 4. Since p = 16tuvw − 4(tu+tw+vw) + 1 and p ≡ 1 (3):
- u = 3 gives 3 | w(t+v);
- w = 3 gives 3 | tu.

The new (3,4) case is therefore covered. The W decode only needs the divisibility; I checked the gcd condition k | t g² prime by prime.

**Exclusion of longer cores, re-derived.**
- Inequality (11) holds, with C = 121/114 coming from |tr| < 4y and j > 0.
- Dropping negative excesses is legitimate because both factors are positive.
- The constant of the right-hand side is C·j₀(20 − 8j₀) ≤ 12C. Its linear coefficients are C(20 − 8j₀) at odd positions and 8C·j₀ at even ones; mixed coefficients are 8C between opposite parities.
- The mixed coefficient of y is 2·l(k−l)(n−k+1) ≥ 2(n−1) > 8C for n ≥ 7.
- For n ≥ 13:
  - A sign switch adds 2(h−1)(n−h) ≥ 2(n−2) to the linear coefficient.
  - The alternating sum is ≤ b + 2, so the right-hand linear coefficient is at most C(20+4b) (odd l) or C(8+4b) (even l).
  - At an endpoint with b = 0 the other subword has even length, so j₀ = 1 and 12C < 13.
  - With no switch: all-negative gives j ≤ 0; all-positive needs n ≡ 3 (mod 8), with deficit only at n = 19, which any excess pays for (19 − 12C ≈ 6.26 > 12C − 10 ≈ 2.74).
- The n = 11 all-positive arithmetic is correct: 1936t² − 176t − 1200 > 0 for t ≥ 1.

**Script.** Replayed in 5.9 s; its output matches the note: 6/28/120/496 patterns, exceptions as stated, minima 2672/2672 and 0/7520/4000/7520/0, and the control tuples (5,4), (7,5), (11,9), (4,3), (3,3), (0,0), (2,2).

**My own exhaustive core boxes** (`t2.py`, computed from the core matrix): n = 5 with excess ≤ 7, n = 7 with ≤ 3, n = 9 and 11 with ≤ 1, plus 300k random cores with n = 13…31. There is no violation of R < 57/121 for n ≥ 5 once the congruence admissibility (top-left ≡ 1 mod gcd(4y, 24)) is imposed. No pattern with H ≡ 3 (mod 4) has a negative lower-left entry.

**Sharpness** (`t4.py`). I took actual primes p ≡ 1 (840), p ≡ −11 (mod 4y), for T = 3, 213, 2103, 21003, and computed R directly:
- p = 156241, 813961, 8048881, 856655521;
- in each case χ(y) = −1, H = −1, core [T,1,1,1,−1], and R = (T−1)(57T−9)/(11T−3)² exactly;
- 57/121 − R = 1.4·10⁻⁵ at T = 21003.

**Cosmetic fix (B1, §4 line 158).** The all-unit positive cores attain R = 12n/(n+3)². At n = 11 that is **33/49 > 57/121**, and at n = 19 it is **exactly 57/121**. Both are excluded **only** by p ≡ 1 (8), since p ≡ −n (mod 2(n+1)) forces p ≡ 5 (8). The proof handles this, but the sentence "sharp supremum … under the first two conditions" should say "at p ≡ 1 (8)". It should also note that the non-strict "≥" in (9) depends on that mod-8 exclusion at n = 19.

**Consistency with z116 and SHORTCORE.**
- Theorem B strictly strengthens W §18 item 2 (1/2 with an H = −1 gate becomes 57/121 with a χ gate).
- It agrees with W's "R < 1/2 for n ≥ 5".
- It agrees with SHORTCORE §11: family A tends to 57/121 from below, and for R > 97/225 only A is unresolved; under j > 0 that makes 57/121 the right cutoff.
- The wrong-H value 37/81 also appears in SHORTCORE/RECIPROCITY.

## Theorem D, §6.2 and §7

**§6.1.**
- The arc gives m = 4qt(1 − {p/4qt}) ∈ [4t/G, 8t/G].
- The sign switch (qt, z) / (t, qz) gives χ(y) = −1. Also (u, m) = 1, since any common factor divides p.
- The labels are distinct: the u-ranges are disjoint because q ≥ 3, and p/(4uu′) ≥ p/(16q²T²) > 1 because qT⁴ = o(p).

**§6.2.**
- J_y = y/m + O(m): the integral of the wave is (2y/m)·½ because m ≡ 3 (mod 4).
- The identities for h and e hold, and (19) follows from reciprocity. I re-derived the combination 4S(y) − 2S(2y) = (p+m)/(4y) + (1/p+1/m)/(4y) − 1 − 4s(y,m) + 2s(2y,m).
- (20) follows.

**Numeric checks.**
- `t5.py`, exact Fractions, all negative labels at primes p ≡ 1 (24) below 1500 (8,484 labels):
  - (19) holds with independently coded Dedekind sums;
  - all 381 successes of (21) give a verified Type I equation and an exact 4/p identity;
  - no unpaid label has h ≤ 3.
- `t6.py`, p ≈ 10¹²: R_x·h ∈ [0.99985, 1.00031] on 12 small-m labels, with J_y − y/m = O(1).

**Extraction (21).**
- gcd(x,h) = gcd(u,h) because x + h = ue and (e,h) = 1.
- (h, g²) = (h, u²), and h | g²y ⟺ h | u²y (checked prime by prime).
- The h = 2 and h = 3 reciprocity arguments are correct.

**Parameters for (17).** With C large and then c small:
- K = L^{1/3}/(C log(2qL)^{1/3}) ≥ K₀, and G/K² = C³ log(2qL), so the saving is (2qL)^{−c₁C³}. That suffices for Erdős–Turán at H = (qG)².
- qT⁴ = o(p) needs 4Cc^{1/3} + c < 1, which is fine.

**§7: a correct sketch of the classical Vinogradov–Korobov estimate.**
- The deficit recursion Δ → Δ(1 − 1/r) is re-derived. The exponent bookkeeping ℓ^{r(r−1)/2+D−Δ} = X^{r−Δ/r} checks out. So does the "bad" branch: the target exponent stays ≥ v because each drop is ≤ D/r ≤ r.
- Taylor window: |α_j| ∈ [W^{−3j/2}, W^{−j/2}] for j ∈ [1.08K, 1.12K].
- The operator norm is N·(α + 1/N + 1/(N²α))^{1/2} ≤ N·W^{−j/4}, which is better than the claimed W^{−j/6}.
- After Hölder, |S|^{s²} ≤ W^{−2s}ΣRRe (normalisation re-derived), so |S| ≤ W^{−c/K²}. This matches (22).
- **Recommended:** cite a classical source for (22) (e.g. Titchmarsh Ch. VI or Karatsuba's Vinogradov method) as a cross-check. That is not required.

**Label fix (D1, lines 5, 11, 280).** Repository convention (STATUS §1B) is "PROVED rel. Lean-checked Dirichlet GRH (Alpöge; Sutherland checks; unrefereed; deduction not formalized)". The note should use that wording. It should also name the deduction q ≪ log²p (Ankeny/Bach). As written, "relative to Dirichlet GRH" under a PROVED label could be read as unconditional.

## Theorem A (§3): by reading

**(5).** The case split holds:
- A ≡ B ≡ 0: all w_b vanish and every shift repeats. The two affine constraints cost δ^{min(s,2)}, giving p²V⁴δ⁶ ≤ pV⁸ exactly at V = p^{1/4−3η/2}.
- Exactly one of A, B vanishes: O(p).
- AB non-constant: Σ_x Kl(AB(x)) = O(√p), by SL₂ monodromy and Deligne, as in GLUE §13 (26), which is reviewed upstream. I used this as an interface and did not verify it independently.
- AB a non-zero constant: a single pole, so s ≤ 4, giving p^{3/2}V⁴ ≤ pV⁸.

My random-model diagonal (≈ p²V⁴δ⁸) is consistent with this bound.

**From (5) to (4).** The Hölder exponents (3/4, 1/8, 1/8), Σμ² ≪ KLD log p, and the final (p·2V/(K²L))^{1/8} all check out.

**(7) and (8).**
- The line contributions are pc/(48m) + p/(12cv).
- The two large terms cancel in 2H − 2.
- b(1−η) = 1/32.
- Discarding, the area/triangulation count, and the final mean error O(log²p·(1 + p^{2η+ε−b})) are all correct.
- The score R ∼ p/(mv) is correct: 4yJ_x ≈ p^{1+η}/4 dominates −3p/4.

**Residual.** This is the most intricate part of the note and I checked it by reading only. My numeric probe (`t8.py`, p ≈ 10⁸, η = 0.15) shows errors of the same size as the main term p^η/4. That is expected, since the theorem needs p^η ≫ log²p, and the probe is uninformative either way.

## Theorem C (§5): conditional on S3, by reading

- Identity (14): I checked the divisibilities, w/(d²bp) = Σ, and the absence of vanishing subsums. It is used as S3 = Extension S of HU (`F^±_3(n) ≪ n^ε`, all numerators); the definitions match.
- (15) is unconditional and correct.
- The Vinogradov–Burgess supply: log(β/(θ+κ)) < ½ for β < ¼ + κ√e. The Turán–Kubilius/Cauchy contradiction, the 1*χ ≥ 0 harmonic mass, and the bilinear van der Corput step with F a bounded power of A all check out.

**Cosmetic fix (C1, line 239).** "the leading term per positive odd r is `4Q/(π² m r²)`" should read **`2Q/(π² m r²)`**. Twice the real part of (2/(πir))·Q(e(d/4)−1)/(2πid) is 2Q/(π²rd). Summing over odd r gives Q/(4m) = y/m, as the note states; with 4Q one would get 2y/m. The stated conclusion is correct; only the displayed constant is wrong.

## Theorem F (§9): conditional, by reading

- (26) is re-derived exactly and checked numerically (`t5.py`).
- Same-line cancellation works because Σ(1 − 4·1_{2|j})/j² = 0, with the odd generator coming from odd (r,d).
- The off-line identity (27) is verified algebraically: −w/(p²r²e²k) = Σ, with non-vanishing subsums because |d|, |e| < p and p ∤ ed.
- The cost bound y/(r|d|s|e|) ≤ 1/(r|e||k|) holds.
- Numeric control (EVIDENCE, `t7.py`): Σ_y|R_y| = 404, 725, 1244 at p ≈ 10⁴, 5·10⁴, 2·10⁵. That is polylog-like growth, consistent with (24).

**Label fix (F1, line 392).** The lower half of (25) uses §§6–7 (PNT, Erdős–Turán, (22)), not only "classical Dedekind identities". The label should say so.

## §1, §2, Theorem E

**§1.** The divisor-bound proof is correct, including the h = 1, r = p edge case. The enlarged-target inequality with constant c ≈ 1/8 holds. Numerically, max_Y Σ_{[Y,2Y)}|J|/Y is 10.5, 14.6 and 17.4 at the three primes above.

**§2.**
- Frobenius² = (p−2)(p/(p−1))² is re-derived, so d(M,N) ≫ √(max(M,N)/p).
- The Q construction keeps both marginals, stays non-negative and is supported off T.
- min(√ρ, ρ√(MN))/d ≤ √p·ρ^{3/4} = o(1) when |T| = o(p^{4/3}).
- **Cosmetic (S1):** the theorem has no label in §0 (§0 only lists §§3–4, 6–8). It should be added as PROVED/BARRIER-SCOPED.
- I did not check the Kim–Lee / El-Baz–Strömbergsson–Wu comparison. It is external, marked Assessment, and not used.

**Theorem E.**
- The moduli 4u·h/gcd(h,u²) and m are coprime.
- Σ_h gcd(u²,h)/h ≪ τ(u²) log T, with τ((qt)²) ≤ 3d₃(t), and the short-interval d₃ bound holds.
- The unions over q ≤ L² give X·L^{−8} and X·L^{−A−5}, both o(X/log X).
- Non-vacuity at q = 11 holds: 2, 3, 5, 7 are residues at p ≡ 1 (840).
- The only averaging over p is in this falsifier, and the note flags it.

## Fatal / local / cosmetic

- **Fatal:** none.
- **Local:** none affecting the mathematics.
- **Cosmetic or labelling:** B1 (mod-8 dependence and the n = 19 tie), C1 (4Q → 2Q), D1 (GRH wording), F1 (Theorem F inputs), S1 (§2 label).

**Triage (Assessment).**
- Theorem B is a decoder improvement over W §18.
- Theorems A and D give forced scores of size p^{−15/16} and exp(−L^{2/3+o(1)}), far below 57/121, for a quantity STATUS does not track.

So this does not pass the STATUS test. I recommend at most the WAVES line plus a FRONTIER §7 line ("forced Hardy score vs. 57/121 gap"). It does not belong in STATUS §1.

## Residual uncertainty and what I skipped

- Theorem A (5) relies on the Katz–Deligne pullback bound, used as an interface and not independently verified.
- §7 and Theorems A, C, E, F were checked by reading and re-derivation, not by formal or numeric verification, since no feasible p tests them asymptotically.
- I did not audit S3 or Hu/OAI26.
- I did not consult external papers or the `paper*.tex` manuscripts, did not build Lean, and ran no bulk searches.
- Theorem B and the §6.2 identities, by contrast, are covered by an independent engine I wrote myself, alongside the author's.
