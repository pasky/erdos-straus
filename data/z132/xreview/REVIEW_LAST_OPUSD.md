# Hostile review D (Opus) of `notes/z132/LAST.md` at `dd02ffa60`

Reviewer: Claude Opus (cross-lab; the author is Astra). I wrote this independently and did not read reviews A–C.
Object: `git show dd02ffa60:notes/z132/LAST.md`. `git diff b8edad98c..dd02ffa60` touches only this note (+68/−2): it adds
§§5–7 and the second §0 Result and Label lines. The diff has no scripts or data. §§1–4 date from `b8edad98c`, and I found no
earlier review of them in any branch, so I checked them too, because §6 uses (2) and (9) as black boxes.

**Verdict: ACCEPT-WITH-FIXES.** I found no gap in the deductions. The fixes concern scope and quantifiers, the label and
triage lines, and an explicit list of what stays open. Nothing here is a claimed proof of ES. **Triage:** BARRIER-SCOPED for
§§1–4 and METHOD-CX for §§5–7, both merged into UNLOCK's FRONTIER §6 line. **STATUS delta: none** (I agree).

## 1. Coverage

| part | how checked |
|---|---|
| §1 launch, (1), the three faces | by hand: x odd at `p≡1 mod 8` with r≡3 mod 8, completeness of the divisor-pair cases |
| §2 direct and static | by hand line by line: congruences, the four degenerate cases versus (1), all three count branches including the "+1" rounding terms; brute replay (below) |
| §3 (3)–(8) and the conclusion | sympy identities: (3), `4Gab=pr+1`, (6), the Pell identity, the closed form of f; by hand: integrality of f (needs `(a,g)=1`, true since `g|r|4Ga²+1`), `e|f²−16sltf+s³lt²`, all three bounds in (5), (7) and (8) exponents, the 0.70 threshold |
| §4 (9) | by hand: all three ranges; the §4 dividend `b|sa²−16lta+lt²` by factoring `(glt−a)(s(glt+a)−16lt)` |
| §5 preparation | by hand: `D_j`, valuations, CRT compatibility, distinct roots above Y, least nonresidue by reciprocity, the n-conditions; replay of the recurrence and n-conditions |
| §6 sieve bookkeeping | exponent and normalisation accounting only: the powers of β in 𝒱, the δ^{3/2} tail, the θβ^{−5/2} strip cost, the order of the constants. I did not re-prove BV, the semilinear sieve or the fundamental lemma. |
| §7 | by hand: static at q, one-slot and two-slot cases for both faces, class counting, progression modulus and length, distinct roots |
| UNLOCK, CHARGE, SMALL, SCARCITY | interfaces only: what is imported and whether its hypotheses hold here. I did not re-review their proofs. |

**Not checked:** the analytic inputs themselves; anything in the asymptotic regime (all toys are many orders too small); an
effective onset; priority.

## 2. Replays (EVIDENCE; scratch in `mktemp -d`, sympy via `uv`, `ulimit -v 2000000`, each run under 20 s)

1. **Identities (symbolic).** I took `G,a,t,g,l` free with `r=gl`, `k=(4Ga²+1)/r`, `p=4Gat−k`, `s=(p+16)/g`, `b=tr−a`. All
   of the following are identically zero: e in (3) by both formulas; `4Gab−(pr+1)`; (6); `[l(Jg+8)]²−lGJ(a−b)²−l(64l+J)`;
   f by its definition minus `4Glt²e−s(2e+sa)+16slt`.
2. **Brute force on all three faces.** Primes `p≡1 mod 4` below 2600, labels `r≡3 mod 4` below 3p. The run found 11,217
   direct, 4,260 static and 5,527 inverse parameter tuples, with **0 violations** of every stated relation:
   * the direct and static g-congruences;
   * `kc=a+b`, `0<k≤a+b≤ab+1` and k odd;
   * `k≡3 mod 4`, `1≤k≤p+2/r` and `g|(k−16)a+t`;
   * f integral and the closed form of f;
   * `e|…`, `b|sa²−16lta+lt²` and (6);
   * `J≥0` at `g>16`;
   * all the nonvanishing claims at the 91 primes satisfying (1).

   To check that these nonvanishing claims are not vacuous, I counted the degenerate events at primes **violating** (1)
   below 1200. There are 26 with e=0, 2 with f-dividend 0, 26 with §4 dividend 0, 6 with a=16c, 114 with Ga²=4 (static),
   8 with b=16a and 114 with Ga²=4 (direct). Condition (1) is therefore genuinely what excludes each degenerate case.
