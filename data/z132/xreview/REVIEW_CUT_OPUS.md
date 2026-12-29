# Hostile cross-lab review: z132 CUT §1 (Opus)

Reviewed: `notes/z132/CUT.md` at `f28d2ba4b`, §0 and §1 (the whole note; diff `471e59584..f28d2ba4b` touches only this file, with no scripts or data).
Reviewer: Claude Opus (cross-lab review of Astra work). Scope as tasked: the §1 high-concentration lemma, both algebraic and
combinatorial (the hash/collision step, exceptions, Kneser, exact transfer and locks), plus §0 labels and scope. No later claims.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §1. Every deduction checks line by line, given the
cited inputs. The fixes are about scope and framing: the note does not say how close §1 is to CHARGE §4, and it does not
say how rare its hypothesis is. **Triage NULL agreed. STATUS delta none agreed.** No CLAIMED proof, no major flaw.

## 1. Line-by-line check

**Transfer algebra (2).** All of the following verified by hand.
* `m≡−1 mod 4g` gives `g|H`. For g=2, m≡7 mod 8, so H is even.
* m is odd and `16H²≡1 mod m`, so `4g(p+4H²b²/g)≡4gp+b²=F≡0`. Hence `m|p+4H²b²/g`.
* p≡1 mod 8 in all six classes, and the added term `4H²b²/g` is ≡0 mod 4. So both numerators are ≡1 mod 4. With t, m ≡3 mod 4
  this gives k₀, k₁ ≡3 mod 4.
* At k₁: `m x₁=pH+H²b²/g=H(p+Hb²/g)` and `(m,H)=1`, so `x₁=HV` with `mV=p+(H/g)b²`. A common prime of b and V divides p,
  impossible as b<p. With `U=(H/g)b` this gives `D=(U,x₁/g)=(H/g)(b,V)=H/g`, `W=b`, displayed credit `gD=H` and price `Hb`.
  The lock needs `g|x₁` and g squarefree; both hold.
* At k₀: `t x₀=p(t+1)/4+H²`, so `d₀|p(t+1)/4`. Also `(d₀,p)=1` because `H<p`. Hence `d₀|(t+1)/4`.
  * **The old gcd, sharper:** `(H,(t+1)/4)` divides `t x₀` and is coprime to t, so it divides x₀. Hence **`d₀=(H,(t+1)/4)` exactly**.
  * Unlike CHARGE §§2,4, nothing forces `d₀=1`. The note handles this correctly: old credit d₀, old debt `H/d₀≥exp(l^8/4)`,
    since `log d₀≤0.08l+O(1)`.
  * Other minimizers at k₀ (CHARGE §3: `G=s²`, `s|d₀`) have credit `s d₀` and price `sH≥H`. So "the price H" means the
    least price among the old minimizers. That is fine, but worth one clause.
* `t|p+4H²`: from `4H≡±2√(−p)`. At most one orientation of `−1±2√(−p)` is ≡0 mod t (the two sum to −2), namely when
  `t|4p+1`. The phrase "using either unit orientation" is ambiguous here (fix 3).
* The CHARGE §3 lock hypotheses hold.
  * `(R,k)=1` is automatic, since a common prime would divide p.
  * `W>1` holds at both levels.
  * Condition (2): at k₁, `x/k≈m/4`, `R≤H²b²`, `W=b`, so both left sides are `exp(O(l^8))=p^{o(1)}`, while `k₁≥p exp(−O(l^8))`.
    At k₀, the larger side is `≈4t²H^8`. This needs `l^8=10^24(log L)^8=o(L)`, which holds.
  * Directness: `0<k<p` holds trivially.

**The large-multiplicity hypothesis and the products.**
* Every q is `>32X^.9>X^.1≥P` and `>2T₀≥t`. So m is P times a squarefree product of q's that are distinct and coprime to P,
  hence `m|F`. All products are units mod t, given `t∤P`.
* All q share one residue mod 4g, because `Pq≡−1`. The group `(ℤ/8)^×` has exponent 2, so an odd product of q's is ≡q,
  and `m≡−1 mod 4g`.
* Parity: the initial group is odd, the blocks are even, and `{1,q₁q₂}` adds 0 or 2, so the total is odd. Bad blocks
  contribute 1 (implicit in the note; harmless).
* Prime budget: `2+⌈l^5⌉⌈2l⌉+l^7/2≤⌈l^7⌉` for large l. This is implicit; one line would help.
* Size of H: `log H≥(l^7/2−2)·0.9l≥l^8/3` and `log H≤(l^7/2+O(l^6))(l+4.2)+0.1l<2l^8`. Both hold.

**Selection of t (3).**
* By reciprocity, `(−p/t)=1` with t≡3 mod 4 becomes `(t/p)=−1`. Likewise `(q₁q₂/t)` with t≡3 mod 4 becomes a character of t
  modulo `q₁q₂`, up to a sign fixed by `q₁q₂ mod 4`.
