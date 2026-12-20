# z112 HINGE2 — cross-lab hostile review (Claude Opus 5.5, XREVA, wave z113)

**Overall verdict: ACCEPT** at the labels and scopes stated in the note's §0. No mathematical error found. No required fixes. A few optional editorial points are listed at the end. This is the cross-lab review owed since z112: the author was GPT Astra, and the only earlier review was the same-model Astra report `data/z112/xreview/REVIEW_HINGE2.md`. Nothing here is externally refereed, and ES remains open.

## What was reviewed

* `notes/z112/HINGE2.md` at main `8d6d77ed1ccdd18a012cda43347bdfb4eca50356`, blob `59a31ee8253e9510d0c6f3c29744b661f08f7510`. This is identical to the author's final pin `de6f267094aaff12ac290560f0856056577dd70d`.
* `scripts/z112_hinge2_reflect.py`, blob `fdf8b73101a35eefce488bedce1cb96697031e9c`. It is identical at both commits.
* Cited inputs: `DEDEKIND_ES.md` §4 (Cor 4.1, 4.2, Thm 4.5); `notes/z110/CONTACT.md` §11, used only for the compact-ratio side remarks.
* Master quotes: `STATUS.md` §0 (the z112 Assessment), the `WAVES.md` z112 lines `+`1, `+`2 and `→`, and `FRONTIER.md` l.1581, the two `notes/z112/HINGE2.md` insertions.

Method. I worked through every PROVED claim by hand first. Only after that did I read the Astra report. Every computation below is an independent replay: my own code, mostly written from the printed data rather than from the author's derivations. The scratch scripts are in `.pi/side-agents/campaign-z113/XREVA-scratch/`, which is not committed. Their SHA256 prefixes are: `hinge_checks.py` 7404a12a2b68c9a7, `h3.py` d31e985fa0f11001, `thmC.py` e2a181cada442f47. All runs used `uv run --offline --no-project --with sympy python -B`, `ulimit -v ≤ 2·10⁶`, and finished in under 15 minutes in total.

## Section verdicts

| § | Claim / label | Verdict |
|---|---|---|
| 0, screens | Result list, labels, F1–F4 | ACCEPT. The labels match the proofs. F2 is handled honestly: B, B′, B″ and E all run at `8/241`, so no numerator-uniform transfer is claimed. |
| 1 | Positive-conic factorization (2)–(3), `χ(H)=χ(D)=−1` | ACCEPT |
| 2 | Proposition (Result A): `D | p+r`, `r | H` ⇒ ES(p); (4) and the U-orbit | ACCEPT (optional F-H1, F-H2) |
| 3 | Hard-prime example, 193 and 8/241 controls | ACCEPT. Replayed independently. |
| 4 | Two-row set-up (6), `k | ad−bc` (7) | ACCEPT |
| 5 | Theorem B (PROVED rel. Dirichlet, fixed-AP PNT, BV, lower linear sieve, QR) and B′ | ACCEPT |
| 6 | Theorem C (CONDITIONAL on Dickson, 8 forms) | ACCEPT as CONDITIONAL (optional F-H3) |
| 7 | Theorem D (cubic transfer) and the 83/103/11 family | ACCEPT |
| 8 | Theorem B″ (two inequality violations) | ACCEPT |
| 9 | Theorem E (transfer for odd m; supply with one reciprocal prime power, m after k), fixed-cubic 8/241 control | ACCEPT |
| 10 | Two-vector lemma, Theorem F | ACCEPT |
| 11 | Theorem G (II2 payment from the positive part of a shared label), 4567 example, 2521 limitation | ACCEPT |
| 12 | Exploratory trials and the Assessment | ACCEPT (labelled exploratory/Assessment) |

## Hostile derivations (independent)

### §1 Positive conic
The two marks reduce to `p² ≡ k²` and `p^{2M} ≡ 1 mod 4AB`. Here `k` is coprime to `AB` because `gcd(A,B)=1` and `k | A+B`.

