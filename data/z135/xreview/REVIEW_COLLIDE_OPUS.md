# Hostile cross-lab review: z135 COLLIDE (`notes/z135/COLLIDE.md` @ 99d664af3)

Reviewer: Claude Opus (side agent z135-rcollide). Author lab: GPT/Astra. Scope: the whole note at 99d664af3. The
commit f5a0ead89..99d664af3 adds **only the note**: there are no scripts or data to replay.

**Verdict: ACCEPT-WITH-FIXES (minor).** No CLAIMED proof, and I found no major flaw. All main deductions check out. One
local argument is wrong, but its conclusion still holds. The numerics are correct, but nothing in the repo replays them.
Triage BARRIER-SCOPED, with STATUS delta none: agreed. At most one FRONTIER §6 line, merged with the SUMPROD/VEER
incidence near-miss line.

## What was checked, line by line (by hand)
* **§1 set-up.** For X, Y and S the identities `4/p = 1/first + R/budget` hold. For `w=a/c` with `a+c=tR` and `ac|Z`, the
  remaining two denominators are `t·N/a` and `t·N/c`. This matches VEER §6 (b=1), and the budgets are coprime to R.
* **(1) ⇒ hit.** `rs/M ≡ −1` and `B(rs/M) | B(r)B(s)B(M)`. OK.
* **§2 Theorem.**
  * The `2^u ≤ m` bound uses maximal support. The peeling partition gives blocks that are intrinsically minimal.
  * The products of the four cells in the crossing rule (`a, σ/a, τ/a, −a/(στ)`) are correct.
  * The union argument has two cases. After cancelling common slots, either the two sides collide outside the signs
    (then use the §2 pair), or both sides are signs. In the second case a residual meets a block in a nonempty
    *proper* subset, because it lies inside a proper subset of that block, so the crossing rule applies. Hence
    `∏(2^{k_i}−1) ≤ m`.
  * The bound `2^k−1 ≥ 3^{k/2}` holds, and `n = u+Σk_i` gives (3). OK.
* **§3 bound (4).** The case analysis of projected collisions is complete. The only surviving collisions are
  complementary pairs with `a²=1`, and each such class receives at most 2 subsets, which gives `2^k ≤ h+2^{ω−1}`.
  * **Equality exclusion.** The toggling/coset-parity argument is correct (h is odd), and so is the matching argument
    for an outside slot (complement trick).
  * **Mersenne case.** `R=2^{k+1}−1`, `R≡7 (8)` puts 2 in X and Y, and the order of 2 is `k+1 < h`. OK.
  * **Subbudget contrast** (weights `2^i`, hit only all-aligned): OK.
* **§4.**
  * The equivalence of (5) with hits in proper quotients is correct (cyclic G, with h odd).
  * The trivial-stabiliser step is correct: a nontrivial stabiliser not containing `−1` has odd order, so it contains
    some C_l, and then `−1 = (−t_l)t_l^{-1} ∈ T`.
  * Multi-set Kneser gives `|T(A)| ≥ 1+S`.
  * **Equality case.** Adding `{−1,0,1}` to a proper non-interval gains ≥3: at least two gaps, one of length ≥3. A
    symmetric interval containing 0 is `[−j,j]`. A sum of such intervals with `Σ2j_i=|L|−2` misses exactly the
    involution. OK.
  * **Sharp one-slot form.** The non-square `c` has order `d≥6`. Off `⟨c⟩` there are ≥6 elements. On `⟨c⟩`, three
    radius-1 arcs with centre gaps ≥2 cover `3+Σmin(g_i−1,2) ≥ 6` points. OK.
* **§5.**
  * **Root/M sizes.** `|j|` and `h−2|j|` with the sign of M opposite give `M ≡ g^{h+2j} = −g^{2j}`. One root and M
    leave `|j|−1` slots; (1) needs h slots.
  * **(5) is attained.** `g^{h+2h/l}` lies in `[−(h−1),h−1]`.
  * **Dickson construction**, checked step by step:
    * Parities: X has h−2 odd-length ±1 sums, which reach every odd class except h. That exception is excluded by
      avoiding `g=−4`. Y has h−1 sums, which reach every even class.
    * The S-miss counts `τ(F²)` against `φ(q−1)`, with the small-sum bound `F+1<q`.
    * Prefix cofactors are `≡1 mod k` because `k(k+1) | W`.
    * The 2-adic oddness comes from `p≡1, q≡3 (8)`.
    * Admissibility at primes dividing W, at the `q_i` (avoid `−k` and `−1/k`), at planted primes (exact valuation plus
      the determinant bound, including `q_i²−1` between X and Y at the same level), and at primes above D.
    * The fresh solubility level `d | p+R_*`.

    All OK. The stated non-claim (hits between the prefix and the chosen levels) is correctly scoped.
* **§6.**
  * The bound of 3 per class is correct (r=c, s=c′, M=H·c″c‴). On (6): the injectivity argument (doubling a
    ±1-relation, then two like-oriented singletons plus the reserved hit, then §2) is correct, as is
    `d ≤ (3/2)log₂(d+1)` for d=2,3.
  * **Example.** `|Σe_j4^j| ≤ 4^d−1 < h`, then reduce mod 4, which forces the coefficients a=b and m=2a, at a cost of
    4|a| > 3. The opposite-roots branch goes through `r²/M`, with coefficients at most 3. 3/2 is attained
    asymptotically. OK.
  * **Conditional full budgets.**
    * `ord_R(4) ≥ log₄(R+1)` gives `e < 4^d` for `R>255`.
    * A generator u with `u^e=1/4` exists, by surjectivity of units mod h onto units mod h/e.
    * The balanced base-4 digits `c_j=2δ_j−3` are correct.
    * The two minus signs cancel.
    * `x/p ≡ 1/4` and `y ≡ 1/4`.
    * Three Dickson forms are admissible (`R≡1 (105)` and `R≡3 (8)` give units at 2,3,5,7 and R). OK.