* The conductors 4, p and `q₁q₂` are pairwise coprime and coprime to any odd a with prime factors `≤l^5<q₁,q₂,p`. So every
  nonempty twist is nonprincipal, as the note says.
* The modulus is at most `4pq₁q₂a`, with log `O(L)`. The GRH error is `O(√T₀L²)=O(L^42)` per a. Summed over `a≤L` this is
  `O(L^44)`, against a main term `≫L^80/(l log l)`.
* Sieve: dimension 1, densities `1/(r−1)`, `V(l^5)≍1/log l`, level `L`, `s=log L/(5log l)→∞`. The lower fundamental lemma
  applies.
* `(t−1)/2` is automatically odd. `t∤P` deletes at most `log P/log T₀≤1.25+o(1)` primes, even fewer than the note's O(l).
* The count `≫T₀/(l log l)` is right, using `log T₀=0.08l`.
* Since `t−1≡2 mod 4` and `(t−1)/2` is `l^5`-rough, every subgroup of index >2 has index `>l^5`. Correct.

**Hash/collision step.**
* N: `N=2^{⌈2l⌉−1}≥e^{1.386l}/2>e^{0.16l}=T₀²`. The products are distinct, with `log≤(2l+1)(l+4.2)=O(l²)`.
* Divisors of differences: for `A≠B`, at most `O(l²)/(0.08l)=O(l)` primes `>T₀` divide `A−B`.
* Expected collisions: averaged over uniform `t∈S`, this gives `N+O(N²l·l log l/T₀)`. Correct.
* Cauchy plus Markov: `Pr[block bad]≤T₀/(Nl^4)+O(log l/l²)=o(1)`, uniformly over blocks. Linearity of expectation then gives
  a t with at least half the blocks good. As the note says, no joint control of the blocks is needed.

**Kneser.**
* I used the multi-summand form `|A₁⋯A_n|≥Σ|A_iJ|−(n−1)|J|≥|J|+Σ(|A_i|−|J|)`, where J is the stabilizer of the product set.
* If the index of J exceeds 2, then `|J|<2T₀/l^5`. With `n≥l^5/2` good blocks, the sum is
  `≥(l^5/2)(T₀/l^4−2T₀/l^5)=lT₀/2−T₀>2T₀≥t−1`. That is a contradiction.
* Index 1 means the product set is everything. Index 2 means `J=`(the squares), the unique index-2 subgroup of the cyclic
  group. Then the product set contains a coset of J, and `{1,q₁q₂}` with `(q₁q₂/t)=−1` supplies the other coset.
* Translating by P and the initial group (all units) gives every unit class. Correct.

**Labels, screens, scope.**
* F1 is correct. At an odd square, `(−p/t)=−1` for every t≡3 mod 4, so (3) is empty.
* F3 is correct. Primality is used in `(d₀,p)=1`, `(b,V)=1`, `(R,k)=1` and the characters.
* F2 and F4 are correct as stated.
* The closing MICRO §5 remark is consistent with MICRO §5 as written. For g=1 and 4|b, `F=4N_b` with `z=b/4`, and `m≡−1 mod b=4gz`.
* Label omission: quadratic reciprocity is used to make (3) Dirichlet-character conditions in t. RANK lists it; CUT does not.

## 2. Substantive challenges (why the fixes)

**(a) This is CHARGE §4's transfer template in a different regime.** The pair (2) is, at g=1, exactly CHARGE §4 (4):
* old level `(p+4H²)/t` with `G=1,u=H`;
* new level `(p+4H²b²)/m` with `m=4H−1`, credit H and debt b;
* both levels locked by CHARGE §3.

CUT cites only CHARGE §3. What is new:
* g=2 is allowed;
* `d₀>1` is allowed;
* m comes from hypothesized actual divisors of a prescribed `F=b²+4pg`, not from root sampling;
* hence the ratio regime: the new debt b is polylogarithmic (`≍L^1000`), and the drop is superpolynomial **in b**.

In absolute terms the drop factor is `exp(Θ(l^8))=exp(O((log log p)^8))`. That is far **smaller** than the unconditional
`exp(c log p/log log p)` drop of CHARGE §4, available at every large hard p. A reader of §0, "a factor exceeding every
fixed power of b", may think this is a stronger drop. It is a different normalization, and §0 should say so.

**(b) The hypothesis is heuristically very rare.** Model `F≈8p` as a random integer. Each split q in a dyad near
`X^{.9..1}` divides F with density ≈1/q, so the expected number of qualifying q in one dyad is `λ≈0.4/l`.
* Probability per `(b,g,dyad)`: `≈λ^K/K!` at `K=l^7`, that is `exp(−(8+o(1))l^7 log l)`.
* Trials at fixed p: there are at most `2X·X^.1=e^{1.1l+O(1)}` choices of `(b,g,P)`.
* So at fixed p the hypothesis heuristically holds with probability `exp(−(8+o(1))l^7log l)`, with
  `l^7=10^21(log log p)^7`. On this heuristic it holds on an infinite but density-zero set of primes, and at no p in any
  conceivable computational range.