The halves `(k−p)/2` and `(k+p)/2` are coprime, the first odd and the second even. This holds because `k ≡ 3 (4)`, which follows from `4 | p^{M+1}+k`. So each full prime power of `AB` goes into exactly one half.

Next I checked `(Fu a′−b)(Fu b′−a) = (1−H)ab`. Expanding, it reduces to `F(eab+ua′b′) = Fk = A+B`. The divisibilities by `a` and by `b` follow by cancelling `b′` and `a′` respectively. If the sign choice were reversed, then `aa′ < Fua′b′ < bb′`, contradicting `A > B`.

The relations `a′ = db′ + eFb` and `p = udb′² − esb²` follow by substitution, using `H/(Fu) = eF`.

The Jacobi step: for an odd prime `q | AB`, `(−kp/q) = 1`. Reciprocity with `k ≡ 3 (4)` gives `(q/k)(q/p) = 1`. At 2, `k ≡ 7 (8)`. Taking the product, and using `AB ≡ −B²` mod `k`, gives `χ(AB) = −1`. Then `euAB ≡ k²/4 mod p`, so `χ(H) = χ(eu) = −1`. From (3), `χ(ud) = χ(es)`, hence `χ(D) = −1`. All of this checks.

### §2 Proposition
I set `g = (p+r)/D` and `T = H/r`. Then `p = Trg − r − g` and `χ(Tr−1) = −1` both hold. I verified the five ES certificates by direct fraction arithmetic, not by citation:
* `4 | g`: `(gD/4, pgT/4, pgTD/4)`.
* `4 | r`: the same with `r` and `g` swapped.
* `4 | T`: `(Trg/4, pTr/4, pTg/4)`.
* `4 | Tr−1 = 4n`: `(ng, ng(Tg−1), pn(Tg−1))`, using `pT+1 = (Tr−1)(Tg−1)`.
* `4 | Tg−1`: the symmetric case.

The boundary cases `g = 1`, `r = 1` and `T = 1` each produce a negative-character divisor of `p+1`. That divisor then has a prime `ℓ ≡ 3 (4)` with `ℓ | p+1`. With `j = (ℓ+1)/4`, the triple `(jp, j(p+1)/ℓ, jp(p+1)/ℓ)` is a solution. I checked this identity myself.

The direction of DEDEKIND_ES Thm 4.5 that is used is: `χ(Tr−1) = −1` ⇒ one of `r, g, T, Tr−1, Tg−1` is `≡ 0 (4)`. In DEDEKIND_ES its proof is a mod-8 cell enumeration resting on Cor 4.1. I replayed it independently on 70 710 random words with `g, T, r ∈ [2, 400]`, `n ≡ 1 (4)` and Jacobi symbol −1, and found 0 failures. On 8 244 random words with prime `n = p` and Legendre symbol −1, every applicable case produced a valid `4/p` triple.

For the U-orbit, `det U = (2H−1)² − 4F²eud = 1` exactly because `d = H−1`. `U` preserves `udx² − ey²`, and its second row reduces to `(0,1)` mod `d`, for every power of either sign. At `s = 1`, `p + e ≡ e(1 − b²) mod d`, so `r = e` works.

### §3 Example
I worked directly from the printed `(p, a, a′, b, b′, k, M)`:
* `p = 381975699289` is prime and `≡ 289 (840)`.
* `k | A+B` and `gcd(A,B) = 1`.
* `v₂(M) = 2`.
* Both marks hold modulo `4AB`, but not both modulo `8AB`.
* `4AB` divides neither `p+k` nor `pk+1`.
* Recovered parameters: `F = 3`, `e = 311`, `u = 99`, `d = 277100 = H−1`, `s = 1`, `b² ≡ 1 (d)`, and `p + e ≡ 0 (d)`.
* The three printed denominators sum to exactly `4/p`.

The author's script also passes (`ulimit -v 600000; timeout 12 …`, about 1 s).

