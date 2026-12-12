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

## 1. Core-pair encoding (PROVED, elementary)

For a prime p ≡ 1 (4) put **K(p) = {(x,y,m) ∈ ℕ³ : p = mxy − x − y}** ⟺ (mx−1)(my−1) = mp+1 ⟺ (for gcd(x,y)=1)
x | p+y and y | p+x, with m = (p+x+y)/(xy).

* **(★) ⟺ ∃ (x,y,m) ∈ K(p) with 4 | m** (x=u, y=B, m=4C).
* **Type I, e-slice e=m, sub-slice b=1 ⟺ ∃ (x,y,m) ∈ K(p) with m ≡ 3 (4) and my ≡ 1 (4)** (or mx ≡ 1): then δ=mx−1 divides
  N=(mp+1)/4 and δ ≡ −1 (mod e), i.e. a=δ, b=1 in the e-slice criterion (`FRONTIER` §1).
* m ≡ 1,2 (4) give nothing (mp+1 ≡ 2,3 (4)). **Numerator 8:** the same with 8 | m, resp. m ≡ 7 (8) and 8 | my−1.
  So "where 4 enters" on these lines is exactly *m ≡ 4 (8)* (odd C) and *m ≡ 3 (8)* — the 8-screen says a proof must
  produce a K(p)-point in one of these two residue classes of m.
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
(a fixed, k moving) reduces to the same core event (§1) with m = d′.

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

Reading (Assessment): the 4-specific classes m ≡ 4 (8) and m ≡ 3 (4) carry everything at the F1/F3 screens; F2/F4 not
yet run. The union "(★) ∪ Type I b=1" is a two-slice family; it is *not* claimed beyond the tested inputs and it is a
fixed menu, so by FRONTIER §4 item 4 it fails somewhere conditionally on H. This is a screen, not progress on B2.

## 7. Exact hole after checkpoint 1
Every route tried (Attempts A, B; CF/K(p)/covering forms) reduces to: *some K(p)-point (an integer factorization
mp+1 = (mx−1)(my−1)) in the 4-specific class of m*. The only p-global constraint found on K(p) is quadratic (Jacobi
parity of mx−1, my−1 against p), which item 9 says cannot single out the class. Next: look for a non-quadratic global
relation on K(p) (e.g. counting K(p) with signs by m mod 8 via the theta-quotient identity, asking whether the
4-specific signed count is forced nonzero), and attack it if it survives F1–F4.
