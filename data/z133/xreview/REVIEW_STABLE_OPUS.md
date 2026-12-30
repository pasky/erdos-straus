# Cross-lab hostile review: z133 STABLE (Opus)

Target: `b6ba9dc87:notes/z133/STABLE.md`. The diff `64dabdfcc..b6ba9dc87` touches only this note (115 lines, no scripts or
data). The reviewer is Claude Opus; the author is Astra.

## Verdict

**REJECT as stated.** The arbitrary-R theorem is unproved for R ≥ 2. A restricted version with **R = 1** is correct
as far as I checked and would be **ACCEPT-WITH-FIXES**.

* **Triage.** It stays NULL. Add one METHOD-CX line, for the root cause in §A below.
* **CLAIMED proof?** No. Nothing here bears on ES at p. The parent was alerted early about the flaw.

## A. Major flaw: the §4 recursion drops a factor B (fatal for R ≥ 2)

§4 asserts `U_i ≪ L 2^{−n} + L^{3+o(1)} U_{i+1}`, with `U_i` the number of discarded states normalised by `K_i/B`. The
argument the note gives yields a bound that is weaker by a factor B:

1. A full-span parent at i that fails retention has `≫ K_{i+1}/(B K_i L³)` discarded children, by (5) with `q=k_i`. The
   `1/B` comes from `B|c`.
2. Each child has at most `L^{o(1)}` (parent, type, g, root) preimages (§3, inverse bound). This is a correct pointwise
   bound.
3. There are `U_{i+1}·K_{i+1}/B` discarded children.

Hence

    #failing parents ≤ U_{i+1}(K_{i+1}/B)·L^{o(1)} · (B K_i L³/K_{i+1}) = U_{i+1} K_i L^{3+o(1)},

which, normalised by `K_i/B`, gives **`U_i ≪ L 2^{−n} + B·L^{3+o(1)}·U_{i+1}`**.

**Why the factor matters.** B is not `L^{o(1)}`. It is the product of Q and n primes from `(L²⁰,2L²⁰]`, with
`n=⌈100(R+1)w⌉`, so `B ≥ L^{20n} = exp(2000(R+1)w²)`. Meanwhile `2^{−n} = L^{−69.3(R+1)}`. So already
`U_{R−2} ≪ L 2^{−n} + B L^{4+o(1)} 2^{−n}`, and the second term is `≫ 1`. The bound is vacuous: the trivial bound is
`U ≪ L^{−3}`.

**This is structural, not a typo.**
* Average in-degree:
  * edges ≈ `(K_i/B)·L^{o(1)}·K_{i+1}/(B K_i) = L^{o(1)} K_{i+1}/B²`;
  * children ≈ `K_{i+1}/B`;
  * so the mean in-degree is about `1/B` up to L-powers, while the pointwise bound is `L^{o(1)}`.

  The edge count therefore loses exactly B.
* Any union-bound repair needs `U_{i+1} ≪ 1/B`. But (7) gives only `L 2^{−n}`, and heuristically non-span really occurs
  with frequency `≳ 2^{ω(k)−n−1}`.
* For any bank of n+1 distinct odd primes, `B > 3^n > 2^n`. Changing n or the bank scale cannot close the gap.
* Cauchy–Schwarz on the in-degree gives `B^{1/2}2^{−n/2}`, which is still `≫ 1`. Even an *existential* chain of length 2
  fails this way: all children of a parent might be non-span.
* A repair would need non-span control for children **inside a root progression modulo `k_i`**. §3 explicitly avoids
  this ("no incoming root condition"), and it is out of reach of (6), since `f` runs up to `√K_{i+1} ≫ N`. It would also
  need a design in which the bank need not divide the next debt, for example x-dependent primes as in DILATE/FLIP. Then
  the extra divisibility no longer costs 1/B.

**What survives (R = 1).**
* At `R−1=0` no recursion is used: retain the full-span states, `U₀ ≪ L2^{−n} = o(L^{−16})` with `n=⌈200w⌉`, and the
  launch goes through.
