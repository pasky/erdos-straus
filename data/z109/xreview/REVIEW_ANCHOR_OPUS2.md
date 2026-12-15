# REVIEW_ANCHOR_OPUS2 — independent hostile review of z109 ANCHOR at `ebe798c5c`

Reviewer: Claude Opus (cross-lab with respect to GPT authorship). Range `main..ebe798c5c` (commits `cf6acbcd0`, `ebe798c5c`;
files `notes/z109/ANCHOR.md`, `scripts/z109_anchor.py`). Main focus: the new §5 (R2) and the corrected R1 scope in
`cf6acbcd0..ebe798c5c`. R1 (§§1–4, script) was reviewed separately (`REVIEW_ANCHOR_OPUS.md`); here I only check its corrected scope sentences.
Author files read via `git show ebe798c5c:…`; no checkout.

## Verdicts by claim

| claim | verdict |
|---|---|
| §5 R2 theorem: on infinitely many p≡1 mod 840 with least nonresidue ≫log p, first-window donors at U=(p+1)/2, V=(p+3)/2 jointly pay at Y with level h, legs s,t, ratio s/t ≥p^δ; common odd factor (M/5) outside 2pY and L coprime to the two-row bank ≥p^δ; neither row alone reaches any slot | **ACCEPT (PROVED rel. Linnik; Chebyshev/Bertrand suffice in place of PNT)**, subject to MUST 1–2 (wording/priority), not to mathematical repair |
| cross-window rule (2),(3): st∣Y | ACCEPT, checked by hand and exactly |
| donor rows, one-odd, signs pTs≡−1, pTt≡+1 mod h, output (pY,Dt,Ds) | ACCEPT |
| CRT compatibility of T and of the three p-moduli; reduced class | ACCEPT; two small exposition gaps (SHOULD 1–2), both true |
| raw obstruction at every slot | ACCEPT; independently re-proved by exact linear algebra on one instance |
| "not marked" | ACCEPT relative to the z107 POTENTIAL §4 menu: a Type I marked output has integral p-free ratio (`(pAB/4,YA/4,YAB/4)`), Type II outputs have two p-slots; here p∤Y and s/t is not an integer |
| corrected R1 §0 scope ("raw charge group, not every lcm bank"), lcm factor 22, joint bank missing 3, 29 | ACCEPT, replayed |
| R1 Overlap paragraph | **incomplete** (MUST 2) |

## Proof audit of §5 (line by line)

* t≡151 mod 576 gives t≡7 mod 9, t≡23 mod 64, u≡50 mod 64, v≡4 mod 64, s≡8, h≡31 mod 64; u≡2 (4), v≡4 (8), so 2³∥s, L odd. (u,v)=2 since t=3u+1. Identities h−1=u(v+3), 3h−1=tv verified symbolically. The "other root" remark is right: 3s²−(3t²−4t+4)s+(t−1)(3t−1)=0 has roots 1 and uv.
* (3): u/2 odd | p+1, tv/4 odd | p+3, the two odd parts coprime, and 32∣ph+1 from p≡1 (32), h≡31 (64); hence 4uvt∣ph+1, i.e. st∣Y. Correct.
* Rows: (b+1)/(pUTs)=1/(pU), (c+1)/(pVTt)=3/(pV). One-odd: U odd, s even; V≡2 mod 16 and 2∥c give S odd, pSTt odd, pVTt even. Correct. Product of charges pTs·(pTt)^(-1)=s/t, sign −; price st∣Y; m=1.
* T congruences: the zero modulus is odd and coprime to hL (s,t units by (2); M/5 units since h≡5/3, h+1≡8/3; (s−3t,h)=(4t,h)=1; (s−3t,L) via 3(h+1)=3t²−t+4 and 4t≡−1 → 71/16). (b,c)=1, b,c prime to odd part of st, b≡−2, c≡2 mod h, b≡−2 mod L, c vs L via 2t≡1 → 17/4, b,c prime to M and 3. All correct, with the q=3 caveat below.
* p-moduli: pairwise gcds are 1,1,2 (I checked u/2, v/4, t against 3, M, h, h+1 using t≡−1 (M), t≡1 (3) and (2)); residues 1 and −3 agree mod 2; class reduced (3∤vtc). Linnik gives p≤M^O(1); p≡1 mod 8·3M gives least nonresidue >B≫log M≫log p. Sizes t>M, h,s≍t², s/t≍t/… ≥M/3, L≍h/32, M/5 coprime to 2pY (Y≡2/3 mod ℓ). L∣Y from p≡1 mod h+1; L prime to p,U,V (≡1,1,2 mod L... U≡1, V≡2), T, s, t. Correct.
* Raw obstruction: the row-1 raw group (three slot ratios, three 2·slot/p) is ⟨2U/p, b, pTs⟩; W₁∣U only, 7∣T only (7∤pstbc), then b's odd prime outside pst kills the last exponent; row 2 likewise with W₂, 7, c/2>1 odd. Correct.
* §2 consistency: with a=s at U, r=s/(u/2)=2v, q=1, the §2 bound 12·r² ≫ h holds, as the note says.

