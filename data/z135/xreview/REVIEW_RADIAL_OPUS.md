# Hostile review: z135 RADIAL (`notes/z135/RADIAL.md` at `e464a87e8`), §0, §1, §§2–3, §7

Reviewer: Opus (Claude), cross-lab review of Astra work. Scope as assigned: §0, §1 (including the path interpretation of
funded pairs), the §§2–3 upper bounds and the §7 repeats. §§4–6 (lower test, moments, transfer) belong to the other
reviewer. I read them only for their interfaces with §1 and did not audit them. Priority was not checked, as instructed.

**Verdict: ACCEPT-WITH-FIXES** for §0, §1, §§2–3 and §7. All fixes are about wording and labels; none changes the mathematics.
**Triage:** I agree with BARRIER-SCOPED and `STATUS delta: none`. My recommendation on the record question is under "Record question" below.

## 1. Coverage

* **Checked by hand, line by line:**
  * the exit (1) and both VEER §1 triples (the identity `4/p`);
  * the coprimality `(N,R)=1` in both rows;
  * §2 in full: the pairwise eliminations, the Y fourth- and eighth-power dividends, the polynomial-size bounds, the X count, (3), the corner (4), the quadratic-ideal count, the `A<Q^.01` positivity argument, the Dirichlet step, divisibility (5) and the final count;
  * §3 in full: the BT steps, the regular-box bound (6) in X (`W∈F` and `W=A`) and in Y, all case splits of (7) and of the single-large-variable case, the box counts and the final dyadic sums for the three values of `f(H)`;
  * the §1 path interpretation against VEER §§2–4 (hypotheses (2)–(4) and (6), the normalization, and the HINGE/PUSH preconditions as VEER §4 states them);
  * §7: the X and Y `r=s=2` constructions, the prime-R repeat moment argument and its BV transfer sizes, and the fixed-R remark;
  * the F1 square screen.
* **Not checked:**
  * the proofs inside HINGE §2 and PUSH §1. Only their preconditions as quoted in VEER §4 were checked; VEER itself was reviewed in z134;
  * §§4–6, including the claimed lower orders and therefore the `[T/K, ·]` half of §1;
  * the lower-bound side conditions (2), beyond confirming that they feed the path interpretation correctly;
  * priority;
  * effective constants.
* **Replays.** Python with sympy, in a scratch `mktemp -d` directory, single process, `ulimit -v 3000000`, under 15 s in total. Nothing was committed besides this file.
  * **Exit identity.** Every distinct pair with `s≡±r` found in the runs below was turned into the VEER §1 triple and checked to give exactly `4/p` (Fraction arithmetic). That is 1,061 payments, X and Y together. The X runs covered 40 primes `p≡1 (8)` just above `10^6`, all `R≡3 (4)` with `R<4000`. The Y runs covered 25 primes in `[2000,6000)`, `R<600`.
  * **§2 identities.** Checked on all 268 Y configurations (repeats included): `R|16A²M⁴−1`, `R|16A²r⁸−1` and `R|4Ar³s+1`. Checked on 1,023 X configurations: `R|s²−r²` and `R|M+r²`.
  * **(5).** Checked 879 times with random `k≠h`. The derivation uses only congruences, so it holds for any integers `k≠h`, not just Dirichlet approximants; the random test exercises exactly that.
  * **§7 constructions.** Checked on primes in `[10^7,10^7+3000)`, with `d<2000` and `u<3000`. 8 instances were verified (`R≡7 (8)`, `N=4AM`, `R<p`, and the triple gives `4/p`). Only about 10% of primes had a suitable `d<2000`. That is consistent with the slow rate noted in fix 5.
  * **Sanity scale check.** This is not a test of the asymptotics. Median and maximum over primes of the largest `R` carrying a distinct pair with `s≡±r`, searching `R<6000` (X) or `R<3000` (Y):

    |row, sample|`L³`|prime R|`s≡±r`|mixed|
    |---|---|---|---|---|
    |X, 40 primes near `10^6`|2637|23 / 199|35 / 551|—|
    |X, 12 primes near `10^9`|8900|79 / 239|127 / 663|189 / 1991|
    |X, 8 primes near `10^12`|21096|297 / 2239|435 / 2239|487 / 4655|
    |Y, 12 primes near `10^6`|2637|61 / 607|103 / 607|291 / 1975|

    The growth is roughly in step with `L³` but with a small constant, and the ordering prime < `±` ≤ mixed holds. Nothing contradicts the upper bounds. The data cannot distinguish `L³` from nearby powers.