* The R = 1 theorem: a Type II unrestricted minimum of credit 1 and debt `b₀∈(X₀,2X₀]`. One further full-credit lift
  `x₀=b₀V₀` follows, with debt in `(X₁,2X₁]`, so `b₀/b₁>p^{δ₀/2}/2`.
  * For either type, every allowed g and every root class there are `≫X₁/(BK₀)` choices.
  * There are `≥K₀/(BL¹⁶)` levels.
* In that version §2 is used only with `q∈{1,t}`. The short-progression estimate modulo a previous level `q≍K_{i−1}`,
  which the note bills as novel, is then **unused**. It remains a correct stand-alone lemma as far as checked (§C).

## B. Required fixes (by location)

1. **§0 Result, §1 Theorem, §4.** Restrict to R=1, or mark R ≥ 2 as open. Rewrite the §4 recursion with the factor B and
   state the obstruction from §A. Delete "for any fixed R", "Every surviving arrival before the last drop has many
   continuations" (for R ≥ 2), and the R-dependent `n`, `a_i`, `η_i` chain, or keep them only as setup for an open
   problem.
2. **§0 Label.** Keep the GRH line, but downgrade the R ≥ 2 content to CONJECTURE or open, or drop it.
3. **§1 Interface.** `B=p^{o(1)}` is true, but it is used as if `B=L^{o(1)}`. State `B=exp(Θ((R+1)w²))` explicitly and
   check every place where B is absorbed.
4. **§3, last paragraph.** "a count under the same unweighted law as (5)" is the misleading step. Say explicitly that
   the inverse bound is pointwise and the average in-degree is about 1/B.
5. **§2, prose.** Rewrite "Indeed for each m difference the two floors for V" (garbled). Make (6)'s error include the
   `O(K/(XJ))` integration term. Say that the second-derivative test constant is `2^{D+1}=O_{a,R}(1)`, from the ratio of
   `|f^{(D)}|` over `t+t₀∈(N,2N]`.
6. **§1, "This releases all earlier slots."** Undefined phrase: define it or drop it.
7. **Triage.** Keep NULL for R=1. Propose a FRONTIER §6 METHOD-CX line: "fixed-bank global sign deletion with a
   pointwise inverse bound cannot iterate full-credit lifts: B|debt costs 1/B per child, deletion gains only 2^{−n}, and
   B>2^n (z133 STABLE §4; this review)".

## C. Line-by-line checks that passed (hand)

* **(1) exponents.**
  * `a_i>.99a`; `X_i/K_{i−1}=p^{e_i}`; `K_{i+1}>2K_i` (since `δ_{i+1}≪δ_i/2`).
  * `c>k_i` because `a_{i+1}>a_i−δ_i`.
  * The onset remark `log p>2^{80/a+1}log4` is correct.
* **§1 algebra.**
  * `G=x/g`, `u=gc` give `d=(gc,g)=g` exactly, credit x and debt c.
  * `k|T+4xgc²` with `4x≡p` reduces to `1+αgc²≡0`, using that p is a unit mod k for T=p.
  * The least representative gives a cheaper lift, so the lift is not a minimum.
  * The g-bank primes are coprime to the rough k, so Hensel applies.
* **§2.**
  * The phase `f(t)=Y/(qA(t+t₀))` gives `F=hp/(JX)` and `D−(1−a_i)/e∈(.5,1.5]`. With `(D+21)η<.001e`, the final second
    derivative lies in `[p^{−1.55e},p^{−.4e}]` (lower end with shifts ≥ 1, upper end with the shift product ≤ `p^{.01e}`).
  * The second-derivative test saves `≥p^{.2e−η}`.
  * The iterated normalised vdC gives the saving `H^{−1/2^{D−2}}=p^{−e/(100D2^{D−2})}`, which beats `p^{−100η}` because
    `η=2^{−40/e}`.
  * Erdős–Turán with `M=p^{20η}` gives discrepancy `O(p^{−19η})`.
  * Main term `K log2/(4BqAJ)`. Main/error `≈p^{18η−η²−η}`: this is why `δ=η²` is needed.
  * Sieve remainders: `Σ_{d≤p^η} d²·X p^{−18η}/(Bqd)≤Xp^{−16η}/(Bq)`. Local densities as stated.
  * The coprimality `(q,d)=1` holds because q is rough through `p^{ρ_{i−1}}>p^{ρ_i}`.
  * The dimension-3 fundamental lemma applies, giving (5). I did not re-derive the fundamental-lemma constants.
