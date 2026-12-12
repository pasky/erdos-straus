# z89 PROOF — independent pointwise tryhard (Claude Opus lane)

```
Result: Final for R1–R3. No proof of ES. Exact METHOD-CX: share-letter transfer closure from p+1 seeds is bad-only at
        322030801 (§9), explained by an elementary sign-flip lemma; I/II feedback identities and a forced-factor
        routing lemma (§11) with an e₀-slice failure census. §§1–2, 10 are credited re-encodings (DK, PARITYF, ET).
Label: PROVED (elementary) for §§1–2, 9.2, 10, 11.1–11.3; CERTIFIED as stated (lane engine, independent Astra replays per reports) for §§6, 9.3, 11.4;
       Assessment for §§3–4, 8, 12.
Scope: Nothing here proves ES for any prime outside known classes. No relaxation/family is claimed as ES.
Review: Astra hostile R1 `data/z89/xreview/REVIEW_PROOF_ASTRA.md` (13c11caa0, fixes §0.1); Astra hostile R2
        `data/z89/xreview/REVIEW_PROOF_R2_ASTRA.md` (31f0eb253, fixes §0.2); R3 `data/z89/xreview/REVIEW_PROOF_FINAL_ASTRA.md` (f42267fd4, fixes applied incl. §12)
Triage: METHOD-CX (sign-flip lemma + 322030801 closure) / NULL otherwise
STATUS delta: none (FRONTIER §6 one-liner proposed in §12)
```

## 0.1 Astra R1 review fixes (applied; `data/z89/xreview/REVIEW_PROOF_ASTRA.md` at 13c11caa0)
* **Numerator 8, Type I b=1** needs m ≡ −p (8) and my ≡ 1 (8) (up to reversal), not "m ≡ 7" in general: at **p = 5**,
  (x,y,m) = (1,3,3) gives 8/5 = 1/10 + 1 + 1/2. The script's I1_8 is the full slice only at p ≡ 1 (8); the 4-vs-8
  comparison is restricted to p ≡ 1 (8). At 11 and 131 (≡ 3 mod 4), I1_4 = 0 counts only the scripted subclass; e = 1
  already works there.
* **Domain.** K(p) is `Z62_PARITYF` Thm 2.1's set; it equals DK's L₃ only when all three letters are ≥ 2. m = 1
  ((x−1)(y−1) = p+1) belongs to K. m = 1, 2 miss the two §1 tests but not necessarily all five slices (p = 17, (3,4,2)).
  CF at m = 2: replace 1,0,1 by 2 in the regular CF, and fold a terminal 1 (DK §2 repair).
* **Not 4-only:** these lines need not supply a strictly 4-specific hit. At p = 409 the only I1_4 point up to swap is
  (4,7,15), which is also I1_8, and star4 is empty. The §6 reading "the 4-specific classes carry everything" is withdrawn.
* **Explicit p = 73:** (t,u,v) = (3,2,15) is a word of 73 with tu−1 = 5, tv−1 = 44. At t ≡ 3 (8) the factors are not
  both ≡ 2 (4) in general, only on bad words.
* The screen table in §6 is corrected in place (squares 49 vs 2401; column shift for the (★)-zero row; the F2 range).

## 0.2 Astra R2 review fixes (applied; `data/z89/xreview/REVIEW_PROOF_R2_ASTRA.md` at 31f0eb253)
* §9.3 seed corrected to (161015402,1,2); "up to outer reversal, m ≥ 2, boundary"; slot types preserved; the claim to
  explain z86 ESCAPE's trap deleted; other free seeds noted ((2,2,(p+2)/3)); compare z80 ES_JUGULAR §3.
* §9.2 credited to z83 ES_JUGULAR §5 (covers both edge types); scope "prime factors strictly below q"; 2-adic selection
  rules not excluded; the script skips letters 1.
* §11.1(b,c) restricted to odd ℓ ≠ p / odd g (counterexamples p = 1201 with e = e′ = 11, and g = 8, e = 7).
* §11.3 routing lemma restricted to later Type II indices; the unrestricted conclusion withdrawn (counterexamples
  2,172,241 and 1,341,481).
* §8 "any reciprocity" claims and the matching R1b verdict removed; §1 "m ≡ 1,2 give nothing" aligned with §0.1.

