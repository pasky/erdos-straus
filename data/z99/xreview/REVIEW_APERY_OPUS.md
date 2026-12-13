# Cross-lab short audit (Claude Opus): `notes/z99/LIT_UPDATE.md` §6A and the sources count at 7432ce214

Reviewer: Claude Opus 5.5. This is an audit only of the 7432ce214 diff: §6A, the "Follow-ups" sentence and the §7 count,
plus `data/z99/lit/sources.tsv` and `scripts/z99_lit.py`. Sources were the cached files under `/tmp/eslit99` (incl. `aux/`).
No census and no master edits. At most one compute process ran at any time.

**Verdict: ACCEPT.** The deletion test is **correct as stated** (PROVED). Every numerical constant in the
p=3466849 example checks exactly, including all eleven rational upper bounds. Chronology and source summaries
match the PDFs. All **121** hashes reproduce byte-for-byte from the cache. There are only optional wording points.

## 1. The deletion test: checked line by line (no gap found)
* **Setup.** t≡3 (4) and p≡1 (4) make `(p+t)/4` and `(pt+1)/4` integers, and both are prime to t, so every divisor is a unit of
  G. Any factorization `K=∏K_i` has every divisor of K equal to a product of divisors `u_i|K_i`, and conversely, so repeated
  primes are fine. Replacing K by a divisor is harmless.
* **Single measure μ.** Under "no opposite divisors" the divisor-class set S satisfies `S∩−S=∅`, so `D=|S|` and `‖f‖²=2D`.
  On `S_i` (the classes of `K/K_i`, a subset of S, so also opposite-free, of size `D_i`), `F_i≡Σc(u)=1`, and on `−S_i` it is `≡−1`. Hence
  `‖F_i‖²≥2D_i`. `F̂_i(χ)=(Σc(u)χ(u))f̂(χ)`, f is odd so `f̂` vanishes on even χ, and Plancherel (unnormalised) gives
  `E_μ|Σcχ(u)|²≥D_i/D` with `μ(χ)=|f̂(χ)|²/(2Dφ(t))`. Σμ=1 by Plancherel for f, and atoms are `≤(2D)²/(2Dφ(t))=2D/φ(t)`. μ depends
  on neither i nor c. ✔
