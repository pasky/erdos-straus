# z107 FREE — independent Claude direct attack on ES at all hard primes (fourth origination slot)

```
Result: (checkpoint 1, 22:52 UTC) no proof, no disproof; screening of five fresh mechanisms, each mapped to its terminal known form; one attack selected
Label: Assessment (screen) + PROVED (elementary lemmas, §2)
Scope: ordinary ES at primes p in 𝔐; nothing proved about ES itself
Review: none
Triage: NULL (provisional)
STATUS delta: none
```

**ES is OPEN.** Nothing here is CLAIMED.

## 1. Fixed-input setup (all exact, elementary)

Fix a prime p ≡ 1 (mod 24) (hard classes 𝔐 ⊂ this). Two exact equivalent normal forms used below (both classical):

* **Type I (multiplicative pair).** 4/p = 1/(jm) + 1/(jw) + 1/(jpmw) with gcd(m,w)=1 ⟺ `4j·m·w = p(m+w)+1`
  ⟺ with c = 4j: `(cm−p)(cw−p) = p²+c` ⟺ **p²+c has a divisor D ≡ −p (mod c)** (then m=(D+p)/c).
  Equivalently: ∃ m, and D | pm+1 with D ≡ −p (mod 4m).
* **Type II / (★) (additive pair).** kbc − b − c = p, 4 | k ⟺ (kb−1)(kc−1) = kp+1 ⟺ kp+1 has a divisor ≡ −1 (mod k).

The **tie at fixed input**: in both, one integer (p²+c, resp. kp+1) must have a divisor in a class modulo c (resp. k),
and c, k are the same variables that build the integer. This is B2; every reformulation below is checked against it.

## 2. Small PROVED lemmas (elementary; recorded because they fix what the attacks must use)

**L1 (Type I genus lemma).** In every Type I solution at a prime p ≡ 1 (4), write j = t s² with t squarefree.
Then p ∤ j and **(t/p) = −1**.
*Proof.* If p | j then 4 = 1/(j'm)+1/(j'w)+1/(j'pmw) ≤ 3, impossible. D = 4jm−p is odd, gcd(D, j) = gcd(p, j) = 1.
Every prime ℓ | D divides p² + 4ts², so (−4t/ℓ) = 1; hence χ(D) = 1 for the Kronecker character χ = (−4t/·),
whose modulus divides 4t | 4j | D+p. Thus 1 = χ(−p) = χ(−1)χ(p) = −(t/p). ∎ (Assessment: a sharpening of Lemma CT for
Type I — CT gives a nonresidue *prime factor of each denominator*; L1 says the *odd-exponent part of the common factor j*
is a nonresidue. Probably classical (genus/BL character); no priority claimed.) At p = m² the same proof gives
χ(−m²) = −1 ≠ 1, i.e. T1 for Type I.

**L2 (only line on the Type II cubic).** Over any field, the only affine line contained in {kbc − b − c = 0} ⊂ 𝔸³ is
the k-axis {b = c = 0}. (Direct check of the t², t coefficients along P + tV.) Consequence for Thue/Minkowski
small-value forcing: see §3(A).

## 3. Screen of the candidate mechanisms (Assessment unless labelled)

| # | mechanism | where it lands | failing step |
|---|---|---|---|
| A | **Thue/Minkowski small-value forcing** (two-squares analogue: congruence ≡ 0 mod p + value in (0,2p) forces value = p) | for (★): kbc−b−c ≡ 0 (p), 0<value<2p ⟹ = p is *true*; but the congruence variety has no linear subvariety except the trivial axis (L2), so no lattice; fixing (k,b) linearises but leaves a 1-D residue c₀ that must lie in a box of length ≈2p/(kb) < p — total target area Σ 2p/(kb) ≈ p log²p is split over ≍ p log p *different* lattices | pigeonhole needs one lattice and volume > covolume; per-lattice deficit 1/(kb). Using square roots that exist at hard p (√−1, √±2, √±3, √5, √−7) gives quadratic forms p·t = x² + jy²; converting to ES is a finite Gaussian/Pell menu (barred, `GAUSSIAN_PELL_MENU.md`) or a new B2 divisor event |
| B | **F_p inverse map** d ↦ d̄ (Type II ⟺ k = (dd̄−1)/p divides d+1, d̄+1, 4 | k, d∈[2,p−2]) | = FRONTIER §2.1 SL₂ form (and z106 determinant-one packets) | not pursued (overlap) |
| C | **Machin/Størmer in ℚ(√−c)**: Type I ⟺ (p+√−c)(1+m√−c) = D(−1+w√−c), i.e. arctan(√c/p)+arctan(m√c)+arctan(w√c) = π | ideal 𝔡 \| (p+√−c) of norm ≡ −p (mod c); with L1 the genus layer is cleared iff (t/p)=−1 | ray-class of a divisor of *one* element — B2 in ideal clothing (`Z60_RAYCLASS.md`) |
| D | **Zagier involution / parity** (swap on {kbc−b−c=p} has exactly one fixed point (1,1,p+2), so the all-k set is odd) | fixed point lies in k ≡ 3 (4); need |Z_{4∤k}| even; at odd prime squares the same parity holds while Z_{4\|k}=∅ | Lemma P0 (`Z62_PARITY.md`): parity = weight on certificates; not pursued |
| E | **Disproof mechanism** (a prime obstruction) | genus layer: Type I with (t/p)=−1 is unobstructed (L1 is the *only* genus constraint); higher ray-class layers depend on the factorisation of p+2s√−t, no uniform character | no algebraic obstruction for primes (consistent with BM nonemptiness, FRONTIER §3) |

## 4. Selected attack for rounds 2–3 (to 23:25)

To be filled: chosen attack, the actual tie forced, missing implication, falsifiable test, F1–F4.

## 5. F1–F4 (to be completed)