## 1. Core-pair encoding (PROVED, elementary — **not new**: K(p) is Z62_PARITYF Thm 2.1's set (= DK's L₃(p) when all letters ≥ 2),
I1 is DK Cor 1.2 "Type I, a = 1", and DK Thm 4.5 shows the five slices 4|t, 4|u, 4|v, 4|tu−1, 4|tv−1 are exactly the
Jacobi-(−1) words; also = Z62_PARITYF's S_n. Credit there; my §1 adds only the numerator-8 bookkeeping below.)

For a prime p ≡ 1 (4) put **K(p) = {(x,y,m) ∈ ℕ³ : p = mxy − x − y}** ⟺ (mx−1)(my−1) = mp+1 ⟺ (for gcd(x,y)=1)
x | p+y and y | p+x, with m = (p+x+y)/(xy).

* **(★) ⟺ ∃ (x,y,m) ∈ K(p) with 4 | m** (x=u, y=B, m=4C).
* **Type I, e-slice e=m, sub-slice b=1 ⟺ ∃ (x,y,m) ∈ K(p) with m ≡ 3 (4) and my ≡ 1 (4)** (or mx ≡ 1): then δ=mx−1 divides
  N=(mp+1)/4 and δ ≡ −1 (mod e), i.e. a=δ, b=1 in the e-slice criterion (`FRONTIER` §1).
* m ≡ 1,2 (4) give nothing **for the two scripted tests** (mp+1 ≡ 2,3 (4)); other DK slices (4|u, 4|v) can still fire
  there (§0.1: p = 17, (3,4,2)). **Numerator 8:** the same with 8 | m, resp. m ≡ 7 (8) and 8 | my−1;
  the latter needs e = m ≡ −p (8), i.e. **p ≡ 1 (8)** (at p ≡ 5 (8) the scripted m ≡ 7 I1_8 subclass is empty by congruence).
  So on these lines "where 4 enters" is: m ≡ 4 (8) (odd C); m ≡ 3 (8); **and m ≡ 7 (8) with 4 ∥ my−1** (R1b repair:
  m ≡ 7 alone does not separate 4 from 8). gcd: at prime p, g = gcd(x,y) divides p; g = p is impossible (x = pr, y = ps gives mprs = 1+r+s ≤ 3rs), so g = 1. The two-divisibility converse (x | p+y, y | p+x ⇒ point) needs gcd(x,y) = 1; at composites (F3) the
  decider does not impose coprimality, correctness is by the exact-fraction check.
* CF form: with x,m,y ≥ 2 this is p/A = [[x,m,y]] (negative CF), A = my−1, i.e. regular CF p/A = [x−1,1,m−2,1,y−1].

## 2. Type I is a p-free covering (PROVED, elementary; ET-equivalent)

Type I e-slice: pe+1 = 4abk with e | a+b. Since 4ak(a+b) = 4a²k + pe + 1, this is equivalent to

  **ES_I(p) ⟺ ∃ a,k ≥ 1, ∃ d | 4a²k+1 with p ≡ −d (mod 4ak)**  (b := (pe+1)/(4ak), e := (4a²k+1)/d; no size condition).

So Type I solvability of p depends only on p modulo the moduli 4ak; the integers 4a²k+1 do not involve p.
**Sign lemma.** Every prime ℓ | 4a²k+1 has (−k/ℓ)=1, so the odd character χ = (−k/·) mod 4k is +1 on every d, hence
χ(−d) = −1: **a Type I hit with parameter k forces (k/p) = −1** (p ≡ 1 (4)). This is T1 and Lemma CT in covering form:
squares mod 4k are never covered. Numerator 8: U₈ = the even-k sub-union of U₄ (since 8ak = 4a(2k), 8a²k+1 = 4a²(2k)+1).
Hard primes (𝔐) have least nonresidue q ≥ 11, so every Type I hit at a hard prime uses k with a nonresidue factor ≥ 11.

## 3. Attempt A — nonresidue-anchored Type I through Q(√−k)