* **`∏D_i≥D^{s−1}`.** Take lexicographically least block tuples per class in G/{±1}. Suppose deleting coordinate i gave a
  tuple that is not least for its class in the smaller box. Then a lex-smaller substitute with coordinate i reinserted would have the same full
  class and be lex-smaller, which is a contradiction. So the projections are injective into the D_i classes. Discrete Loomis–Whitney/Shearer
  (Han: `Σ_i H(X_{−i})≥(s−1)H(X)`) finishes. This is exactly the down-set argument of Svoray Lemma 2.3 ("following observation of
  Zhai [32]"), so the attribution is accurate. ✔
* **Prime-block corollary.** `c=(½,½)` gives `|(1+χ(l))/2|²=(1+Reχ(l))/2`. Summing over i, max≥E_μ, and AM–GM with
  `∏D_i/D^s≥D^{−1}` gives `ΣD_i/D≥sD^{−1/s}`. ✔ For "forces ES", opposite u≡−v (mod t) with u,v|K gives the standard
  identity. For `K=(p+t)/4`: `4/p=1/K+1/(p(K/u)(u+v)/t)+1/(p(K/v)(u+v)/t)`. The gcd division is harmless (not even needed). ✔
* **The p=73, t=3 remark.** §3 has K=19, both divisors are ≡1 (mod 3), and the bound is trivially satisfied, so it is consistent. ✔

## 2. Example p=3466849 (recomputed in exact arithmetic)
p is prime by trial division to ⌊√p⌋=1861. p≡169 (840) and p≡1 (4). `K=(p+43)/4=866723=11²·13·19·29`. 3 has order 42 mod 43, and the logs
are `30,30,32,19,41`. The subset-sum closure has **20** residues mod 42 and **14** mod 21. Deletions give `11,11,11,10,10`, so ΣD_i/D=**53/14**. A direct
divisor check gives 24 divisors, 20 G-classes, 14 projective classes and 6 opposite pairs. With the Taylor-12-at-3.14 recipe I recomputed
each bound as an exact Fraction. The ×1000 ceilings are **identical** to the note: 2333, 3153, 2113, 3751, 2474, 3216, 2877, 1629, 3007, 216, 3001. All are <53/14.
The recipe is valid: cos is decreasing on [0,π] and 3.14<π. For x≤3.14 the terms after `x¹²/12!` decrease (`x²/(13·14)<1`), so the
degree-12 partial sum is an upper bound. The true maximum is 3.75=105/28 at j=7, against 106/28, so the bound is strict but tight.
* Optional wording: in this example the inputs of the test already show the hit. 20 full residues against 14 projective classes
  means 6 opposite pairs. The Fourier step is therefore illustrative only. The note's "does not make a cheaper verifier" points the
  right way, but a clause saying "here D≠|S| already exhibits the pairs" would prevent a reader from over-reading "detects
  a hit".

## 3. Chronology and source summaries (from the cached PDFs and the Hexagon snapshot)
| source | stamp | §6A summary |
|---|---|---|
| Svoray arXiv:2612.15621v1 | 9 Dec 2026 | Thms A–C as stated (finite E with 4≤e<m, W≤0; e=4 / ≤4 generators below c; strict α_e>1/e, α₃=√2−1). It "leaves open whether E₋, E₀" are empty. ✔ |
| Tanaka Hexagon 2612.01240v1 | created/published 11 Dec. Cites Svoray (Dec 9) as concurrent, Palomar 2026-12-11 | strict gap per fixed e≥3, finiteness per e, refutes Zhai's equality question, Lean ✔. Postdates Svoray; the note makes no priority claim ✔ |
| Javanmard–Mirrokni–Woodruff arXiv:2612.11578v1 | 7 Dec | balanced, all ρ∈[−1,1], dictator/anti-dictator for 0<\|ρ\|<1, Lean ✔. Nit: the range is `q∈[1/2,1)∪(1,9]`, via interpolation from the endpoints |
| Blackthorn Hexagon 2612.00850v1 | 7–8 Dec | Gram matrix count `exp(O_K(n²/log n))`, diagonal ≤K²n, includes Hadamard ✔ |
| Goel Hexagon 2612.00795v2 | v2 Dec 9 (snapshot record is v2) | dense unital subrings, extra zero eigenvalues allowed ✔ |
| Jaswal Hexagon 2612.00847v1 | 8 Dec | Grunwald for A₆/ℚ incl. the totally real case ✔ |
| Tschinkel–Zhang arXiv:2612.15257v1 | 9 Dec | Oda in dim 3, with toroidalization giving strong factorization over algebraically closed fields of char 0 ✔ |

All dates fall inside the stated Dec 3–13 window and before retrieval. This is consistent with §7 ("latest returned submission Dec 10").
The index carries the arXiv/Hexagon rows with the same dates. JMW (cs.IT) is not in the screened categories, which is consistent with it
being a second-pass primary check.

## 4. Count of 121 hashes
* `sources.tsv` at 7432ce214 has 121 data rows. Compared with its parent there are **13 added and 0 removed** (108→121), matching "108 in the original
  review and 13 follow-ups". There are no duplicate URLs or hashes.
* I re-ran the committed `z99_lit.sources()` on `/tmp/eslit99`, writing to a temporary BASE. The output is **byte-identical** to the committed
  `sources.tsv` (all 121 SHA-256), and the 13 new rows also match individual `sha256sum` runs.

## 5. Optional fixes
1. LIT_UPDATE §0 Review: add this file for §6A (the earlier review predates §6A).
2. The clause in §2 above about the example (D≠|S| already exhibits the pairs).
3. JMW range nit (q≠1).

No provider/auth/quota error occurred.