## 2. §0 and the exit

* **(1) is a genuine sufficient condition.** If `s≡r`, take `(U,V)=(rs,M)`; then `UV|N` and `rs+M≡r²+M≡0`. If `s≡−r`, take `(r,s)`. VEER §1 then gives an actual Type II (X) or Type I (Y) solution. I recomputed both triples. The units claim holds: in X, `(N,R)|(p,R)=1` because `R<p`; in Y it is immediate.
* **In classical terms** (worth one sentence in the note), X is exactly the Type II family `x=N=(p+R)/4`, `R=4x−p=(U+V)/t`, i.e. the Elsholtz–Tao `(a,b,c,d)=(U,V,t,A)`. Lines 1–2 restrict to solutions in which:
  * `U` factors as `rs` with `1<r<s` and `r≡s (mod R)`; or
  * `U≡−V`, `1<U<V`, and `A` has a divisor `M≡−U² (mod R)`.

  Stated this way, the reader sees at once that the subclass is a structural restriction of all Type II/I solutions.
* **F1 screen.** I rechecked it: `(−R/l)=(l/R)` for `R≡3 (4)`; `R≡7 (8)` when `2|N`; and `(M/R)=(−1/R)=−1`. It is correct, and consistent with §7 (at `p=n²`, `n²+4` has no prime factor `≡15 (16)`). F2–F4 are fine.
* **Sentences in the exit paragraph.**
  * "Ruling out all pairs on a positive proportion is untenable" already follows from the elementary §7 repeats.
  * For distinct pairs it rests on §§4–6.

## 3. §1 path interpretation

These checks were made against VEER §§2–4:

* **Data and VEER (6).** `m=M`, `d=4N/M`, `4N=md` in both rows. `M≡3 (8)` with `y` odd gives `M+y²≡4 (8)`, so `G_y=(M+y²)/(4R)` is an odd integer.
* **Inequality (6).** `s²<P^{.011}<M`, and `d(M−s²)≥2N≫R`.
* **Normalization.** `e=1`, `D=N/M`.
* **Funding.** `M r s` squarefree gives `(r,s)=1`, so `W₂=rs`. Then `W₂|D`, and the cut `W₁r₂=sr|D` is funded.
* **VEER tests.** For `s≡−r`, test A with `U=r, V=s`, `b=r|N/s`. For `s≡r`, test B at `j=1` with `T=r²·(s/r)=rs<M` and `(U,V)=(rs,M)`, `b=r|N/M=Ars`.
* **X minima.** The HINGE §2 preconditions quoted in VEER §4 hold: `R,G_y,y≤M≤p^{.06}`, and `G_y` is squarefree and coprime to `R` by (2).
* **Y minima.** `(G_y,y)=1` from `(M,y)=1`, and `ν_l(N)=1` keeps primes of `y` out of `d/4` twice. The PUSH ratio is `O(M⁵y²/p)=o(1)`.

The "selected together with the payment" disclaimer is correct and important. Not checked: the HINGE/PUSH proofs themselves.

## 4. §2 upper bound (`Q≥P^{.01}/2`): correct

* **Eliminations.**
  * The dividends `s²−r²`, `M+r²` and `M+s²` are nonzero.
  * In Y, `(rs)²≡M²`, so `R|16A²M⁴−1` and `R|16A²r⁸−1`, both nonzero.
  * Given `R` and one member, the others lie in at most `8^{ω(R)}` classes, because the local unit groups are cyclic and `R` is odd.
* **Size.** In Y, `M≥R/2` gives `rs≪P` and so `R≤s²≪P²`. Otherwise `r²≥R−M>R/2`, so `AM≪P` and `R≪P⁴`.
* **X.** We have `s²≥s²−r²≥R`, so the third member of F has scale `≥√R`. The count `P^{1+o(1)}(1/Q+1/S₃)≤P^{1+o(1)}/√Q` follows.
* **Y, (3).** I recomputed it.
  * `C≫√Q` holds because any two members of F contain one of size `≫√Q`, so at most one member of F is small.
  * The case split: if `B,C≥Q` the bound is `P/Q`; if `B≥Q>C` it is `P/C`; if both are `<Q` it is `PQ^{−.001}` whenever `BC≥Q^{1.001}`. All are fine.