The note honestly says "not a claim that such concentrations occur". It should still record this order of magnitude, so
that §1 is not read as near-generic.

**(c) CUT does not reach MICRO's high-multiplicity alternative.**
* MICRO §5's open alternative concerns `Q_b>l^.053` distinct q **counted over all P combined**.
* CUT needs `⌈l^7⌉` distinct q **at one fixed P**. Pigeonholing over P gives nothing comparable.
* CUT's closing sentence half-says this ("unlike MICRO §2"). Given the lane order (MICRO → CUT), the non-implication should
  be stated explicitly.

**(d) Robustness.** Proving the existence of t is the only analytic step, and it is the weakest point only in the sense
that it relies on GRH: polylogarithmic t constrained by a character mod p. The combinatorics have slack everywhere. In
particular `l^7` primes is massive overkill for coverage alone, which needs only ≈`0.115l` subset bits. The `l^7` comes from
wanting `log H/l→∞` together with simple blocks, so a weaker hypothesis is probably available. That is not a defect.

## 3. Required fixes (by location)
1. **§0 Result, or the end of §1:** state that (2) is CHARGE §4's transfer (4), extended to g=2 and `d₀>1`, with m drawn
   from given divisors of F. Also state that the absolute drop `exp(Θ((log log p)^8))` is much smaller than CHARGE §4's
   `exp(c log p/log log p)`, and that "every fixed power of b" refers to the polylogarithmic new debt b.
2. **§0 Scope:** add that (1) is heuristically rare: probability `exp(−(8+o(1))l^7log l)` per p on a random-F model.
   Also add that (1) is **not** implied by failure of MICRO (M), because of the `l^.053` threshold over all P.
3. **§1, "using either unit orientation":** replace with "in an orientation where `−1±2√(−p)` is a unit (at most one fails,
   when `t|4p+1`)".
4. **§0 Label:** add quadratic reciprocity.

Recommended, not required:
* note that `d₀=(H,(t+1)/4)` exactly;
* note that the displayed old minimizer has the least price among the old minimizers, since the others have price `sH`;
* add a one-line prime-budget count;
* change "the first minimum costs" to "the first minimum debt is".

## 4. Replays (scratch `mktemp -d`, uv + sympy, `ulimit -v 2000000`, each under 2 s)
* **Transfer toy.** Random primes p in the six classes mod 840, in `[10^8,3·10^10]` (400 cases) and in `[10^12,10^14]`
  (250 cases).
  * Setup: g∈{1,2}, small b, m an odd divisor of `b²+4pg` with `m≡−1 mod 4g`.
  * Asserted in all 650 cases: integrality, `k₁≡3 mod 4`, `0<k₁<p`, `x₁=HV`, `(b,V)=1`, `D=H/g`.
  * Brute-force exact minimum over all G|x, d|x/G and debts up to W, both types. The minimum was b in all **149** k₁
    instances where CHARGE (2) held (36 with g=2). Every minimizer was Type II with credit divisible by H, and (g, credit H)
    was attained.
  * k₀ for every prime `t≡3 mod 4`, t<500, dividing `p+4H²`: `d₀|(t+1)/4` was asserted in all cases (160 with `d₀>1`).
    In all **78** lock instances the exact minimum was `H/d₀`, attained with credit d₀ (at least 28 with `d₀>1`; the first run did not record this split).
  * No failures. Off the lock, k₁'s minimum still equalled b in 499 of 501 cases; this was not needed.
* **Kneser toy.** 22 trials, `t<400`, t≡3 mod 4 with `(t−1)/2` prime: three blocks of six primes near `10^6`, even-subset
  products, plus `{1,q₁q₂}` nonsquare. Every trial gave stabilizer index ≤2 and full unit coverage. This is only a sanity
  check: at this size, index >2 is degenerate.

## 5. Coverage pinned
**Checked:**
* all of §1, by hand line by line;
* the §0 label, scope and screens;
* the exact interface with CHARGE §3 at `a0563abc2` (I reread its proof, including the implicit `(R,k)=1`);
* consistency of the closing remark with MICRO §5 as written.

**Not checked:**
* independent proofs of the GRH prime-character estimate, the fundamental lemma or Kneser's theorem (standard statements
  assumed);
* the cited Dirichlet-GRH Lean report;
* CHARGE §3 beyond rereading it and the toys;
* MICRO §§2–5 themselves, including the Elsholtz–Tao identity;
* numerical tests at the asymptotic scale (impossible);
* the heuristic in §2(b) beyond the calculation shown;
* onset and priority.