* **§3.**
  * Reciprocity: `(r/k)=(−k/r)=(p/r)` for k ≡ 3 (4), k ≡ −p (4B). Q is odd because every hard class is ≡ 1 mod 8.
  * The missing direction gives `h|k`, `h<k`, and the profiles `{+1}` or `(p/r)` for `f=min(h,k/h)`.
  * The dyad count mod 4P, with `P=exp(O(w²))≪p^{ρ}`, gives (7).
  * `τ(x/B)≤2^{1/ρ}`; at most `ω(k)≤1/ρ` columns are needed; there are `L^{o(1)}` choices of g.
  * The pointwise inverse bound via divisors of the rough part of `1+αgc²<p³` is correct. **Its use in §4 is not (§A).**
* **§4 launch.**
  * The t exists under GRH: main term `≫L¹²/Q`, error `O(L⁸)`, and the twist has conductor divisible by p.
  * `k_*≡3 (4)`.
  * `t x_*=p(t+1)/4+b₀²`, so `(x_*,b₀)=1`: we have Q ∤ t+1 (t ≡ 1 mod Q), the other bank primes exceed `(t+1)/4`, and m is
    rough.
  * CHARGE §3 lock with `g=1, U=W=b₀, D=1`: both left sides of (2) are `≤p^{8a+o(1)}`, and `8a≤.8`. So the minimizer is
    unique, Type II, `G=1, u=b₀`, credit 1.
  * Excluding `t|Vk` costs `O(K₀/(Bt²))`. Subtracting `U₀K₀/B` leaves `≥K₀/(BL¹⁶)` levels for R=1.

## D. Machine replays

Scratch dir: `mktemp -d` → `/tmp/stable_rev.R6cUa1`. Pure Python via `uv run --offline --no-project`, `ulimit -v 2e6`,
each run < 90 s, one process.

* **Reciprocity identity.** 2,560 checks of `(r/k)=(p/r)`: 5 primes `p≈10⁷` in hard classes, 3 banks, `k=4BmV−p∈(0,p)`.
  0 failures.
* **§1 interface.** 744 lifts, built from random states, all g|B, both types and roots up to the 2nd lifted. All satisfy
  `k|T+4Gu²`, `d=g`, credit x and debt c.
* **§2 local sieve densities** for r ≤ 13, with r|2B and r∤2B. All exact.
* **Launch.** 12 instances: `p≈10¹²` in hard classes, `t∈{11,19}`, `b₀≤10`, lock (2) verified numerically. Brute-force
  enumeration of all `(h,d,e,α)` with `h≤b₀`, via DILATE §1 (1), found **exactly one** lift: `h=b₀`, `d=1`, `e=x_*`,
  `α=1`. That is, the unique minimizer has debt b₀, credit 1 and Type II.

## E. Coverage and what was not checked

* **Checked.** Everything in §C by hand, plus the replays in §D. The §4 flaw was found by hand and checked for
  robustness under alternative counting (Cauchy–Schwarz, existential chains, any bank choice).
* **Not checked:**
  * explicit constants in the iterated vdC and the fundamental lemma;
  * the GRH inputs themselves (least nonresidue, primes in progressions);
  * CHARGE §3's proof, which I read but did not re-prove;
  * any asymptotic-scale numerics (the onsets are astronomically large);
  * novelty or priority;
  * whether a different deletion design could rescue R ≥ 2.
* **Not separately reviewed:** the FLIP, DILATE and SEAM interfaces beyond the cited statements.