* **§7.**
  * `2^{h−1} ≤ Z ≤ p²R` gives `R ≪ log p` for prime powers. Note that R is unbounded in Y and S, so absorbing `log R`
    is needed and is legitimate.
  * For squarefree selections, `n! ≤ Z` gives the `log p/log log p` bound.
  * F1 is correct: Jacobi reciprocity gives `(−R/l)=(l/R)`, and a factor 2 needs `R≡7 (8)`.
  * Spot cases:
    * 409: X at R=7, x=104, `r=1/2≡4, s=4, M=1/409≡5≡−16`, cost `8·409 | 409·104`.
    * 2521: Y at R=15 is 9454 = 2·29·163, and `29≡−1`.
    * 3361: x=841=29².

    All OK.

## Independent replay
Scratch `mktemp -d`, uv, `ulimit -v 2e6`, one process, under 2 min in total; scripts not committed.
* **§3 cell** (p=1961163121, R=43):
  * p≡1 (840); p is prime by trial division to 44285.
  * `x = 29·67·167·1511`, all prime.
  * 3 has order 42; the logs are `41,41,40,4,28`.
  * FC holds and a hit exists.
  * Exhaustive `7^5` search: **0** solutions of (1), and **0** for the opposite-root variant.
* **§4 cell** (R=211):
  * The product of the 17 listed primes gives exactly the displayed p, and p≡1 (840).
  * All slots are prime and distinct; 149 has order 210.
  * The exponents are exactly as displayed.
  * `|T|=196`; the missing exponents are exactly those `≡±2 mod 30`. All odd exponents are present (so (5) holds and
    there is a hit).
  * The explicit `r=199, s=2309, M=197·23·p·593` works (exponents 90/90/75).
  * The Pocklington certificate replays fully: `P|p−1`, `P²>p`, the factorisation of `P−1` is exact and its factors
    are prime by trial division, and the base-5 and base-2 conditions hold.
* **§6 example**, d=2, at R ∈ {47,59,67,71,79,83,103,107,127}: a hit exists, and an exhaustive search finds 0
  solutions of (1) and 0 opposite-root solutions.
* **§5 extremal**, R ∈ {11,19,23}: `|T|=2h−1`, no hit. At R=11, (1) is absent and appears after one extra `g` slot.
* **Stress test of Theorem (3).** 530 random hit-bearing multisets with n = ⌊threshold⌋+1, few directions, at R ∈
  {7,11,15,19,23,27,31}. An exact DP over (r,s,M) triples found (1) in **every** case.

**Not checked:**
* Dickson admissibility beyond the hand argument (no instance was built).
* §5/§6 Dirichlet plantings (no instance).
* §6 at d≥3 numerically.
* The CAT4 §9 and SUMPROD cross-references beyond the PC/FC definitions.
* The literature and priority: the note claims none.

## Required fixes (all minor)
1. **§3, "Nor do opposite nontrivial roots help".** The parenthetical "since M must be negative in quadratic
   character, it must use this slot" is wrong. With `s≡−r`, `rs/M≡−1` gives `M≡r²`, which is a **square**. The only
   free slot has odd log (a non-square), so M=1 is forced, and then `r≡±1`. That is already a contradiction; the
   mod-21 check is redundant but true (log 10 and log 11 are absent). Replace the parenthetical with this parity
   argument.
2. **§0 Label / reproducibility.** The finite cells in §3 and §4, including the 56-digit Pocklington certificate, are
   exact computations. They should be labelled CERTIFIED, with a replay script (e.g.
   `scripts/z135_collide_check.py`: the factorisations, the logs, `|T|`, the exhaustive (1) search at R=43, and
   Pocklington). At present §0 says only "PROVED elementary", and the commit has no script, which goes against the
   AGENTS §2 note format.
3. **Wording.**
   * §5: "exactly h ordinary divisor classes (PC is strict)" should say "PC fails by exactly one (h classes, PC
     needs >h)".
   * §6: define "hard primes" (the shift has a hit but no (1)).
   * §5: "soluble" should say "ES(p) solved at the fresh level R_*".
   * §7 F2/F3–4: give pointers for "8/131, 8/241" and "Type II at 4545".
4. **Optional, §0 Result.** Add "distinct roots on squarefree selections". The bare count of "prime occurrences" allows
   `r=s` in ℚ, as §2 itself notes.

## Substance and triage
The §2 conversion (dense hit ⇒ two-root payment, at logarithmic threshold, with order sharp by §6) is a clean, correct
structural lemma. §4 repackages SUMPROD P2/Kneser with actual quotient probes. §5 shows that the extra two-root demand
costs at most one slot at the extremal miss. None of this addresses whether a hit is supplied at every prime: §7 scopes
that honestly, and the §§5–6 constructions choose p last. So the two-root reformulation is neither an obstruction nor
progress toward ES. Triage BARRIER-SCOPED (or NULL) is right, and nothing goes to STATUS.