3. **§5 recurrence.** At depths 2, 4 and 6, n(a) has degree 5/9/13, leading coefficient 2^10, 2^18 and 2^26, and
   n(0)=−1, as claimed. For a toy with depth 2, q=11 and H=1 (𝒥={1,5,9,13,17}), I let a be the product of all odd primes of
   the numerators of n(w²/4) and all odd primes below 22,000:
   * every rational n(w²/4) is nonzero;
   * `gcd(n,16U²w_den−w_num)=1` for all eleven w;
   * `(U,L)=1` and `⌊U/L⌋=a`.

   In the same check, `D_j` = 4, 48, 20, 56, 36.
4. **Rarity of large-g payments (EVIDENCE for the shape of (2), not a test of it).** At primes `p≡1 mod 24` with (1) below
   4·10^5 (2,667 primes), I looked at labels `r=gl` with `g=(r,p+16)≥√p` and `l≤12`. There were 7 direct, 2 static and 13
   inverse hits, and their frequency falls with p. The inverse face is the most frequent, which fits its weaker exponent.
5. **Small markers at small q.** The theorem needs q large. I took the 4 primes `p≡1 mod 840` below 3·10^6 with q≡3 mod 8
   the least nonresidue, `q∥p+16`, `17∥p+16` and (1); these have q∈{11,19}. All four pay at some `r=qj`: 7 direct, 2 static
   and 2 inverse hits. So "q sufficiently large", together with the roughness of `F_j,I_j`, is essential and not decorative.

## 3. Line-by-line findings

**§§1–3: correct.** A few points worth recording:
* In §2, the claim that "at least one of a,b exceeds `X^{ε/2}`" is true and in fact weak: `a+b≡0` or `b−16a≢0 mod g` gives
  max ≥ g/16. That bound is what keeps the "+1" rounding sums at `X^{1−ε+o(1)}`. The note should give this reason, because
  the divisibility `g|Ga²−4` alone would not suffice.
* All parameters really are polynomial size: `r≤4Ga²+1≪X²`, and on the static face `c≪X` from `kc=a+b≤ab+1`. So the dyadic
  split is finite.
* In (3), the integrality of f uses `(a,g)=1`; state it.
* In §3, "at D>X^.1, J cannot be negative" in fact holds for all g>16.
* In the conclusion, the 0.70 is forced by the first term of (8): `X^{8+11η}/D^{10}`. The second term only needs
  `D≥X^{.625+}`.

**§4 (9): correct.** The bound `a≤tr/2` supplies `A≪TR` below the strip. Above the strip, `D≥R/X^θ` makes both terms of
(7) and the final `X^{2+6θ}/R²` save a power.

**§5 preparation: correct.**
* At odd ℓ|M the congruences give `p+qj≡pqj+1≡1+j`; at 2 both are `≡1+3j`. Hence `D_j` and the exact valuations follow,
  using `j+1,3j+1<1000(H+1)`.
* The differences between the roots `0,−16,−qj,−1/(qj)` divide numbers of the form `16`, `qj−16`, `16qj−1`, `q(j−j′)` and
  `q²jj′−1`, all `≤(17Hq)²<Y`.
* CRT is compatible at 2, q, M and n, since n is coprime to everything else. The least nonresidue is q because p is a square
  at every ℓ<q and `(p/q)=(−1/q)=−1`.
* The n-conditions follow from `a≡w²/4` at primes of n, n(0)=−1, and the rational root theorem for the leading coefficient
  2^{4·depth+2}.
* Hostile consistency check of bullet 4 against bullet 3 and (2): the planted solution must not reuse a B-prime. I checked
  that it does not. Its three labels are `K−4a`, n, and `4UW−1` with `n(4UW−1)=4pU²/a+1`. The label n is coprime to p+16 by
  the 16U²≠16 condition. Each of the other two can share with p+16 only primes dividing a fixed nonzero integer
  (`4aL²−16`, `a−64U²`), and since `17q|a` and `a|U`, neither 17 nor q divides them. So **no resonance between the plant
  and the sterility**.

**§6: consistent at careful-sketch level.**
* Normalisation: the prime p gives one factor `log Y/L₀`; the `d−1` forms give `β^{−(d−1)}`; the inert range of B gives `√β`.
* Tail: `δ·√(δ/β)·β^{−(d−2)}` relative to `β^{−(d−1)+1/2}` gives `δ^{3/2}`. With η fixed, there is an extra `η^{−2}`, so the
  order is: η=η(H) fixed first, then δ≪η². The note says "depending only on H, above β", which is correct, but it should
  state the order.