Fix k with (k/p) = −1 (e.g. k = q). Need a and an ideal 𝔡 | β_a := 1+2a√−k in Z[√−k] with N𝔡 ≡ −p (mod 4ak).
* mod 4k: a fixed-modulus, genus-compatible condition (−p ∈ ker χ_{−4k} holds automatically) — Chebotarev/GRH-friendly.
* mod a: N𝔡 ≡ −p (mod a), where a is also the parameter of β_a. Since β_a ≡ 1 (mod a), N𝔡·N𝔡' ≡ 1 (mod a).
**Hole (exact):** the mod-a condition is a ray-class condition on a divisor of the *specific* element β_a whose ray modulus
is a itself — B2 with the tie moved from p to a. Choosing a | p±1 makes the target ±1 mod a but the trivial divisors
(1, β_a) then violate the mod-4k condition; nothing forces a nontrivial divisor of β_a into the class. Linear-in-k variant
(a fixed, k moving) reduces to the same core event (§1) with m = d′. **Withdrawn** (Astra R1): p = 13, a = 2, b = 9, k = 2, d = 3, e = 11 is a Type I
solution whose N = 36 has no divisor ≡ −1 (mod 11). Also the mod-a and mod-4k tests give only their lcm, so keep the full
modulus 4ak unless coprime.

## 4. Attempt B — descent on K(p)

K(p) is never empty: (1,y,(p+1)/y+1) for y | p+1. Moves: fix y, replace x by (p+y)/(m′y−1) for another divisor of p+y
≡ −1 (mod y); symmetric in x. Hoped-for invariant: a canonical move that always exists and changes m mod 4.
**Pressure test (algebra):** for (x,y) ∈ K(p) the natural candidate z = (p+x)/y satisfies z ≡ −1 (mod x), so (x,z) ∈ K(p)
iff x | p−1 — not automatic; no Vieta involution exists (every variable enters linearly). **Hole:** each move needs a new
divisor of a new shifted integer in a class tied to the current coordinate (B2 again); no well-founded quantity found.

## 6. Pressure test of §1 (CERTIFIED as stated: exhaustive x ≤ √n+2 sieve, every reported class verified by exact
`Fraction` identities on its first 5 hits; one engine, no independent replay)
Replay: `uv run --offline --no-project python scripts/z89_proof_core.py 131 241 11 17 1681 2401 7921 <F1 primes> <F3 first 4>`

