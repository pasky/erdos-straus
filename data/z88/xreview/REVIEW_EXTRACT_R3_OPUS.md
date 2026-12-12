# Hostile cross-lab review R3 (final): `notes/z88/EXTRACT.md` §§14–15 (5318d56ac..3f2682b7b) + overall triage

Reviewer: Claude Opus. Audited `git diff 5318d56ac 3f2682b7b` (EXTRACT.md: §0, §12 V≥0 fix, new §§14–15) and
`git show 3f2682b7b:scripts/z88_extract_chain.py`. Replay on a `git archive 3f2682b7b` extract; independent checks
`/tmp/z88r3/r3.py` (sympy; no author code). Prior: R1 f7999a0af, R1b d2352dd90, R2a aaad83ff1, R2b 9cf5c2976
(merged as c1cbb963c, the hash cited in §0).

## Verdicts

| item | verdict |
|---|---|
| §12 R2b nit (`V≥0` from `h>akB`, `V=0 ⇒ Y=0`) | **fixed**, correct |
| §14 chain identities `BV=pU+L`, `(pS+1)/4=dV`, `BS=4Ud+1` | **correct** |
| §14 pre-cancellation (9): `ht=(Bl−k)(l−kA)`, `C=(pl+k)/t`; support congruences | **correct** |
| §14 CRT redistribution, `m|d ⇒` split; pressure `m>U` when `V>U²`, `(U,V)=1` | **correct**; 45 436 random cases, 0 violations |
| §14 opposite-side transfer (L=2) and L=1 companion; `L|2` remark | **correct**; 250 + 353 sweep hits, all exact |
| §14 opposite-factor ⇔ odd-letter k=2 test; U=1, U=3 criteria | **correct**; equivalence brute-checked, criteria 0 mismatches on 83 Mordell primes |
| §15 examples (CRT 19609/14401, 314329 misses + exit, 1299601, 1201) | **replayed independently** |
| §15 "none at 1201" completeness argument | **correct**; independent exhaustive search agrees (also none at 1009) |
| §15 coverage paragraph on prior reviews | **accurate** |
| §0 Result/Label/Scope, Triage NULL, STATUS delta none | **appropriate** |

**No mathematical error found; no required fixes.** Scoped acceptance warranted for §14 as PROVED (elementary incl.
reciprocity) and §15 as EVIDENCE. Nothing in the note claims or implies ES, for all p or for a family beyond explicit
congruence/divisor conditions.

## 1. §14 algebra

* `Br=pz−1` (z=B−a, `pa≡−1 (B)`); `BV=Bp−L(pz−1)=pU+L`; `pS+1=V(p+B)/L=4YV/L`; `BS=U(p+B)/L+1` ✓ (needs `L|Y`, part of
  the chain hypothesis). With `A=U/L`: `BS=A(p+B)+1`, `S−A=V/L` ✓.
* `C=4ekl−p=(pl+k)/t` from `4elt=pS+1`, `l+t=kS`; then `ht=(Bl−k)(l−kA)` ⇔ `A(p+B)+1=BS` ✓. `Bl−k≡−Bt (d)` ⇔
  `k(BS−1)=4kUd≡0` ✓; `Ll−kU≡−Lt (V)` ⇔ `kV≡0` ✓; B unit mod d (`(Y,B)=1`), L unit mod V (V odd for i>0) ✓.
