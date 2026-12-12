# Cross-lab hostile review (Opus), R1c supplement: z94 SIMULTANEOUS §§7–8 at e1e41c3f3..128d077b8

Audited: `git diff e1e41c3f3 128d077b8 -- notes/z94/SIMULTANEOUS.md` and
`git show 128d077b8:scripts/z94_simultaneous_defect.py` (single commit 128d077b8). Dependencies read at that commit:
* `Z68_U7O.md` §4, Lemma N, with the proof of (i);
* `notes/z84/GEOM_LATTICE.md` Thms 1 and 3 (already read in R1).

Previous reports: `01d5322a9:…/REVIEW_SIMULTANEOUS_OPUS.md` and `17d703085:…/REVIEW_SIMULTANEOUS_R1B_OPUS.md`.

**Verdict.** ACCEPT, with no mathematical errors. Triage NULL and STATUS delta none remain right. One small required
clarification (C1, about what "unit/Pell" means) and some optional changes. Nothing approaches ES; no CLAIMED.

## 1. R1b follow-ups

| R1b item | status |
|---|---|
| O1 CERTIFIED for the §6 cases | done, correctly scoped ("the cases stated here only … not 908041") |
| O2 `p≡1 (4), p≥13` overstated | unchanged (optional, harmless) |
| O3 convex function / k\|H² reason | done. The new chain `k | e·gcd(k,s)² | e h² | H²` is correct (k\|eσ² for σ=gcd(k,s), proved in R1b) and neater than my version |
| O4 9601 swapped tuple | done |
| §0 / Review line | updated. "none on §7 onwards" is accurate until this report |

## 2. §7 — verified

**Norm equations.** Put X=b+c. Then `(b+c)(b+pc) − h(4ebc−1) = X² − (4H−p+1)cX + 4Hc² + h`, and 4H−p+1 = N+2 = S.
* **Rational form.** With w = X/H = z/(et), `e[(2c−Aw)² − (A²−H)w²] = (e/H)(X²−4AcX+4Hc²) = −eh/H = −1`. Correct.
* **Residual.** z = X/gcd(X,h) is indeed the least §1 residual. If f | X and f | h, then f | gcd. Conversely
  z(b+pc) = t(4ebc−1) with (z,t)=1 gives z | 4ebc−1 and r = (b+pc)/t.
* **Size of M.** `A²−H = (N²−4p)/16`. This is an integer when N≡2 (4), which always holds at e=1 since p≡1 (4). It is
  positive exactly when N>2√p.

**e=t=1 Pell parametrisation.** With X=Hz, U=2c−Az, we get `H(U²−(A²−H)z²) = −H`, and conversely.
* **b>0.** If c>0 and b≤0, then X(b+pc) = H(4bc−1) < 0 forces b < −pc, so X<0. That is a contradiction.
* **Parity.** U+Az ≡ 1+Hz (mod 2), so c is integral **iff** H and z are both odd. The note says "suffices"; it is also
  necessary.
* **Odd powers.** (U+z√M)² ≡ U²+Mz² = 2Mz²−1 ≡ 1 (mod 2). So odd powers keep the parities and keep norm −1.
* **Primitivity.** `Hz²−4Acz+4c² = −1` gives (c,Hz)=1, hence (b,c) = (Hz−c, c) = 1.
* **Example.** p=3361, A=47, H=887, M=1322, U=29851, z=821 gives b=694008, c=34219. Checked, together with the 3rd
  and 5th powers: z has 42 and 74 bits, and each is a genuine primitive mixed point at e=1, h=887.

**Proposition, z ≤ 8e²t³ (strictly <).** Line by line:
* **Payment.** It is `Y/g | kh/g²` ⇔ `W := e′Y/g | H`, with e′ = eg²/k = eg/v.
* **Identities.** `vW = emX − e(m²−k)c` and `W = e′m(s/g) + egc`. Also `m²−k = mS−4H` (since 4H = mn+k and S = m+n).
* **g | tm.** (c,h)=1 by the conic and primitivity, h | tX, and X = s+mc.
* **W | emSt·c.** Multiply the first identity by t and use tX = zh; then W divides each of tvW, mz·H and 4eHtc.
  Primes of c do not divide h, so ν(W) ≤ ν(e) there. Hence W | emSt.
* **W | e²gSt.** At primes of h, either ν(m) ≤ ν(v) ≤ ν(eg) (v = k/g divides eg), or the second identity gives
  ν(W) = ν(eg). At all other primes ν(W) ≤ ν(e).