### §5 Theorem B and B′
I re-derived each of the following:
* `U = (p^{2^w}+1)/2` is odd, `χ(U) = χ(1/2) = 1`, and each prime of `U` has `p`-order exactly `2^{w+1}`, so it is `≡ 1 (4)`.
* The class (8) is reduced, and `k−1` is a unit at every odd modulus prime.
* Jacobi symbols. For `pk ≡ −1 (q)`, `(q/k) = (k/q)(−1/q) = (p/q) = χ(q) = 1`; this holds **whatever `q mod 4` is**, since `k ≡ 3 (4)`. The same calculation gives `(V/k) = χ(V) = −1` and `(U/k) = χ(U) = 1`. Hence `−V/U` is a square mod `k`.
* The sieve. The level is `X^{0.46}` with BV on moduli `Nd`, with `N` fixed. The sieve parameter `s = 46/21 > 2` gives `f(s) > 0`, so there are `≫ X/log²X` primes `k`.
* Collision bound for the subgroup generated by 8 fixed primes. Its order is `≤ X^{6/7}` for at most `O(X^{6/7}·X^{3/28}) = O(X^{27/28})` primes `k`. Hence the index is `≤ 2X^{1/7}`, it is even (all generators are squares), and it divides `k−1`. Since `(k−1)/2` is `X^{0.21}`-rough, the index is exactly 2.
* Since `(k−1)/2` is odd and rough, `m`-th powering is an automorphism of the squares whenever all prime factors of `m` are `≤ k^{1/5}`.
* Lifting. `p^L` has exact level `s_q` at `q`, and both targets `−1/(pk)` and `−pk` are `1 ± q^{s_q}·unit`. So `y` is fixed modulo a power of `q`, compatibly with `y` odd.
* Dyadic exactness: `W ≡ 1 (2h)` gives `1 + pkW ≡ 1 + pk ≡ h (mod 2h)`.

B′:
* The cluster bound `(1+ε)^{9S} < 2` holds.
* `s_q > S` because `q^S | L`, so both targets are `≡ 1 mod q^S` on the row without the private exponent.
* On `U^S`, `p^{2^w·odd·U^{S−1}} ≡ −1`, by the binomial theorem prime by prime.
* `(U*/k) = 1` and `(V*/k) = −1` for odd `S`.
* `gcd(A,C) = U*` and the supports are identical.

I found no gap. Choosing the multiplier `k` after the anchors is essential, and it is stated.

### §6 Theorem C (conditional)
The identities hold: `pk+1 = EUV`, `ad−bc = k = A+B = C+D`, `A−C = D−B = UV`, and `gcd(AB,CD) = UV`, including the extra factor 2 in `c`. The dyadic bookkeeping: `v₂(1+pk) = v₂(2h) + v₂(U)`, and only the second row carries the extra factor 2. The reductions at `a` and `c/2` give `P/(n+p)²` and `Q/n²`. The rule "one private sign per row suffices" is the product of `(−pk/r) = (r/k)(r/p)` over a full row, using `(Z/k)χ(Z) = 1` and the fact that `(−pk/r) = 1` at the primes of `UV`.

Independent check. At `p = 241`, `h = 4`, I took the local data of §6.1–6.2: `L ≡ 1 (840)`, `t ≡ 2`, `n ≡ 5 (8)`, `v₂(E) = 3`. I then searched `x` for actual primes `a, b, c/2, d ≡ 3 (4)` that are squares mod `p`. This found 24 instances. In all 24, the sign of `−pk` at `a` equals its sign at `b`, the sign at `c/2` equals the sign at `d`, and all the identities hold (`thmC.py`). This checks the mechanism; it does not check Dickson.

The hypotheses `p ≡ 1 (24)`, `p ≡ 1, 4 (5)`, `p ≢ −1 (7)` contain all six Mordell classes and 241. I checked each residue.

