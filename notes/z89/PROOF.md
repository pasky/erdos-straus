# z89 PROOF — independent pointwise tryhard (Claude Opus lane)

```
Result: Checkpoint 1. No proof of ES. A unified "core pair" encoding of (★), the Type I b=1 slice and the numerator-8 lines
        (§1), the p-free Type I covering + nonresidue-anchor lemma (§2), two attempts with exact holes (§3–4).
Label: PROVED for the elementary encodings in §§1–2 (re-encodings, ET-equivalent, not new mathematics about ES);
       Assessment for §§3–4.
Scope: Nothing here proves ES for any prime outside known classes. No relaxation/family is claimed as ES.
Review: none
Triage: NULL (checkpoint)
STATUS delta: none
```

## 1. Core-pair encoding (PROVED, elementary — **not new**: K(p) is DEDEKIND_ES Lemma 1.1's L₃(p) incl. boundary letters,
I1 is DK Cor 1.2 "Type I, a = 1", and DK Thm 4.5 shows the five slices 4|t, 4|u, 4|v, 4|tu−1, 4|tv−1 are exactly the
Jacobi-(−1) words; also = Z62_PARITYF's S_n. Credit there; my §1 adds only the numerator-8 bookkeeping below.)

For a prime p ≡ 1 (4) put **K(p) = {(x,y,m) ∈ ℕ³ : p = mxy − x − y}** ⟺ (mx−1)(my−1) = mp+1 ⟺ (for gcd(x,y)=1)
x | p+y and y | p+x, with m = (p+x+y)/(xy).

* **(★) ⟺ ∃ (x,y,m) ∈ K(p) with 4 | m** (x=u, y=B, m=4C).
* **Type I, e-slice e=m, sub-slice b=1 ⟺ ∃ (x,y,m) ∈ K(p) with m ≡ 3 (4) and my ≡ 1 (4)** (or mx ≡ 1): then δ=mx−1 divides
  N=(mp+1)/4 and δ ≡ −1 (mod e), i.e. a=δ, b=1 in the e-slice criterion (`FRONTIER` §1).
* m ≡ 1,2 (4) give nothing (mp+1 ≡ 2,3 (4)). **Numerator 8:** the same with 8 | m, resp. m ≡ 7 (8) and 8 | my−1;
  the latter needs e = m ≡ −p (8), i.e. **p ≡ 1 (8)** (at p ≡ 5 (8) I1_8 is empty by congruence).
  So on these lines "where 4 enters" is: m ≡ 4 (8) (odd C); m ≡ 3 (8); **and m ≡ 7 (8) with 4 ∥ my−1** (R1b repair:
  m ≡ 7 alone does not separate 4 from 8). gcd: at prime p, g = gcd(x,y) divides p, so g = 1; at composites (F3) the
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
(a fixed, k moving) reduces to the same core event (§1) with m = d′. [WITHDRAWN, see below]

## 4. Attempt B — descent on K(p)

K(p) is never empty: (1,y,(p+1)/y+1) for y | p+1. Moves: fix y, replace x by (p+y)/(m′y−1) for another divisor of p+y
≡ −1 (mod y); symmetric in x. Hoped-for invariant: a canonical move that always exists and changes m mod 4.
**Pressure test (algebra):** for (x,y) ∈ K(p) the natural candidate z = (p+x)/y satisfies z ≡ −1 (mod x), so (x,z) ∈ K(p)
iff x | p−1 — not automatic; no Vieta involution exists (every variable enters linearly). **Hole:** each move needs a new
divisor of a new shifted integer in a class tied to the current coordinate (B2 again); no well-founded quantity found.

## 5. Next forcing attack (planned)
Test K(p) for the 4-specific classes on F1–F4 and 8/131, 8/241 (script `scripts/z89_proof_core.py`), then attack a
*global* (all-m) sign/parity invariant on K(p): the product formula over (Jacobi symbols of) the two factors mx−1, my−1,
looking for a forced point with m ≡ 4 (8) or 3 (8) rather than a single slice.

## 6. Pressure test of §1 (CERTIFIED as stated: exhaustive x ≤ √n+2 sieve, every reported class verified by exact
`Fraction` identities on its first 5 hits; one engine, no independent replay)
Replay: `uv run --offline --no-project python scripts/z89_proof_core.py 131 241 11 17 1681 2401 7921 <F1 primes> <F3 first 4>`

| input | star4 (4∣m) | I1_4 (m≡3, my≡1 (4)) | star8 | I1_8 | screen |
|---|---|---|---|---|---|
| 11, 17, 131, 241 | ≥1 | 0/1 | **0** | **0** | F-8: 8/n fails there, both numerator-8 classes empty ✓ |
| 41², 7², 89² | 0 | 0 | 0 | 0 | T1 ✓ (all of K(n) lands in m ≡ 1,2 (4) classes or fails parity) |
| 14 (★)-zeros 409…8 813 281 (F1) | 0 | **1–12 each** | 0–8 | | F1: covered by the Type I b=1 class |
| 4 R₈-zeros at 1.0–1.05·10¹⁰ (F3) | 15–28 | 32–80 | **0** | 9–21 | F3: star8 = R₈ = 0 ✓, I1_8 > 0 |