* **Case m² ≥ k.** Here c < X/m (s>0), so vW > ekX/m, i.e. W > egX/m. Hence X < emSt.
* **Case m² < k.** Here W ≥ emX/v ⇒ X ≤ vSt ≤ egSt ≤ emSt², using g ≤ tm (needs m ≥ 1, i.e. a ≥ 0, as
  hypothesised).
* **Conclusion.** With h > mn/(4e) and S < 2n (a<d), z = tX/h < 4e²t³S/n < 8e²t³. Correct.

**The e=t=1 clause, including negative a.**
* **h odd.** hz²−4Acz+4c² = −1 gives hz² ≡ −1 (mod 4), so h = H is odd.
* **Basic divisibilities.** g | m follows by the same argument, which does not use the sign of a. k | g² because
  e=1.
* **m=0 (a=−1).** k = 4H is even, but k | g² with g | h odd. Contradiction.
* **a ≤ −2.** m ≠ 0 forces k ≤ g² ≤ m², but `k−m² = p−1−aS > 0` (identity checked). Contradiction.
* **a ≥ 0.** W | H is odd, so W | gA. Together with W > gX/m this gives X < mA, and z = X/H < 4A/n = S/n < 2.
  So z=1.

All correct. Positivity was checked throughout:
* S = N+2 > 0;
* W > 0 is used only when m > 0;
* b′ > 0 for the partner follows from its conic (R1b);
* at negative a, W>0 is never needed (the contradiction is purely arithmetic).