### §7 Theorem D
* From `r³t = rt³ = −1` mod `k`: `r² = t²`, and then `r = −t` because the 2-part of the unit group is 2. This needs `k` prime, or an odd prime power with `k ≡ 3 (4)`.
* After reordering: `R ≥ k/2`. Also `T > k`, because `T ≡ Z`, `T ≠ Z`, and `(T,Z) ≠ (1,1)`.
* `h·RSTZ | p²k² − 1`, including the 2-adic part.
* `KSZ < 2p²` and `KS²Z² ≡ 1 (k)` with `K ≥ 4`. Hence `k < p⁴` and `hRSTZ < p^{10}`.
* Under the cutoff, the order divides `M`, so `W ≡ 1`. Then `hRS | 1+pk`, and `(pvRS, vfR, vfS)` sums to `h/p`; I checked this symbolically.
* The family `q, r, s, k = 83, 103, 11, 19` passes the author's replay. By hand: `R ≡ −1`, `T ≡ 1 (19)`, and `gcd(A,C) = q⁴rs ≡ −q²`, giving residue 9 after adding 1.

### §8 Theorem B″
* `Q ≡ 1 + 2^{w+1} (2^{w+2})` with `χ(Q) = −1` gives a 2-part of `ord_Q(p)` equal to `2^{w+1}`, so `p^L ≡ −1 (Q)`.
* `(Q/k) = −1`, `(V/k) = +1`, and every candidate prime is a square.
* There are at most four maximal subgroups, each containing at most 7 candidates, so at least 4 of the 32 candidates are generators.
* I checked the valuation table of `(A, B, C, D)`. The congruence `y ≡ 3x (8)` holds at Q, q, r and V. The inequalities fail only at q (where `x > 3y`) and at r (where `y > 3x`). The rational `R, S, T, Z` match `(3x−y)/8` and `(3y−x)/8`.
* `R/S` is negative because `(Q/k)^b = −1`.

### §9 Theorem E
Part 1:
* `r^{m²−1} = 1`, with `gcd(m²−1, 2N) = 2` because `m` is odd and `gcd(m²−1, N) = 1`. So the signs are opposite, and the D bound goes through unchanged.

Part 2:
* `z` is a unit mod `N`.
* The nine consecutive `b ∈ [s, s+8]` minus at most 8 exclusions leave at least one choice.
* `A = q^{mb+(m²−1)z}`, `C = q^b`, `B = Q^{ms}v^s`, `D = Q^s v^{ms}`. These are integral and coprime, and with `m ≡ 3 (8)` they satisfy `y ≡ 3x (8)`.
* The lift at `Q^{ms}` is legitimate even though `ms > s_Q`. The reason is that `−p^L` has exact level `s_Q` at `Q` and `1/(pk) ≡ 1 mod Q^{s_Q}`, so the target lies in the generated principal-unit group.
* "What is missing" is stated accurately: `v_q(R) = b + mz` exceeds the shared `b`.

The fixed-cubic `8/241` control passes. Because B/E run at `8/241`, which has no solution, a shallow numerator-uniform relaxation is falsified there, as stated.

### §10 Lemma and Theorem F
* In the box, `RSTZ | P`. `R, T ≥ k/2` follows from the ratios being `±1` and nontrivial. Then `KSZ < 4p²`, `k | KS²Z² ± 1`, and `k ≤ 4p⁴ + 1`.
* The span case uses nearest integers to `α, β`: the remainder is integral and in the box, with ratio `−1`.
* F, all three residue cases. A dyadic combination of `x, y` is a sign, because the 2-part of the unit group is 2. Agreement with `y` mod 2 forces the negative sign. With the same orientations and the factor-3 bounds, `|x−y| ≤ 2c` and `|x+y| ≤ 4c`.
* Nonzeroness holds because `y` has an odd entry, since `Q(y) ≡ −1` is a nonsquare.
* `t ≡ 3 (8)` reduces to D, and the exclusions remove exactly the cubing cases `(R,S) = (1,1)` and `(T,Z) = (1,1)`.

