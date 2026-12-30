# Hostile review D of z133 TENSOR §10 (`f0cc18dc8`)

Reviewer: Claude Opus (side agent z133-rtensord), cross-lab review of Astra-authored work.
Object: `git show f0cc18dc8:notes/z133/TENSOR.md`; the diff `4fa180a40..f0cc18dc8` touches only that note (§0 Result §10 and
Triage lines, the DIRECT pointer after §9, and the new §10). No scripts or data were added.

**Verdict: ACCEPT-WITH-FIXES.** §10's construction is correct at the note's level of rigour. I found no error in the
group theory, the counts or the parameter interfaces. Its claims are scoped correctly: a limitation of *abstract*
hypotheses for the fixed-P rule (3), not an obstruction for actual banks, for §9's reduction or for DIRECT §6. The fixes
are about wording and placement: say where §10 bites (a multiplicity threshold), say that it is consistent with §§7–9,
list its inputs, and correct one misattributed sentence. Nothing here is a CLAIMED proof, and I found no major flaw.

Triage: I agree with **METHOD-CX** (a FRONTIER §6 line, merged with any existing "fixed label / abstract bank
hypotheses" root cause). No STATUS delta.

## 1. Coverage

* **Hand-checked line by line:** the §0 additions; §10 in full (the first paragraph and the whole proof); the DIRECT
  paragraph after §9. I checked it against DIRECT §6–6.2 at `68806a906`.
* **Spot-checked:** KIT `64dabdfcc` §1 for the banks outcome, P, Q and the overlap shape (1). CUT §2 for the size of P's
  prime factors: products of primes near `(w^1.2)^{20}` and `(w^1.2)^{40}`, so each prime is `<Z=exp(w^1.1)` and P is a
  product of distinct primes.
* **Not re-reviewed:** §§1–9, which are covered by REVIEW_TENSOR_OPUS, _OPUSB and _OPUSC. I did not audit §3's (4) again;
  I only rechecked how §10 applies it. I did not check DIRECT §6's own proof, the classical sieve and GRH inputs, or
  whether actual banks can be realized.
* **Computations** (scratch `mktemp -d`, uv/sympy, `ulimit -v 2000000`, `timeout 45`, one process):
  1. *Group lemma, exhaustive.* For all 25 primes `z<260` with `4|z−1`, let `r=2^{v₂(z−1)}`, so `z≡1+r mod 2r`. Then:
     * exactly `2(z−1)/r` units have order not divisible by 4;
     * for every r-th power P and every c with `4|ord c`, `P c^k ≢ −1` for all odd k.

     All passed.
  2. *Actual primes.* Take `z₁=97` (r=32) and `z₂=353` (r=32), and the prime `P=12611`, an r-th power at both. Take 14
     actual primes in one class mod `97·353` whose order at each z is divisible by 4. None of their `2^13` odd subsets,
     multiplied by P, is `≡−1` mod `z₁` or `z₂`. Passed.
  3. *Asymptotic scales, in logs.*
     * `log M ≤ t log(4n) = (.05+o(1))l`, so `nM ≤ X^.06`.
     * The existence count `n/(r φ(2r) log n)` exceeds t only once `w^1.2 ≳ 5w+O(log w)`, i.e. `w ≳ 3000`. That is
       fine for "sufficiently large", but numerically vacuous, as in KIT.
     * The excess factor `l/(log n log Z)=e^w/w^{2.3}→∞`.
     * `n/(t log Z)→∞`, which is what the pair-intersection step needs.

## 2. Line-by-line check of the §10 proof

* **Choice of t, r, z.** If r is a power of two and `z≡1+r mod 2r`, then `v₂(z−1)=v₂(r)` exactly. The r-th powers mod z
  then form the subgroup of odd order `(z−1)/r`, so P has odd order and `−1/P` has 2-part exactly 2. ✓
* **Existence of t such z (GRH, via §3).**
  * For z with `r|z−1`, the indicator that P is an r-th power is `r⁻¹∑_{θ^r=1}θ(P)`. ✓
  * Main term `≍n/(rφ(2r))=n/r²`, with `r≤2t²≈.005 l²/w^{2.4}=n^{o(1)}`. ✓
  * For `s|r`, `s>1`: at a prime `q|P`, q is unramified in `K=ℚ(ζ_s)` and `v_q(P)=1`. So `K(P^{1/s})/K` is totally
    ramified above q, and the twist (conductor dividing 2r, a power of 2) is unramified at q. Hence the faithful twisted
    character is nonprincipal. ✓
  * (4)'s side conditions: `s≤r≪l²≤2n^{1/4}`; `U=n≥Z`; no omitted degree-one prime lies in `(2n,4n)`, since
    `2rP`'s primes are `<Z<2n`. ✓
  * The error `r⁻¹∑_{s|r}√n s V^4·(log C+d)`-type is `n^{1/2+o(1)}`, against main `n^{1−o(1)}`. ✓
  * Entanglement check (not in the note, but needed for the main term to be the claimed one): `ζ_{2r}∉K_r(P^{1/r})`.
    Otherwise `ℚ(ζ_{2r})` would contain a field ramified at odd primes of P. This is consistent with the argument.
* **Removing bad q.** Exactly `2/r` of the unit classes mod z have order not divisible by 4 (replayed). Over t primes z
  the loss is `≤2t/r+o(1)≤2/t+o(1)` of all primes in the Q-dyad, hence `o(1)` relative to a pool of fixed positive
  density. The GRH error is `t·(8n/r)·√Q log²` ≪ `Q/log Q`. ✓

  Note: for `z≈4n` with `log n=(log l)^{1.2}`, Siegel–Walfisz does not apply (`z>l^A`), so GRH is genuinely used. It is
  covered by the note-wide label.
* **Partition.** Classes mod `M=∏z` number `≤M≤X^{.05+o(1)}`, and the remainders total `≤nM≤X^.06`, against a pool of
  `X^{1−o(1)}`. ✓

  Within one class `c` mod M, an odd subset of size k gives `P c^k` at each z. Since `c^k` (k odd) keeps a 2-part `≥4`,
  `P c^k≠−1`, because `c^k≠−1/P`. So every odd subset misses `−1` mod every `B` with `z|B`. ✓ (The bank primes are
  `>z`, so they are units.)
* **Counting B.** Write `B=zy` with y Z-rough in a unit class mod P₀. The primes of P₀ are `≈w^40<Z<z`, so z is a unit
  mod P₀, and a unit class mod P₀ makes y coprime to P₀ automatically. The lower linear sieve in dimension 1, with level
  `Y^.2` and sifting range Z, has `s→∞`, giving `≫Y/(P₀ z log Z)`. ✓

  Pairs cost `t²(Y/(4P₀n²)+1)`; against `tY/(P₀ n log Z)`, this needs `t log Z≪n`, which holds. ✓ Summing gives (10)
  and (10)·`D₀/P₀`. ✓
* **First paragraph (budget of §9).** At a prime `v≍Y`, #bad `≲U K/J`, where:
  * `K≈h log X/log Y` is the number of prime divisors `>Y` of a difference;
  * `J≤n/h`;
  * `M≥Y` forces `h≳log Y`.

  So the budget is `Y·polylog/n > Y/n`. ✓ It is correctly labelled as an explanation of a loss in the estimate, not as a
  lower bound.
* **Consistency with the rest of the note** (checked, not stated in §10):
  * §7's absolute bound `Y Z^{−1/6+o(1)}`. Every B divisible by a selected z carries a near character: the Legendre
    symbol mod z, with `ε=(c/z)`. This is fine, since (10) `=Y n^{−1+o(1)}` and `Z^{1/6}≪n`.
  * (7) at `U≈n`: t is far below `n^{5/6}`.
  * §9's `Y n^{−1+o(1)}` exceptions: (10) is itself `Y n^{−1+o(1)}`, and `d_*=z≤n^55` is exactly §9's residual.
  * (9)'s budget `(D₀Y/P₀)Z^{−.12}`: (10)·`D₀/P₀` is far smaller.

  No contradiction.
* **The DIRECT paragraph.** The claim that DIRECT §6 is "not affected by the example" is true, for two separate
  reasons:
  1. DIRECT varies the tag factor. By DIRECT §6.1, even tag products cover every unit mod every Z-rough `d≤n^55` avoiding
     ℰ, including `d=z`, so the class-trap at z is broken.
  2. DIRECT only claims multiplicity `≤n^{1−δ}`, below where (10) could bite (§3 F1).

  A fixed-P analogue built on DIRECT would have to make all ~`w^{1.2}log w` tag primes r-th powers at t primes `z≈n`.
  The density `r^{−#tags}=n^{−Θ(w log w)}` rules this out in `(2n,4n)`.

## 3. Challenges and debate

* **"This exceeds Y/n"** is true but easy to misread as being in tension with §9. (10) equals `(Y/n)·e^w/w^{2.3}`, which is
  `Y n^{−1+o(1)}`. The example therefore shows only that the `o(1)` in §9's exponent cannot be removed by abstract
  hypotheses for fixed-P labels. It says nothing about any `n^{1−δ}` statement.
* **Where it matters.** Divide the restricted count (10)·`D₀/P₀` into §8's incidence count (8), `≫YD₀/(P₀ l²)`. The
  fixed-P route with these abstract hypotheses then cannot handle a multiplicity cutoff above about
  `I* ≍ n w^{2.3}/l³ = n^{1−o(1)}`. This pins the real content of §10: it is relevant only to an earlier mass sitting at
  multiplicity `≳n^{1−o(1)}`, between DIRECT's `n^{1−δ}` and the crude `L/l`.
* **Distance from actual banks.** An actual bank is a set of prime factors of the single integer `b²+4pg`. In a random
  model, the chance that all its n primes fall into one class mod each of the t primes z (or more generally that their
  odd products avoid `−1/P` mod z) is about `n^{−t(n−1)}=exp(−Ω(nl))`, against `≤X=e^l` choices of b. So §10 says nothing
  about actual banks, as the note states. What it does show is that any proof must use the common-b structure, or vary
  the labels as DIRECT does. Disjointness, overlap and density alone are not enough.
* **Satisfies KIT (1)'s abstract shape.** The example's banks satisfy KIT (1) with `D=1` (disjoint) and `∑|A_i|≫N`. So
  §10 covers exactly KIT's banks interface minus the common b. It is worth saying so explicitly.
* "Summing such charges over many disjoint banks does not itself help: different differences can have common prime
  divisors" is a heuristic remark with no proof. It should be labelled Assessment.

## 4. Fixes, by location

* **F1 (§0 Result §10 and §10, after (10)).** State that (10) is `Y n^{−1+o(1)}`, consistent with §7, §9 and (9). Pin the
  multiplicity threshold `I*≍n w^{2.3}/l³` above which the abstract example blocks the fixed-P route. *(required:
  prevents misreading as a conflict with §9 or DIRECT)*
* **F2 (§0 Label/Scope).** Scope currently lists the lower linear sieve and Mertens for §§7–8 only. Add §10 (lower
  linear sieve, Mertens, Dirichlet GRH for primes mod `z≈n` and mod `2r`, and §3's Kummer/Hecke bound applied to P).
  Note that §10 is conditional like the rest; no unconditional version is claimed. *(required, small)*
* **F3 (§10 proof, "2-part … exactly 2, since `v₂(z−1)=v₂(r)` and P has odd order").** The 2-part claim follows from P
  having odd order, which uses `r|z−1` and `(z−1)/r` odd. The exact valuation is what gives the `2/r` density in the next
  sentence. Reword. *(minor)*
* **F4 (§10 proof, existence).** Add the one-line non-entanglement remark (`ζ_{2r}∉ℚ(ζ_r,P^{1/r})` for `P>1` odd
  squarefree), or note that the s-sum with twists mod `2r` already handles it. It is implicitly covered by the
  nontriviality argument; making it explicit forestalls a reader's doubt about the main term. *(minor)*
* **F5 (§10 first paragraph, last sentence).** Label "Summing … does not itself help" as Assessment. *(minor)*
* **F6 (DIRECT paragraph after §9).** Give the reason why DIRECT is unaffected: tag even products cover mod
  `d≤n^55` (DIRECT §6.1), and the multiplicity is `≤n^{1−δ}`. *(recommended)*
* **F7 (§10 statement).** Mention that the banks satisfy KIT (1) with `D=1`. *(recommended)*

No change to labels beyond these. METHOD-CX is correct, and there is no STATUS delta.