* **Corner.**
  * The bounds `B≪Q^{.501}` and `M<R/2` force `r,s≫√Q`, `t<u≪Q^{.002}` and `AM≪P`, as claimed.
  * `ur²−ts²=(t−u)M` is correct. The ideal count holds: at most `τ(n)` ideals of norm `n`, with units `≥` the golden ratio.
  * Since `A≤B<R`, `A` is unique from its class. With `M≪P/A`, the cost is `PQ^{−.006}`.
* **Case `A<Q^{.01}`.**
  * Write `√(tu)−rs/R=((t+u)RM−M²)/(R²(√tu+rs/R))`. This gives `0<4AM√(tu)−p≪AM²Q^{−.999}`, slightly better than the stated `.998`.
  * The integrality of `16A²M²tu−p²` then forces `M≫Q^{.976/3}`. This is correct.
* **Dirichlet step.**
  * `√(1+1/t)−1≥1/(2t+½)>1/(2u)`, so `h≠k`.
  * `|s−αr|=(u−t)M/(t(s+αr))≪Q^{.003}`, so `|j|≪Q^{.253}`.
* **(5).** It is a valid derivation: `s−r|(u−t)R|(u−t)(4Ar³s+1)`; reduce with `s≡r` and multiply by `(k−h)⁴`. Then `r` is recovered from `j=(k−h)r+kδ`. The final count is valid with `A≪P/M`. The note should say that this is where the factor `P` comes from, since `A<Q^{.01}` alone is not enough when `Q>P^{3.7}`.
* **Remark.** The claim that `s≡±r` excludes the corner is correct, since then `s≥R/2`.

## 5. §3 upper bound (`Q<P^{.01}`): correct

* **BT setup.** `W≫P^{.25}` and all steps are `≪P^{.76}`, so BT applies with length `≥P^{.22}`. The counts `P/step` agree with `V_W/R` in both rows.
* **(6).**
  * In X, the extra `g(R)` cancels against `φ(R)`, giving `R h_R·P/R³`.
  * In Y, `φ(R)h_R·PQ/R⁴`.
  * In both, `Σ_{n≡a (R)}g(n)≪V/R+log V` needs only `V≫R log V`, which regular boxes (`V≥Q²`) satisfy.
  * Patterns: `h_R=2` for `s≡±r`, and `2^{ω(R)}` square roots of `r²` in general (R odd).
* **(7) and the single-large case.**
  * I enumerated the cases: at least one variable is always large because `W≫P^{.25}≫Q`.
    * In Y: exactly two large, or three or more.
    * In X: two of F, or `A` plus one member of F.
    * The single-large case in both rows.
  * Each case gives `(wP/L)Q^{−1+o(1)}` (respectively `Q^{−1/2+o(1)}`). The `Q^{o(1)}` comes from divisors of dividends that are polynomial in Q, i.e. `exp(O(w/log w))=L^{o(1)}` at `Q≥L^{2}`. So the irregular total is `≪w²L^{−1+o(1)}` at `H=L³/w`, which is `o(1)`.
* **Dyadic sums.** I re-derived them: the fraction above `KT` is `≪1/K` for each line.
* **Completeness.** The §2/§3 split together gives the upper half of every row of the §1 table, and the `O(P^{1−10^{−6}})` power exception. No hypothesis beyond (1) is used. I found no gap.

**Effectivity.** §§2–3 use only BT, Mertens, divisor bounds, Chebyshev for counting prime R, and ideal counting. The upper bounds are therefore **effective**. The §0 label "Ineffective" is correct only for the lower half (Siegel–Walfisz, BV) and for §7's prime-R statement.

## 6. §7 repeats: correct

* **X.** `N=(p+M+4)/4=M(d+1)/4=4AM`. `d≡−1 (16)` gives `M≡3 (8)` and `R≡7 (8)`. `(U,V)=(4,M)`, `U+V=R`. Verified by hand and in the replay.
* **Y.**
  * `64A≡4p/u≡−1 (v)`, because `u≡−4p (v)` is a unit for large `p`.
  * `Rv≡1 (8)` gives `R≡7 (8)`.
  * `16AM=16AuR−64A=(p+v)R−(Rv−1)=pR+1`, and `t=(M+4)/R=u`.