### §11 Theorem G
On `G = gcd(C, AB)`:
* `W ≡ −pD` and `W ≡ −1/(pD)`, using `k ≡ D mod G`. So `W² ≡ 1`.
* `G₊ | pD+1`. Every prime of `G₋` is `≡ 1 mod 2^{v₂(M)+1}`.
* The dyadic second mark gives `C ≡ −1 (2^t)`, since `t ≤ a`. So `f = G₊ ≡ −1 (2^t)` and `4D | (f+1)²`.
* The II2 reconstruction is valid: `X = i²d`, `id | F` prime by prime, `b = ce − i > 0` from `fe > 4X`, and `p = 4ibd − e`.
* The reverse orientation is also checked.

Independent replay of the reconstruction: all `p ≡ 1 (4)` below 3000 and `D ∈ {4,8,12,16,20,24,32}`, in both cases, give 2 519 valid triples and 0 failures.

The 2521 limitation: the factorizations `5²·101`, `5·2017`, `3²·281`, `3⁵·83`, `43·59` and `11·19·193` are correct. No divisor `≡ −1 mod 2^t` exists. The 4567 example passes the author's script, and I checked the cubic factorization `R = Cq^{33}`, `T = q^{−11}` and the valuations `(91, 1)` by hand.

### §12 Exploratory trials
At `131`:
* `131^{420} ≡ 1`, both raw marks hold at `M = 148` modulo 7952, and `131^{592} ≡ 5329`. All replayed.
* The crossed-product expansion was checked symbolically.

These items are correctly labelled exploratory, and the closing paragraph is labelled Assessment.

## Comparison with the same-model Astra report
I agree with every verdict in `REVIEW_HINGE2.md`. I found no step that it accepted and I would reject. It also gives a self-contained Jacobi proof of the Thm 4.5 direction used in §2; that addresses F-H1 below. My replays are disjoint from its replays: the random DEDEKIND words, the 24 actual Theorem C sign instances, the G reconstruction grid and the §3 example from printed data.

## Optional editorial points (non-blocking)
* **F-H1 (§2).** Result A cites DEDEKIND_ES Thm 4.5, whose proof is a cell enumeration. Only one direction is used. A three-line Jacobi argument in the note (as in the Astra report) would make the label "PROVED (elementary, QR)" without the HJ dependency.
* **F-H2 (§0, Result A wording).** "The test can be replaced by a single divisibility when s=1" reads backwards. Suggested wording: "the general test is `D | p+r` for some `r | H`; at `s = 1` the single congruence `b² ≡ 1 mod d` suffices, and the unit orbit is one source of it."
* **F-H3 (§6, Theorem C).** Add one sentence saying that the **first** mark does hold at `2h`. Its 2-part `v₂(1+pk) = v₂(2h) + v₂(U)` equals that of `2hAB`. The stated exactness ("the second mark fails at 2h") is correct; the asymmetry is just not mentioned.

## Consistency of master-file quotes
* `WAVES.md` z112 `+`1: §§4–5,9 PROVED relative to QR, Dirichlet, fixed-AP PNT, BV and the lower linear sieve; different labels; B′ scope; E with `m` after `k`. Matches the note.
* `WAVES.md` z112 `+`2: A, D/E deep integral transfer, G's extra conditions, C conditional on Dickson. Matches the note.
* `WAVES.md` z112 `→`: one-defect at `8/241`. Matches §9 (the E supply runs at every `p ≡ 1 (8)`, `h = 8`, including 241, plus the fixed-cubic control).
* `FRONTIER.md` l.1581, both HINGE2 insertions. The labels and scopes match. "Real closeness" together with "matching supports" is legitimate: B′ reuses B's real approximation with the new anchors.
* `STATUS.md` §0 Assessment. Matches.

No downgrade or correction is needed, and no `ISSUE` was filed. At the next export the director may discharge "cross-lab review owed" for HINGE2 by citing this file. That is the director's edit, not mine.