**C1 (required, qualification of "unit/Pell").** §7 says "generate mixed points by the unit group", "if the Pell
equation has a solution", and "a norm −1 unit need not exist". What is used is a **solution of the negative Pell
equation U²−Mz² = −1**, M = (N²−4p)/16, **with H odd and z odd**. The odd powers of that norm −1 element (or its
products with norm +1 units, which also keep norm −1 and the parities) are what supply points. Norm +1 units alone
supply nothing at e=t=1. The note should say "norm −1 solution (negative Pell)" explicitly in place of "the unit
group"/"the Pell equation". It should also state the H-odd requirement as necessary as well as sufficient: at even H
there are no e=t=1 points at all. The supply is CONDITIONAL on the negative Pell equation being soluble. It is
unconditional only at the displayed 3361 example. The Proposition itself needs no Pell input ("even granting
supply"), and that scope is right.

## 3. §8 — verified

**Edge identity.** `kΔ = k²yz − kL(y+z) = (ky−L)(kz−L) − L²`. Correct.

**Split classification.**
* **Discriminant.** It is 4δ(4δ+p³), and `(8δ+p³)² − 16δ(4δ+p³) = p⁶`.
* **Factor pairs.** With p prime, the pairs are ±(p^i, p^{6−i}).
* **Negative signs.** `16δ = −p^i(1+p^{3−i})²`, and (1+p^j)² ≡ 4 (mod 16) for p≡1 (4). Impossible.
* **Positive signs.** These give exactly δ_i = p^i((p^{3−i}−1)/4)², i=0,1,2. The identity
  `16(L²+δ_i k) = (p²k+p^i)(k+p^{4−i})` was checked symbolically.

**Overlap test and converse.** When p∤x we have (L,k)=1, so L²/a ≡ −L (mod k). Also a | δ makes the δ-completion
congruent. Conversely, for an exact edge, a(kz−L) = L² > 0 forces a > 0, and z₁−z = δ/a. Correct, including p|x.

**Positivity of δ_i primes under the hypothesis.**
* **Odd primes of p−1 and p³−1.** ord_ℓ p divides 3, so p is a square mod ℓ, and (ℓ/p)=1 by reciprocity.
* **The prime 2.** (2/p)=1 for p≡1 (8).
* **Primes of p+1.** This is the hypothesis. It is exactly Z68_U7O Lemma N(i) for p≡1 (8). I read Lemma N(i)'s proof
  (shift x=2t, divisor p+2t ≡ −1 mod 8t) and it is correct. Odd primes ≡1 (4) dividing p+1 have (p/ℓ) = (−1/ℓ) = 1.

**Type reduction (a = pxy/z).**
* **Type I.** a ∈ {ef², p²eb², p²ec²}. Jacobi (e/p) = −1 (GEOM_LATTICE Thm 3(b)) forces a negative prime in e, so
  e∤δ_i.
* **Type II.** a ∈ {peb², ped², p³ef²}. The last is excluded by ν_p ≤ 2.
* **δ₂ ⊆ δ₁.** p∤eb, and ((p−1)/4)² | ((p²−1)/4)², so δ₂ successes are δ₁ successes.
* **Small x.** ebd is the unique denominator below p, hence ≤ 3p/4.

So "success ⇔ Type II with eb² | ((p²−1)/4)² (one orientation)" is correct under the hypothesis.

**Guard paragraph.** The identity `(p²x+uk)(x+vk) = L² + k[(u+p²v+4uv)x − puv]` checks. If (px)² | u and v, then
L² | δ(x), so every exact edge is shared, as stated. Either whole factor being ≡ −px (mod k) is equivalent to
k | p+1. That is impossible because k ≡ 3 (4) while the odd part of p+1 is a product of primes ≡1 (4). Correct. The
phrase "up to the p-power redistribution" is vague; it is harmless in an Assessment-style guard.

## 4. Independent replay (my engines; each ≤ 2 s; no repeat of the R1b scans)

| check | method | result |
|---|---|---|
| Proposition | every primitive mixed point with b<400, c<60, e≤6 at every prime p≡1 (4), 13≤p<700. For each one I enumerated all translations a ≥ −60 with k>0, s>0, k\|es², and all allowed g. Each partner was rebuilt and its conic asserted | 397 translations, 79 paying partners. Every paying one with a≥0 has z < 8e²t³. Every paying one with e=t=1 (any a ≥ −60) has z=1 |
| Pell example | powers 1, 3, 5 of (29851 + 821√1322) at 3361. Asserted: the conic, b>0, primitivity, (b+c)/H = z. I tried every translation a ≥ −300 with every g | partners | no partner pays at any power (z = 821 and its 42- and 74-bit successors) |
| split defects | brute force over all integers 0 < \|δ\| ≤ p⁶/16 at p=5, 13, 17 (this bounds both signs) | exactly {δ₂, δ₁, δ₀}, e.g. p=13: {1521, 22932, 301401} |
| §8 equivalence | **full enumeration of all ES solutions** at p (via all divisors of p²x², x∈(p/4,3p/4], each checked as an exact Fraction). For **all three edges** of each solution I took a = pxy/z, tested a \| δ_i, and recorded the type | 3361: **no success on any edge of any solution**. 9601: 2 Type II successes, both a=86409=9p (the note's x=2406 triple (e,b,d,f) = (1,3,802,35) verified). At every p with positive p+1 (73, 193, 409, 1009, 1201, 2521, 3361, 9601) there are no Type I successes, and every success has ν_p(a)=1 and a \| δ₁ with an edge denominator in (p/4, 3p/4]. Where the hypothesis fails (97, 241, 1621: p+1 has a prime ≡3 (4)) Type I successes do occur (1, 2, 6), so the hypothesis is genuinely needed |
| 3361 losses | direct check | p+1 = 2·41² with (2/p)=(41/p)=1. (29,1,29,10) and (5,5,34,1) are Type II solutions. (29/p) = −1. eb² = 125 against 5² ‖ (p²−1)/4, and 17 ∤ p²−1 |
| author script | ran at 128d077b8 | 1.9 s. Output matches the note: the unit example, and `None` at 3361 only |

## 5. Optional changes
* **O1.** The §8 3361/9601 pressure is now an exact result from two engines: the author's gcd-divisor test and my
  full-solution, all-edge enumeration. It may be labelled CERTIFIED for these p.
* **O2.** §0 might name `Z68_U7O.md` Lemma N as the source of the §8 hypothesis's necessity, next to GEOM_LATTICE
  Thm 3.
* **O3.** In the Proposition, state "<" rather than "≤". Say that g ≤ tm (from g | tm) is where a ≥ 0 enters in the
  case m²<k.
* **O4.** "Large positive odd powers": any odd power works; "large" is not needed.

## 6. Scope, novelty, promotion
* §7 is a correct one-exchange height bill, and the note scopes it properly ("not arbitrary compositions").
* §8 is an exact equivalence that turns the split-defect intersection into a rigid Type II divisibility. 3361
  defeats it.
* Both are failed-supply results. **NULL**, no STATUS delta.
* At most one FRONTIER §6 line, merged with the R1b "paired conic overlap" line: "translations of negative-Pell
  points cannot pay (z<2 at e=t=1); split integral defects ⇔ Type II with eb² | ((p²−1)/4)², empty at 3361".

**Not checked.**
* Compositions of several exchanges (not claimed).
* The novelty comparison with `notes/z92/COVER.md` §8 and `notes/z85/DESCENT.md` §§3–4, beyond the note's own
  statement.
* Lemma N(ii)–(v) (not used).
* Literature.