* **Almost all.** The almost-all assertions are correct: misses are `∏(1−1/(l−1))→0` over a reduced progression. The decay is slow, roughly `(log W)^{−1/8}` (X) and `(log W)^{−1/φ(v)}` (Y), as the replay hit rate reflects.
* **Prime-R repeats.**
  * Class choice and sizes: `R≡3 (4)` holds automatically; `t²|N`; `M=l₁l₂q≢−1` since `R∤t²−1`.
  * Means: `≍w²/Q` per R and `≍w` in total. Distinct R share no prime, since all primes `>2Q`.
  * Same-R off-diagonal: `O(w⁴/Q²)` per R, so `O(w³/Q)=o(1)` in total.
  * Hence the variance is `O(w)`, and Chebyshev gives a miss rate of `O(1/w)`.
  * BV moduli: `≤P^{.12+o(1)}` with label multiplicity `L^{O_D(1)}`. Sound.
* **Fixed-R remark.** Classes `2,2,−4`, `R≥11`; this excludes `R=3` (`M≡−1`) and `R=7` (`2³≡1`, in conflict with (2)). Correct.
* **Overall.** "Repetitions defeat all three upper cutoffs" is justified: `R≫p/W` for lines 2–3 and prime `R≍L^D` (any D) for line 1.

## 7. Required fixes, by location

1. **§0 Result.**
   * State that only the first two orders concern **payments** (actual Type II/I solutions via VEER §1). The third, "including mixed signs", is a scale of candidate configurations and need not pay; §1 says so, §0 does not.
   * Replace "common orientation" with "`s≡±r (R)`".
2. **§0 Label.** Split it as follows:
   * the upper assertions (§§2–3) are PROVED and effective, rel. BT, Mertens, divisor bounds and quadratic-field ideal counting;
   * the lower assertions are PROVED rel. the listed SW/BV/PNT inputs, and ineffective, pending the §§4–6 review.
3. **§1, path paragraph.** "Both strict drops `s→r→1` are by powers of p" should name the quantity, either the debts or the levels `k=R+dy²` (X) and `(1+dy²)/R` (Y). Both ratios are `≥P^{.001}`, but the sentence as written is ambiguous.
4. **§2, final corner count.** Say explicitly that `A≪P/M` (not `A<Q^{.01}`) supplies the factor `P`. Optionally use exponent `.999`.
5. **§7, one clause (optional).** The almost-all rates there are only `(log W)^{−c}` with `c=1/8` or so; the assertions are qualitative.
6. **Notation (optional).** `Q`, `B`, `T` and `L` are reused with other meanings in §4 and in VEER. Also consider the classical restatement in §2 of this report.

## 8. Record question

* **What is proved.** For lines 1–2, my sections establish a two-sided almost-all theorem about the largest shift `4x−p` (X), or the Type I shift (Y), over a specified subclass of **actual** ES solutions. The upper half is effective and solid. The lower half depends on §§4–6.
* **Why it is not a STATUS §1 RECORD.**
  * The subclass is defined by the campaign's VEER one-cut exit, not by a classical statistic of all solutions. Compare z120 ARTIN (prime powers in x) and z129 PACK/RELAY, which measure natural invariants of the whole solution set.
  * No prior bound is improved, and nothing about ES changes.
  * §7 shows that the full solution set reaches `R≫p/W` at almost all p, so the cutoff is an artifact of distinctness.
  * A number theorist reading only STATUS would miss nothing.
* **Recommended placement.** Keep BARRIER-SCOPED, with one FRONTIER §6 line along these lines: "distinct-root funded pairs live only at `R≍L³` (`L³/w` prime) at almost all p; repeats escape (§7)". Add a WAVES `+` line labelled as a scale theorem. An internal "record for the subclass" wording is acceptable in WAVES/FRONTIER, but only after the §§4–6 review accepts the lower half, and only with the subclass stated explicitly in classical Type II/I terms.

No CLAIMED proof of ES, no major flaw, and no service issue were found.