* Strip: the cost relative to 𝒱 is `θ·β^{−5/2}`, and θ is chosen after β and δ. The strip `[X^{.5−6θ},X^{.5+6θ}]` covers
  the g-range `[X^{.5−5θ},X^{.5+4θ}]` implied by (9) after removing `(g,17q)`. Also `θ<β/10<10^{−5}` meets `ε,θ<.01`.

**§7: correct.**
* Static face: `|a−16c|≥q` gives `G·min(a,c)≤68H+1`, so q divides a nonzero dividend of size `O(H²)`. This is
  deterministic and needs no sieve.
* One large slot: the dividends are nonzero on both faces (a+b, b−16a, Ga²−4, Gb²−4, 4Ga²+1, Gb²+64, 4Gb²+1).
* Two large slots: the exponents of the slots in b/a are 0, −1 and +1, so P′ has at most two classes per target ratio.
* Modulus and length: the progression modulus `CW/D_j` and the length `≍X/(WJ)` are right, including the inverse case. The
  roots stay distinct after the linear change, since J is X^β-rough.
* Constants: the dependence on q is only through `1/q` and "X large in terms of q". No constant depends on W, Y, n or a,
  because Mertens ratios `∏(1−d/ℓ)/(1−1/ℓ)^d` over ℓ>Y are uniformly bounded. So q can be fixed before the progression.

## 4. Scope, quantifiers and the link to real payment

* **Quantifier order (the main form issue).** For each fixed M and H there are β(H), θ(H), a prime q=q(H) and a
  progression depending on q, n and Y. The theorem then gives ≫X/(log X)^{d} primes, with d=2+2|𝒥|≈8.5H. This is **not**
  one family that is sterile for all H, and at a given p the small-marker allowance is only z≤H. The §0 phrase "every
  multiple … through any fixed multiplier allowance is sterile" can be misread as ∃p ∀H. The note's own Limitation says
  that a multiplier growing at q is not obstructed.
* **"A power" means X^{θ(H)}.** Here θ<δ²/10 with δ(H) small and ineffective. This allowance holds only on the **inverse**
  face; the direct and static faces have no cofactor bound once a B-prime is shared.
* **Window the theorem leaves open.** It does not exclude inverse labels that share a B-prime with a new cofactor
  `l>X^θ` and `X^β<g≤X^{.70+θ}`. Bullet 3 states this correctly, but the Limitation paragraph does not list it.
* **Link to real payment.** These p are ES-soluble, through the planted static label n, coprime to p+16, at the changed
  direct level K−4a. What is excluded is recycling of the p+16 launch list and of its bounded multiples. ES itself is not
  obstructed, and the note says so.
* **Resonance.** None found:
  * the d forms have distinct roots above Y and no fixed prime divisor below Y;
  * the n-congruence avoids every form;
  * the plant does not reuse any p+16 prime (§3 above);
  * F1–F4 are fine.

## 5. Required fixes (by location)

1. **§0, second Result and Scope.** State the quantifiers: for each M and H, q=q(H) and β, θ depend on H; the family has
   size ≫X/(log X)^{2+2|𝒥|}; the onset is ineffective. The "power" is X^{θ(H)} on the inverse face only. The Scope line
   currently describes only §§1–4, so add §§5–7: a thin constructed family, and sterility of the listed labels only.
2. **§0, Label.** Split it: §§1–4 are elementary PROVED (relative to the divisor bound and quadratic-order counts); §§5–7
   are PROVED at careful-sketch level relative to the listed analytic inputs and UNLOCK §§1–4. State that the onset is
   astronomical (a is divisible by all odd primes ≤1000q(H+1)).
3. **§7, Limitation.** List the open windows explicitly:
   * inverse labels with a B-prime, `l>X^θ` and `g≤X^{.70+θ}`;
   * multiples qz and 17qz with z>H;
   * labels with g≤X^θ, which include the planted ones.
4. **§5, sentence after the bullets.** "the first two bullets together with the §1 launch suffice" reads circularly. Say
   instead: the z=1 direct case of bullet 2, together with the §1 lift G=1, u=2 and x odd, gives exact debt two.
5. **§6.** State the order of the constants: η(H), then δ≪η², β=δ², θ≪β^{5/2}√δ, then q, then n, Y and W.
6. **§2 and §3, minor.** Give the reason for "one variable exceeds X^{ε/2}" (|a+b| or |b−16a| ≥ g). Note `(a,g)=1` for
   the integrality of f.
7. **§0, Triage and Review.** Change Triage to "BARRIER-SCOPED (§§1–4); METHOD-CX (§§5–7), merge with UNLOCK's FRONTIER
   §6 line". Update Review to cite this file and its siblings.