* CRT (k=L=2 in the script): `Q|l`, `R|t` ⇒ `V|lt` ✓; `m|d ⇒ e=d/m`, `4elt=4dV=pS+1` ✓. Pressure: `l<U` gives
  `0<l(U−l)/V<U²/(4V)<1` (non-integral m); `l=U` ⇒ `Q|U`, `l=V` ⇒ `R|U`, both excluded by `(U,V)=1`;
  `m−U=(l−U)(V−l)/V>0` ✓. Correctly scoped as pressure on this redistribution only ("does not show `m/(m,d)` cannot be
  small").
* Opposite side: `B|pS′+1` (`=pB−(pz−1)`), `U|pS′+1` (`S′≡z (U)`), `(B,U)=(B,2z)=1` for odd B, `S′≡3 (4)` ⇒
  `BU|(pS′+1)/4`; `B+U=2S′`; `2eB,2eU,peBU` sum to `4/p` ✓. `U|pz+1 ⇔ U|rz+1` (U odd) ✓; `p+V=8eU` ✓. Works at
  `B≡1 (4)` (156 of the 250 sweep hits). Positivity of U is stated ("positive U") ✓.
* L=1 companion: `BV=pU+1`, `4eBU=B(p+V)=pS′+1` ✓ (the hypothesis `U|pz+1` is not needed for validity given `4U|p+V`;
  harmless). `L|B+U` and `L|B−U` ⇒ `L|2B` ⇒ `L|2` ✓.
* Opposite-factor ⇔ k=2: `B|pU+2 ⇔ B|pz−1`, `U|pB+2 ⇔ U|pz+1`, `B+U≡6 (8) ⇔ S′≡3 (4)` ✓, and `8eBU=p(B+U)+2` ✓.
  U=1: prime `ℓ|p+2` negative ⇔ `(−2/ℓ)=−1` ⇔ `ℓ≡5,7 (8)`; `p+2≡3 (8)` ⇒ ℓ or cofactor ≡5 ✓. U=3: negative classes
  `(−6/ℓ)=−1` are exactly {13,17,19,23} mod 24 (recomputed); products 13·7, 17·11 ≡19 and 13·11, 17·7 ≡23; cofactor of a
  23-class divisor of `3p+2≡5 (24)` is ≡19 ✓; necessity via the character `(−6/·)` and ≡3 (4) ✓.

## 2. §15 replays (independent)

* **CRT:** 19609, B=319: U=17, V=1045=5·11·19, d=2491=47·53, S=531; of the 6 oriented coprime splits only
  `(Q,R)=(55,19)/(19,55)` give m=53|d (l=1007, t=55, C=359023), triple exact ✓. 14401, B=191: U=5, V=377=13·29,
  d=1824, m=96|d (l=208, t=174) ✓ (curiosity: S=B=191 here).
* **314329, B=47** (negative): no two-term completion at Y (`d|p²Y²`, `d≡−pY (B)`); L=1 `(U,V,S)=(27,180572,180599)`,
  L=2 `(7,46815,23411)`, `d mod U≠0`, and **0 splits** on either S box by full divisor-pair enumeration ✓;
  `7|20p+1`, `S′=27`, `e=6449`, triple exact (author script) ✓.
* 1299601, B=5603 (negative, ≡3 (4)), z=2792: U=19, S′=2811, e=8579, exact; Y odd ✓ (outside §10's arc as stated).
* **1201** (361 mod 840): independent exhaustive search of all odd `B≥U` with `8eBU=p(B+U)+2` (loop over U and e
  with `(8eU−p)U≤pU+2`): empty ✓. Completeness argument (`eU≤(p+1)/4`, `(8eU−p)(8eB−p)=p²+16e`, both positive) ✓.
  Also empty at 1009 — the note's "none at 1201" is an example, not a uniqueness claim. L=1 companion at 1201 (B=155,
  z=151, U=4, V=31, e=77) exact ✓.
* Sweep over Mordell primes 1000–60000, all odd `B<400`: 250 opposite-side and 353 companion hits, every one asserted
  exact. Pressure lemma: 45 436 random `(U,V,Q)` with `V>U²`, `(U,V)=1`: always `m>U`.

## 3. Overall coverage and triage (R1–R3)

* Coverage: every PROVED section (§§2–4, 6–7, 9–12, 14) has been re-derived by hand in R1–R3 and stress-tested by
  independent code; every EVIDENCE table (§§5, 8, 10, 13, 15) replayed at the exact commit plus independently. The §15
  description of R1–R2b coverage matches the reports. Not covered anywhere: `OVERLAP.md` (quoted at 9db8749e3/e5a3d63c8),
  §1 motivation, external papers, effectivity constants.
* Triage **NULL / STATUS delta none: endorsed.** No result changes what a reader of STATUS needs; no ES claim. Candidate
  one-line FRONTIER §6 entries (METHOD-CX / BARRIER-SCOPED, orchestrator's call): (i) §4 bounded-dilation loss;
  (ii) §9 prime-q rigidity (no Type I split on a supplied row with prime q unless `a|Y`); (iii) §14 CRT redistribution
  pressure `m>U`. The U=1/U=3 criteria and the opposite-side transfer are sufficient conditions of classical Type I shape,
  not STATUS material.
* Optional (carried from R2b, now more pressing): a notation glossary — V (§12 `4aE−2B` vs §14 negative letter), d
  (§6 `(b+t)/s` vs §14 `Y/L`), L (§7 modulus, §10 reciprocal sum, §14 multiplier), M, D, C as listed in R2b. Also the R2b
  suggestion to label §13's escapes as two-term completions at Y was not taken (optional).

## 4. Not checked

`OVERLAP.md` §§10–11 at e5a3d63c8 (chain definitions taken from the note's restatement); the "Remaining hole" assessment.