## Independent replay (bounded, stdlib, own code)

`data/z109/xreview/rev_anchor2_r2.py 71` (33 s, <2 GB cap): builds M, t, T, b, c, W₁, W₂ by the note's recipe at B=71, finds the first PRP p in the class (log₁₀p≈1505.8, after 95 steps; strong-PRP to 15 bases — evidence for primality, not a certificate), and checks every displayed identity, divisibility, coprimality, one-odd, 2/p, 4/p, st∣Y, L∣Y, gcd(L, two-row lcm)=1, M/5∣T off 2pY, p≡1 mod 840 (least nonresidue 73). For the raw obstruction it uses a gcd-free coprime base of all six raw charges per row and all six targets {s/t, ps, pt}^{±1}, and exact rational Gaussian elimination: **12/12 targets have no rational (hence no integral) exponent solution.** 0 FAIL lines; output `rev_anchor2_r2.out`. Exponents at this instance: log t/log p≈0.018, log h/log p≈0.037, log(M/5)/log p≈0.017, log L/log p≈0.036 — δ is real but tiny (Linnik-driven); the note claims nothing sharper.
`rev_anchor2_r1scope.py`: (6072,770385,2250271240) is one-odd 2/p at 12049 with lcm exactly 22·lcm(output); the joint bank of the two §1 rows misses 3 and 29; F=13300, G=4370, F/G=70/23. All as stated.

## MUST fixes

1. **§0 R2 quantifier.** "On infinitely many hard primes …, genuine jumps from the first two 2/p windows have nonword ratio, level, … all growing" reads as a statement about all such jumps. The theorem is existential. Proposed: "On infinitely many hard primes of least nonresidue ≫log p, the first two 2/p windows admit a genuine joint Y-chart jump whose nonword ratio, level, both reduced legs, a common unsupported odd factor and a bank-missing output factor are all ≥p^δ."
2. **Priority/overlap is understated.** The Overlap paragraph says POTENTIAL §§6–7 gave the separation "at 21841"; in fact `notes/z107/POTENTIAL.md` §6 proves it on an **infinite** progression (rel. Dirichlet): a Y-chart two-row nonword Type I output, missing prime 137 from the joint bank, no single row at any slot. And `notes/z108/DONOR.md` §4 already proves (rel. Linnik and PNT, least nonresidue →∞) a growing common unpaid odd factor ≥p/(log p)^O(1) (stronger than M/5≈p^δ here) and a prime missing from the supplied bank. Neither has power-size level or legs (POTENTIAL fixes h=111; DONOR's h is polynomial in r, i.e. (log p)^O(1)), uses a moving Y anchor fed by the first two windows, or the opposite-window locking (2). Proposed Overlap sentence: "Infinite two-row separations with a bank-missing prime exist already (POTENTIAL §6, rel. Dirichlet; static-anchor, growing common factor DONOR §4, rel. Linnik/PNT). New here: sourcing from the first two windows via the cross-window locking (2), with level, legs and their ratio ≥p^δ."

## SHOULD fixes

1. The two quadratic arguments ("forcing 71", "forcing 17") multiply by 3 and so say nothing at q=3, which really divides L. Add: 3∤s−3t (s≡1 mod 3) and 3∤c (c≡−1 mod 3). Both true.
2. "By the preceding checks … the sole common factor of any two moduli is 2": the coprimality of u/2, v/4, t with 3Mh(h+1) is not among the preceding checks. Add: u≡−2/3, v≡−4, t≡−1 mod M; u≡v≡2, t≡1 mod 3; (u,h)=(vt,h)=1 and (u,h+1),(vt,h+1)∣4 by (2).
3. Label: "rel. PNT" is not used substantively (Chebyshev for log M≍B, Bertrand for W₁,W₂). Harmless; could read "rel. Linnik".
4. Triage: R2 is a positive construction showing a method can fire with growing prices. METHOD-CX (as in POTENTIAL/DONOR) fits better than BARRIER-SCOPED; FRONTIER §6 merge with the POTENTIAL §6 / DONOR §4 line by root cause.

## Coverage and non-covered dependencies

Covered: all of §5, §0 changes, the Overlap and lcm-scope corrections in `cf6acbcd0..ebe798c5c`. Not re-reviewed: §§1–4 proofs and `scripts/z109_anchor.py` (R1 reviewer; unchanged in this sub-range). External inputs taken as given: Linnik's theorem and the z107 POTENTIAL §4 marked-word menu (both previously accepted). No claim of ES, of ES for large primes, or of supply at arbitrary p is made or implied; nothing to escalate.