| input | star4 (4∣m) | I1_4 (m≡3, my≡1 (4)) | star8 | I1_8 | screen |
|---|---|---|---|---|---|
| 11, 17, 131, 241 | ≥1 | 0/1 | **0** | **0** | F-8: 8/n fails there, both numerator-8 classes empty ✓ |
| 41², 49² (=2401; the command's input, also 7²=49 passes), 89² | 0 | 0 | 0 | 0 | odd squares: both scripted classes empty ✓ |
| 14 (★)-zeros 409…8 813 281 | 0 | **1–12 each** | 0 | 0–8 | covered by the Type I b=1 class |
| first 4 R₈-zeros of `r8_zeros_1e10.txt` (10 156 800 001 … 10 529 331 121) | 15–28 | 32–80 | **0** | 9–21 | star8 = R₈ = 0 ✓, I1_8 > 0 |

Screen labels (R1b repair, campaign convention): **F1 odd squares, F2 numerator 8, F3 composites, F4 zeros.** In the
table above the "F1/F3" labels of checkpoint 1 mean F4 ((★)-zeros) and F2 (R₈-zeros). F3 added in R1b: on the 285
composite R-zeros ≤ 8·10⁶, I1_4 = 0 exactly at 105, 465, 801, 2641, 2929, 3705, 13041 (all inside DK §4.4's list of 22);
all hits verified. Reading (Assessment): this is DK's interior-slice evidence again, not progress on B2.
**Withdrawn (R1b):** checkpoint 1 called "(★) ∪ Type I b=1" a fixed menu that fails conditionally on H. Wrong: it ranges
over unbounded levels m, so it is not a fixed menu in B2's two-coordinate sense, and I have no proof that it fails.

## 8. R1b — all-m signed invariant: tested, collapses; pivot

**8.1 The candidate.** S(p) := Σ_{A∈L₃(p)} (A/p) over *all* levels t (all m), or any Jacobi-weighted count on L₃(p).
ES ⟸ S(p) < |L₃(p)|, or ⟸ N₂⁻+N₃⁻ > 0 (length-2 non-residue words = the boundary certificate DK §4.2).
**8.2 Collapse (PROVED, from DK Cor 4.1).** On each length the sign is a polynomial in the letters mod 8. So every
Jacobi weighting of L₃(p) (weights depending only on (A/p)) is a *fixed* signed combination of mod-8 cell counts, i.e.
of the same B2 divisor counts. For p ≡ 1 (8) I recomputed the bad (+1) cells from actual words (`/tmp`, replay in
§8.4): mod 4, (t,u,v) ∈ {(3,1,1), (1,2,3), (1,3,2), (2,1,2), (2,2,1)}; every t ≡ 0 (4) or t ≡ 7 (8) word is good.
So a counterexample to (S) (with L₃(p) ≠ ∅, `HJ_DEEP.md` §3) is a purely 2-adic constraint on all of L₃(p): for bad t ≡ 1 (4) the even letter has v₂ = 1, for
t ≡ 2 (4) the odd letter is ≡ 1 (4), and t ≡ 3 (8) forces u ≡ v ≡ 1 (4). This is DK Thm 4.5 in 2-adic form; the five bad cells and the signed sum are already DK §§8.1, 8.4 (cite
there), not new. The collapse applies to weights depending only on (A/p); it does not exclude other identities or
other reciprocity arguments.
**8.3 Global twisted moment over all A (EVIDENCE, new to me, possibly classical).** M₁(p) := Σ_{A=1}^{p−1} (A/p)·r(p/A)
(r = HJ length) is > 0 for every prime p ≡ 1 (4) < 1500 tested. Also M₁/(h log ε)² = 4.3, 3.5, …, 2.67 (409),
2.60 (1201), 2.57 (1489) decreases slowly (24/π² ≈ 2.43?). So M₁ looks like an L(1,χ_p)²·p main term, the same species
as BM's T(p). I found no short-length consequence of it (the earlier "dominated by words of length ≍ log p" was not proved);
the ratios trend down on selected examples but not monotonically (37 → 53). Dropped as a forcing route.
**8.4 Replay.** `python3` snippets (pure stdlib) are reproduced in `scripts/z89_proof_sign.py` (moments, length/sign table) and `scripts/z89_proof_sign_cells.py` (cells).

**Verdict R1b.** The signed all-m route with weights depending only on (A/p) gives nothing beyond DK/PARITYF. Exact
remaining hole: force one length-3 word of p into a 2-adically good cell (§8.2). (Other identities and other reciprocity
arguments are not excluded; R2 review.)

## 9. R2a — exact share-letter transfers from supplied seeds: refuted at 322030801

**Repair to §1.** "m ≡ 1,2 (4) give nothing" was true only for the star/I1 classes. Length-3 words with middle letter
t = 2 can be good through DK's 4|u / 4|v Type II slices (cell (2,0,3)). The R2a code includes m ≥ 2.

**9.1 Graph (exact definitions; `scripts/z89_proof_transfer.py`).** Vertices: all (t,u,v) = (m,x,y), m ≥ 2, x,y ≥ 1,
p = mxy − x − y (length-3 words plus the boundary letter 1). Edges: two words share an outer letter value L, so that
p+L = o(mL−1) = o′(m′L−1) refactors one integer, or share the middle letter, so that mp+1 refactors. *Good* means
the code produced an explicit ES identity (4|t, 4|tu−1, 4|tv−1, 4|u, 4|v; formulas from DK Cor 1.2 / Thm 4.5) **and
checked it in exact rationals**. The supplied seeds are the words with x = 1, i.e. divisors of p+1. These are a particular choice, not all automatic seeds.

**9.2 Sign-flip lemma (PROVED, elementary; prior art `notes/z83/ES_JUGULAR.md` §5: (tu−1)v ≡ u (mod p) gives the word
sign (uv/p) directly, also on the boundary, which handles both edge types; the code checks only outer-letter pairs, first
20×20 per fibre, skipping L = 1 and other letters 1: 0 violations).** On an outer-letter edge with shared letter L and other letters o, o′ ≥ 2, p ∤ oo′:
(A′/p) = (A/p)·(oo′/p). *Proof:* A* = (p+L)/o and A*′ = (p+L)/o′, so A*A*′ = o o′(A*′/o)², and (A/p) = (A*/p). ∎
**Consequence (exact, scoped).** A component in which every outer letter is a quadratic residue mod p keeps the sign
of its seeds; residue seeds then reach only bad (+1) words. At p ≡ 1 (8), ±2^j and every prime factor **strictly below
q** (the least nonresidue) are residues. So transfers whose swapped letters (resp. divisors) have all prime factors in
{2} ∪ {primes < q} cannot exit the bad class; an exit needs a swapped letter with a nonresidue prime factor ≥ q. This
excludes only transfers keeping the relevant factors of positive character; a 2-adic *selection* rule (choosing which
word to move to by 2-adic data) need not preserve sign and is not excluded. (Same-middle-letter
edges flip by ((mx−1)(mx′−1)/p), a product of two divisors of mp+1; same conclusion with "divisor" in place of "letter".)

**9.3 Exact computation (CERTIFIED as stated: complete enumeration of length-3 words, x ≤ √p+2; independent Astra replay, including the three m=1 extensions).**

| p | p mod 840 | q | words | good | seeds | good seeds | reached | good reached | good unreached |
|---|---|---|---|---|---|---|---|---|---|
| 3361 | 1 | 11 | 21 | 4 | 6 | 0 | 21 | 4 | 0 |
| 21841 | 1 | 11 | 18 | 5 | 8 | 4 | 18 | 5 | 0 |
| 229849 | 529 | 23 | 43 | 11 | 12 | 0 | 33 | 4 | 7 |
| 3354649 | 529 | 17 | 76 | 19 | 36 | 0 | 64 | 10 | 9 |
| 8813281 | 1 | 17 | 60 | 23 | 8 | 0 | 37 | 9 | 14 |
| **322030801** | 1 | 17 | 67 | 45 | 4 | 0 | **6** | **0** | **45** |
| 13784401 | 1 | 13 | 62 | 44 | 4 | 0 | 17 | 6 | 38 |
| 27720001 | 1 | 17 | 66 | 45 | 4 | 0 | 24 | 8 | 37 |

(also 409, 2521, 76441, 4681609: closures reach good words.) **At 322030801 the seed closure (middle letter ≥ 2) is exactly six words,**
(t,u,v) = (p+2,1,1), (3,1,161015401), (161015402,1,2) [middle (p+1)/2+1; R2 fix], (2,1,p+1), (2,2,107343601),
(53671801,2,3), up to outer reversal, m ≥ 2, boundary included. Edges preserve slot type (outer↔outer, middle↔middle). Every letter is a
residue (p+1 = 2·161015401, the second factor prime ≡ 1 (4)), all six are bad, and the fibres over letters 1, 2, 3 and
the large letters contain no further words. The 45 good words sit in components that the seeds cannot reach. **R3 re-check including middle letter m = 1**
(`scripts/z89_proof_transfer.py --m1`; Astra: m = 1 belongs to K and can be good via the 4|u, 4|v formulas): the closure
grows to 8 words, still 0 good, 45 good unreached (13784401: 19 reached, 6 good; 3361: all 24 reached). **So any
proof by connectivity of this exact transfer graph from the p+1 seeds is refuted at 322030801** (exact). (z86 ESCAPE's
401-vertex 2-power-label trap at the same prime is a different graph; this computation does **not** explain it. Compare
also `notes/z80/ES_JUGULAR.md` §3, a different interior isolation.) The p+1 words are not the only seeds available without
factoring: e.g. (2,2,(p+2)/3) is automatic throughout 𝔐 (here (2,2,107343601), reached). Scope of the m = 1 re-check:
only 322030801, 13784401 and 3361 were rerun with `--m1`; the other table rows are m ≥ 2. Theoretical reading (Assessment, not a
theorem): such closures are trap-point phenomena whenever p+1, p+2, p+3, … have few factors in residue classes.
Whether they occur infinitely often, or conditionally on H, is not claimed.

**9.4 Status.** The 2-adic/transfer route has no traction. Forced exit requires a nonresidue letter, i.e. the
CT/B2 input again.

## 10. Full ES as a p-free covering (elementary; sketch withdrawn)

**Full ES as a p-free open covering (PROVED, elementary; §2 plus its Type II twin).** Type II ⟺ ∃ coprime a,b and
e | a+b with p ≡ −e (mod 4ab) (from p+e = 4abk). Type I ⟺ ∃ a,k and d | 4a²k+1 with p ≡ −d (mod 4ak). So for
primes, **ES(p) ⟺ p ∈ V := U_I ∪ U_II**, a union of residue classes whose data do not depend on p, i.e. an open subset
of Ẑ. T1 says the odd squares lie outside V; the sign lemma says each class lies in a nonresidue half for one character.
**Profinite sketch withdrawn (R2b).** Positive measure of sterile points is already proved on the r-generic line at
every prime r ≥ 83 and r = 73 (STATUS §1D; `notes/z80/R17_WALK.md`, `R17_CRUSH.md`, `Z67_ELL0.md`), so the ℓ₀ sketch
duplicates prior art. Also "classes whose modulus divides no fixed M" does **not** imply modulus > p. The earlier
"ultimately archimedean / modulus > p" reading is withdrawn.

## 11. R2b — simultaneous Type I/II feedback at a putative counterexample

Notation: e ≡ 3 (4), N_e = (p+e)/4 (Type II integer), M_e = (pe+1)/4 (Type I integer). The e-slice fires iff
−1 ∈ {a/b mod e : ab | N, gcd(a,b) = 1} for N = N_e resp. M_e (FRONTIER §1). p ≡ 1 (8) hard throughout.

**11.1 Exact feedback identities (PROVED, elementary).**
(a) e·N_e − M_e = (e²−1)/4, so gcd(N_e, M_e) divides (e²−1)/4.
(b) An **odd** prime ℓ ≠ p divides both N_e and M_{e′} iff ℓ | p+e and ee′ ≡ 1 (mod ℓ). Every odd prime ℓ ≠ p of a Type
II integer therefore reappears in the Type I integers along the progression e′ ≡ e^{−1} (mod ℓ), and vice versa. At ℓ = 2
require 8 | p+e and 8 | pe′+1 instead (R2 counterexample: p = 1201, e = e′ = 11 satisfy both congruences mod 2 but
N = 303, M = 3303 are odd). ℓ = p is excluded (e = 3p gives N = p, never a factor of M).
(c) For **odd** g with g | p−1 and e ≡ −1 (mod g), or g | p+1 and e ≡ 1 (mod g), g divides both N_e and M_e; for general g
impose the input congruences mod 4g. Otherwise only g/gcd(g,4) is guaranteed (R2 counterexample: g = 8, e = 7, p = 1201
gives N = 302, M = 2102). So the odd part of p²−1 feeds every slice in fixed progressions.
(d) M_e ≡ 1/4 (mod e) is always a square mod e. So for prime e ≡ 3 (4), M_e has an even number (with multiplicity) of
prime factors that are nonresidues mod e, equivalently mod p by reciprocity ((ℓ/e) = (−e/ℓ) = (p/ℓ) = (ℓ/p) for odd ℓ | M_e;
at ℓ = 2 use e ≡ 7 (8)). Also N_e ≡ p/4 (mod e).

**11.2 Fresh-nonresidue principle (PROVED, given DK §4.2).** At a hard prime with no ES solution, every "free" datum is
a quadratic residue mod p:
* primes < q;
* prime factors of p−1;
* prime factors of (p+1)/2 — otherwise the DK boundary certificate fires.
By the sign-flip lemma (§9.2) and Lemma CT, no *multiplicative* combination of these can produce a hit (additive
constructions from residue data are not excluded; R2 review). A hit must use a nonresidue
prime from a *fresh* factorization. The only unconditional forced supply I find is §11.1(d)'s twin for Type II: **if
(p/e) = −1 for a prime e ≡ 3 (4), then N_e has an odd number (≥ 1) of nonresidue prime factors** ((N_e/p) = (e/p) =
(p/e)). Such e exist for each prime p here by CRT and Dirichlet (take e ≡ 3 mod 4 in a nonsquare class mod p). Let e₀ be the least one.

**11.3 Attack: route the forced factor ℓ | N_{e₀} into a firing slice.**
* *Lemma (PROVED, scoped to **later** Type II indices).* Along its own Type II progression e_j = e₀ + 4ℓj, j ≥ 1, the factor ℓ is never ≡ −1 (mod e_j) by
  itself. *Proof:* 4ℓj ≡ −e₀ (mod e_j), so ℓ ≡ −1 would give e_j | 4j − e₀. Here 0 < |4j−e₀| < e_j, since 4j ≠ e₀ for
  e₀ odd. ∎
* Along the Type I progression e′ ≡ e₀^{−1} (mod ℓ) (§11.1b, ℓ odd), ℓ ≡ −1 (mod e′) needs e′ | ℓ+1, i.e. one test on
  the least representative (valid: odd e′ | ℓ+1 forces e′ < ℓ).
* **Withdrawn (R2 review):** "the forced nonresidue can fire alone only in the e₀-slice or one Type I slice". The lemma
  says nothing about **earlier** Type II indices e₀ − 4ℓj. Counterexample: at hard prime **2,172,241**, e₀ = 59, the
  nonresidue ℓ = 13 divides N₅₉ = 3·5²·13·557 and fires alone at e = 7 = 59 − 4·13 (N₇ = 2·13·20887, 13 ≡ −1 mod 7).
  Type I rescue is also possible on §11.4 failures: at **1,341,481**, e₀ = 67, N₆₇ = 13·25799 fails, but 13 fires in
  M₇ = 8·13·22573. Correct statement: the forced factor fires alone only at e₀, at an earlier index e₀ − 4ℓj, or at the
  single Type I test; elsewhere it needs a cofactor in a prescribed class.

**11.4 Pressure test of the e₀-slice (CERTIFIED as stated; `scripts/z89_proof_e0.py 840 2000000`, exact ratio-set
test, independently reproduced by Astra).** Among the 4519 𝔐-primes below 2·10⁶, the e₀ Type II slice fires at 3660 and **fails at 859**.
The first failures are (p, e₀) = (1201,11), (2521,11), (2689,19), (3361,11), (3529,19), (5569,19), …
So the forced nonresidue ℓ sits in N_{e₀} but is not usable there in about 19% of hard primes. **Killed as a forcing step
for the e₀-slice alone**: parity forces existence of ℓ but not its class mod e₀. Rescue at earlier indices or in Type I
is not excluded (both R2 counterexamples above); the census does not measure it.

**Verdict R2b.** I/II feedback is exact but it transports only residue data (p²−1, small primes) or one forced
nonresidue whose class is not fixed: for forced odd ℓ one has (ℓ/e₀) = (−e₀/ℓ) = (p/ℓ) = (ℓ/p) = −1, not necessarily ℓ ≡ −1 mod e₀. No new forcing step. (A two-forced-nonresidue CRT meeting test was proposed and is not pursued: it is again one
exact divisibility event per pair, with no forced lift; it would need **distinct** ℓ's, since a repeated ℓ needs a lift
mod 4ℓ².)


## 12. R3 — search for a different global mechanism: none found (Assessment, with exact kills)

No proof of a forced simultaneous lift for any pair; per steering I did not run further CRT checks. Candidate global
mechanisms considered this round and what remains missing:
* **Twisted length polynomial** P_p(z) = Σ_A (A/p) z^{r(p/A)} (P_p(1) = 0, P_p′(1) = M₁ of §8.3). ES ⟸ the z²+z³
  coefficients are not those of a pure-residue configuration. **Correction (R3 review):** the degree is p−1, not logarithmic: HJ remainders strictly decrease so r≤A, with equality at A=p−1 (all 2s). One exact evaluation at 2p+1 would recover all coefficients by balanced digits since each has absolute value ≤p−1. I found no efficient evaluation or forcing law.
* **Pigeonhole / Thue for Type I** (4abk ≡ 1 (p), e = (4abk−1)/p | a+b). Exact: e < 4abk/p, so boxes with abk ≤ p
  (Thue/Minkowski scale) reach only e = 3. A general slice needs abk ≈ ep/4. I found no lattice argument forcing e | a+b there.
* **Numerator lift** 4/p = 4m/(pm) with a word of pm having middle letter 4m. Exact: pm = 4muv−u−v ⟺ p = 4uv−(u+v)/m,
  which is Type II with k = 1 again (re-encoding, killed).
* **Reduced forms / Heegner points of disc −4p** (A ≡ −1 mod B for some form [A,B,C], 4 | B): this is the tie again,
  and I found no bounded-multiplicity detector connecting the power-size count to the sparse hits (compare FRONTIER §3 B3).
* **Minimal-counterexample descent across primes:** I found no map from p ∉ V (§10) to a smaller prime outside V. Large moduli alone do not rule one out.

**Lane verdict (Assessment).** ES remains open. Durable outputs:
* the exact share-letter transfer graph, with the sign-flip lemma (§9.2) and the seed-closure refutation at 322030801 (§9.3);
* the I/II feedback identities (odd ℓ, odd g; §11.1), the multiplicative fresh-nonresidue principle and the later-index
  routing lemma (§11.3, scoped), with the e₀-slice failure census (859/4519; rescue elsewhere not measured).

Everything else is re-encoding of DK/PARITYF/ET with credited sources. No STATUS delta proposed. FRONTIER §6 candidate (one
line, merge with z86 ESCAPE): "transfers swapping only letters with prime factors in {2} ∪ {primes < q} cannot exit the residue
class (sign-flip lemma, cf. z83 ES_JUGULAR §5); exact bad-only p+1-seed closure at 322030801 (8 words incl. m = 1)".