Screen labels (R1b repair, campaign convention): **F1 odd squares, F2 numerator 8, F3 composites, F4 zeros.** In the
table above the "F1/F3" labels of checkpoint 1 mean F4 ((★)-zeros) and F2 (R₈-zeros). F3 added in R1b: on the 285
composite R-zeros ≤ 8·10⁶, I1_4 = 0 exactly at 105, 465, 801, 2641, 2929, 3705, 13041 (all inside DK §4.4's list of 22);
all hits verified. Reading (Assessment): this is DK's interior-slice evidence again, not progress on B2.
**Withdrawn (R1b):** checkpoint 1 called "(★) ∪ Type I b=1" a fixed menu that fails conditionally on H. Wrong: it ranges
over unbounded levels m, so it is not a fixed menu in B2's two-coordinate sense, and I have no proof that it fails.

## 7. Exact hole after checkpoint 1 (superseded by §8)
Every route tried (Attempts A, B; CF/K(p)/covering forms) reduces to: *some K(p)-point (an integer factorization
mp+1 = (mx−1)(my−1)) in the 4-specific class of m*. The only p-global constraint found on K(p) is quadratic (Jacobi
parity of mx−1, my−1 against p), which item 9 says cannot single out the class. Next: look for a non-quadratic global
relation on K(p) (e.g. counting K(p) with signs by m mod 8 via the theta-quotient identity, asking whether the
4-specific signed count is forced nonzero), and attack it if it survives F1–F4.

## 8. R1b — all-m signed invariant: tested, collapses; pivot

**8.1 The candidate.** S(p) := Σ_{A∈L₃(p)} (A/p) over *all* levels t (all m), or any Jacobi-weighted count on L₃(p).
ES ⟸ S(p) < |L₃(p)|, or ⟸ N₂⁻+N₃⁻ > 0 (length-2 non-residue words = the boundary certificate DK §4.2).
**8.2 Collapse (PROVED, from DK Cor 4.1).** On each length the sign is a polynomial in the letters mod 8. So every
Jacobi weighting of L₃(p) is a *fixed* signed combination of mod-8 cell counts, i.e. of the same B2 divisor counts. There
is no global term left over. For p ≡ 1 (8) I recomputed the bad (+1) cells from actual words (`/tmp`, replay in
§8.4): mod 4, (t,u,v) ∈ {(3,1,1), (1,2,3), (1,3,2), (2,1,2), (2,2,1)}; every t ≡ 0 (4) or t ≡ 7 (8) word is good.
So a counterexample to (S) is a purely 2-adic constraint on all of L₃(p): for odd t the even letter has v₂ = 1, for
t ≡ 2 (4) the odd letter is ≡ 1 (4), and t ≡ 3 (8) forces u ≡ v ≡ 1 (4). This is a "carry" condition, not a sign that
any reciprocity law can see. This is DK Thm 4.5 in 2-adic form, not new.
**8.3 Global twisted moment over all A (EVIDENCE, new to me, possibly classical).** M₁(p) := Σ_{A=1}^{p−1} (A/p)·r(p/A)
(r = HJ length) is > 0 for every prime p ≡ 1 (4) < 1500 tested. Also M₁/(h log ε)² = 4.3, 3.5, …, 2.67 (409),
2.60 (1201), 2.57 (1489) decreases slowly (24/π² ≈ 2.43?). So M₁ looks like an L(1,χ_p)²·p main term, the same species
as BM's T(p). It is dominated by words of length ≍ log p and puts no constraint on L₂ ∪ L₃ (B3). Killed as a forcing
route.
**8.4 Replay.** `python3` snippets (pure stdlib) are reproduced in `scripts/z89_proof_sign.py` (moments, length/sign table) and `scripts/z89_proof_sign_cells.py` (cells).

**Verdict R1b.** The signed all-m route gives nothing beyond DK/PARITYF. Exact remaining hole: force one length-3 word of p
into a 2-adically good cell (§8.2). Any reciprocity or character input only sees the Jacobi layer, which is already
exactly the cell partition.
**Next forcing attack (R2 proposal):** the 2-adic carry itself. For p ≡ 1 (8), t ≡ 3 (8) words have
(tu−1)(tv−1) = tp+1 with both factors ≡ 2 (4). Ask whether the *2-power part* of tp+1 across the AP t ≡ 3 (8),
together with the odd-part words at t' = 2t, 4t (the refinement/contraction maps of Z68 restricted to powers of 2), gives
a forced transfer from a bad cell to a good cell. Kill test: find p ≤ 10⁷ where the transfer graph has a bad-only
connected component containing all of L₃(p).

## 9. R2a — exact share-letter transfers from supplied seeds: refuted at 322030801

**Repair to §1.** "m ≡ 1,2 (4) give nothing" was true only for the star/I1 classes. Length-3 words with middle letter
t = 2 can be good through DK's 4|u / 4|v Type II slices (cell (2,0,3)). The R2a code includes m ≥ 2.

**9.1 Graph (exact definitions; `scripts/z89_proof_transfer.py`).** Vertices: all (t,u,v) = (m,x,y), m ≥ 2, x,y ≥ 1,
p = mxy − x − y (length-3 words plus the boundary letter 1). Edges: two words share an outer letter value L, so that
p+L = o(mL−1) = o′(m′L−1) refactors one integer, or share the middle letter, so that mp+1 refactors. *Good* means
the code produced an explicit ES identity (4|t, 4|tu−1, 4|tv−1, 4|u, 4|v; formulas from DK Cor 1.2 / Thm 4.5) **and
checked it in exact rationals**. The supplied seeds are the words with x = 1, i.e. divisors of p+1. These are the only
words available for every p without factoring a further shifted integer.

**9.2 Sign-flip lemma (PROVED, elementary; the code checks it on the first 20×20 pairs of every fibre: 0
violations).** On an outer-letter edge with shared letter L and other letters o, o′ ≥ 2, p ∤ oo′:
(A′/p) = (A/p)·(oo′/p). *Proof:* A* = (p+L)/o and A*′ = (p+L)/o′, so A*A*′ = o o′(A*′/o)², and (A/p) = (A*/p). ∎
**Consequence (exact).** A component in which every outer letter is a quadratic residue mod p keeps the sign of its
seeds. Residue seeds then reach only bad (+1) words. At p ≡ 1 (8), the letters ±2^j and every prime < q
(the least nonresidue) are residues. So **no purely 2-adic or q-smooth transfer can exit the bad class.** The 2-adic
carry of §8.2 cannot be paid 2-adically; an exit needs a letter with a nonresidue prime factor ≥ q. (Same-middle-letter
edges flip by ((mx−1)(mx′−1)/p), a product of two divisors of mp+1; same conclusion with "divisor" in place of "letter".)

**9.3 Exact computation (CERTIFIED as stated: complete enumeration of length-3 words, x ≤ √p+2; single engine).**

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

(also 409, 2521, 76441, 4681609: closures reach good words.) **At 322030801 the seed closure is exactly six words,**
(t,u,v) = (p+2,1,1), (3,1,161015401), ((p+1)/2,1,2), (2,1,p+1), (2,2,107343601), (53671801,2,3). Every letter is a
residue (p+1 = 2·161015401, the second factor prime ≡ 1 (4)), all six are bad, and the fibres over letters 1, 2, 3 and
the large letters contain no further words. The 45 good words sit in components that the seeds cannot reach. **So any
proof by connectivity of this exact transfer graph from the p+1 seeds is refuted at 322030801** (exact). This agrees
with z86 ESCAPE's 2-power-label trap at the same prime and gives the reason. Theoretical reading (Assessment, not a
theorem): such closures are trap-point phenomena whenever p+1, p+2, p+3, … have few factors in residue classes.
Whether they occur infinitely often, or conditionally on H, is not claimed.

**9.4 Status.** The 2-adic/transfer route has no traction. Forced exit requires a nonresidue letter, i.e. the
CT/B2 input again. Pivot (R2b): a global attack on full ES rather than a parity statistic.

## 10. R2b pivot (started; Assessment + sketch, nothing claimed proved)

**Full ES as a p-free open covering (PROVED, elementary; §2 plus its Type II twin).** Type II ⟺ ∃ coprime a,b and
e | a+b with p ≡ −e (mod 4ab) (from p+e = 4abk). Type I ⟺ ∃ a,k and d | 4a²k+1 with p ≡ −d (mod 4ak). So for
primes, **ES(p) ⟺ p ∈ V := U_I ∪ U_II**, a union of residue classes whose data do not depend on p, i.e. an open subset
of Ẑ. T1 says the odd squares lie outside V; the sign lemma says each class lies in a nonresidue half for one character.
**Profinite non-coverage (SKETCH, to be proved or killed next).** Take x ∈ Ẑ with x ≡ 1 at every prime other than ℓ₀
and x a nonresidue at ℓ₀. Then V-classes can contain x only if ℓ₀ ∣ k (Type I) or ℓ₀ ∣ ab (Type II). The sign lemma
shows this, and the remaining equations become twisted (★)/Type II equations for N = ℓ₀^j with targets mod ℓ₀^{i}.
A measure count (Σ_classes ℓ₀^{−level} against the coset measure 1/ℓ₀, with the polylog solution counts) suggests that
some such x avoids V for large ℓ₀. If proved, this gives an *unconditional* replacement for the H-conditional trap-point
statement: for every M, infinitely many primes (Dirichlet) that are nonresidues mod ℓ₀ avoid every ES class of
modulus dividing M. Hence **every proof of ES must use classes of modulus not dividing any fixed M**, ultimately
archimedean ones (modulus > p turns "p ≡ −e (4ab)" into the exact equation 4ab − p = e | a+b).
**Next (R2b proper):** (i) prove or refute the sketch with an explicit ℓ₀ (counting bound for the twisted equations at
N = ℓ₀^j); (ii) if it holds, attack the archimedean side directly: for moduli n = 4ab ∈ (p, p + a+b], the condition is
a short-interval statement about the hyperbola ab ≈ p/4 near p. This is the only place where the integer p, not its
profinite image, enters.
