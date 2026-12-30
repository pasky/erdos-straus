# Hostile cross-lab review of z133 FALL (Opus, reviewer B)

Object: `notes/z133/FALL.md` at commit `6ed2c7229` (diff `64dabdfcc..6ed2c7229`: this one note, 156 lines; **no scripts or data committed**).
Author lab: Astra/GPT. Reviewer: Claude Opus (other lab), independent of other FALL reviews.

**Verdict: ACCEPT-WITH-FIXES.** Triage BARRIER-SCOPED agreed; STATUS delta none agreed. No CLAIMED proof, no major flaw.
The theorem holds as scoped. Every elementary step I checked holds, and so does the finite replay. The analytic part, §§3–4, is a
compressed adaptation of z79 §9. Its new ingredients (the majorant `A₊`, the sandwich (2), Bonferroni on large primes, the preload,
prime atoms and the squarefree tail) are correct. The z79 machinery it imports was not re-audited here (see "Not checked"). The fixes
below concern form and clarity. None changes a claim.

## 1. What I checked by hand (line by line)

**§1 chart.** I re-derived all identities by substitution:
* I: `nb=λ+ah²` (multiply by k), `4Gaλ=np+1` (multiply by k: `k(np+1)=4Ga(b+pah²)`);
* II: `k(4Gaλ−1)=p+4Ga²h²`.

All seven rows follow from these. I3 comes from I2 times p, using `p≡4Gab (k)`. II3 is the CRT combination of `p≡−k (4Ga)` with
`p≡−4Ga²h² (k)`. `a=(u,x/G)` follows from `(b,h)=1`.

**Square safety.** The lemma (`−r` square mod `4D`, `r≡3 (4)` ⇒ `(s/r)=1` for `s|D`, with `r≡7 (8)` at 2) is correct, as is each
row's contradiction:
* I1, I3, II3 via `(G/k)` versus `(−G/k)`;
* I2, II1 via `(ab/k)=−1`;
* I4 via `n≡3 (4)` and `(aλ/n)=−1`, which needs `(n,aλ)=1` (it follows from `4Gaλ=np+1`);
* II2 via `(G/n)=1` from `n≡−1 (4G)`.

**§2 pointwise transfers.** All hold:
* **First loss.** `χ(n)=−1` for every Type II complementary n, and `n | h²+4Gpλ²`. Remark: `χ(n)=−1` holds for **all** h; the
  qualifier "when h≤R" is needed only for the next sentence.
* **Backwards bank.** For every prime `q|p+4gz²`, `χ(q)=(−4g/q)`. Hence every divisor `m` has `(−4g/m)=χ(m)`. The cofactor has
  `χ=1` because `χ(N)=χ(g)=1`. The character `(−4g/·)` is odd, so it is −1 at both −1 and −p. This works for g even, too, since
  `(−4g/·)` is still a character mod 4g.
* **RELABEL and cancelled variants.** Correct, with the shifts `(A,B,s,t)=(4g,1,1,y)` and `(4,y,1,1)`.
* **Second branch.** `(q/k)=χ(q)` for `q|x` by Jacobi reciprocity with `k≡3 (4)`, and at 2 via `k≡7 (8)`. `(p/k)=χ(k)=χ(B)=1`.
  The "both G and x/G negative" claim at `k=Bt²` follows from `(G/k)=−1` in both types and `(x/k)=1`. The large primes are distinct
  because of the squarefree tail.

**Payment and locks.** These hold:
* integrality of `k₁,V₁,k₂,V`, and `4|j`, `4|V`;
* `G′=16g, u′=z/4`, credit b, `λ=j/4`;
* the identity `4/p=1/(gzV)+1/(pH)+1/(pgVj)`, checked by expansion with `pj+z=nV` and `n+1=4gzj`.

The CHARGE §3 lock at `k₁` instantiates as follows:
* `R=H²b²/g=g(zjb)²`, `U=zjb`, `D=(U,x₁/g)=zj·(b,V₁)=zj`, `W=b`;
* CHARGE (2) needs `n²b², n⁶b⁸ ≪ k₁`. This holds once `n=p^{o(1)}`, which the theorem gives (`n≤2F`, ρ<1);
* minimizers have credit divisible by `gD=H`.

The opening lock: `(x₀,H)=1` follows from `t₀≡1` (mod the odd part of H) and `t₀≡3 (8)`, which makes `x₀` odd. CHARGE §3 with
`R=H²` and `W=H` applies.

**§4 new analytic pieces.**
* **The majorant `A₊=(1−∑I_ju_j)²`.** It equals 1 on avoidance and is ≥0. Off avoidance it equals `(∑I_j(G_j−u_j))²`, which is at
  most `n₀∑I_j(G_j−u_j)²` by Cauchy. Its mean then follows from z79 §9.2's per-atom squared truncation bound `2^{−τ/(2L)}` on
  conditional fibres. That bound is better by a factor n₀ than the z79 minorant's `n₀²`. Its cells meet at most two atoms and two
  truncation cells, so "level no larger" than z79's `D=T³e^{2τ}` is correct.
* **The sandwich (2).** Correct: use `A₋≤A≤A₊`, `B₋≤B≤B₊`, `B₊≥0`, `A≥0`. The constants .95/1.05/1.1 follow from independence of
  the A and B coordinates (A uses primes ≤T, B uses primes in (T,F]), from `|A₋|≤A+(A−A₋)`, and from
  `Λ^{J+1}/(J+1)! ≤ (e/100)^{J+1} ≪ e^{−2Λ}/100`.
* **Levels.**
  * `log D ≪ l(l+S) = W^{a+4c+o(1)}`.
  * The Bonferroni level satisfies `log ≤ J·log F = W^{a+r+o(1)}`.
  * The terminal primes cost `O(R₀log R₀·log F)`.
  * Every extra condition is on a disjoint coordinate.
* **Terminal primes.**
  * Siegel–Walfisz is legitimate: `4b ≤ (log F)^{a/r}`.
  * Linnik for `t₀` works with a modulus of about `80F²`.
  * The `t₀` are distinct and exceed `2F` via `r₀`.
  * The CRT is consistent: `r₀ > H`.
* **Squarefree tail.** For `F<q≤U^{1/4}`, the majorant times `1_{q²|N}` has mean and coefficient supremum `O(M/φ(q²))`, so (4)
  gives `o(MX)` in total. For large q, direct counting gives `O(√X·W^{O(1)})+X·e^{−W/4}W^{O(1)} = o(MX)`.
* **No imprimitive correction.** Correct, because every cell prime is `<U<X`.
* **Exponents.** `c=κ, r=ρ`, `α<a<min(1−4c,1−r)` is feasible exactly under the hypotheses. The case `ρ<κ` reduces to
  `r=c=κ`, which needs only `α+κ<1`.

**§3 moment claims (sampled).**
* The first-moment rows I2/II2/II3 (`τ₃` per h) and the I3 Euler product are plausible. For I3 I checked the inputs:
  `∏(1+χ_G(q))`, `ζ(σ)L(σ,χ_G)`, the dyadic `∑_{G∼D}L(σ,χ_G)≪D` (by truncation at D, odd squares, and periodicity of `(−4G/v)` in G
  for nonsquare v), and the harmonic sums over G and b. Together these give `l³` per h.
* The I1 combination `u=a₁h` with weight `d₀(u)` is correct: `∑_{h|u}h ≤ R₀d₀(u)`.
* The prime atoms cost `R₀log³R₀·log l = R₀l^{o(1)}`. Their late loads are `≤R₀^{1+o(1)}/Y`, which is small because
  `K>a/c+…`.
* Correctly, C₀ must absorb `R₀²=l^{2a/c}`, and K is chosen after it.

## 2. Independent replay (EVIDENCE; scratch `mktemp -d`, uv, `ulimit -v 2e6`, <90 s)

* **Census of §1.** Lifts with `3≤k<p`, `k≡3 (4)`, all `G|x`, `a|x/G`, `1≤h≤12`, `(b,h)=1`, both T.
  * At the five primes 409, 2521, 3361, 15121, 30241 I get **1193 I and 1582 II, exactly the note's counts**.
  * The note also lists **8401 = 31·271, which is composite**. Including its k coprime to 8401 would give 1461/1934, so the note's
    counts evidently exclude it.
  * On all 3395 lifts, including 8401's: all identities and atom congruences hold; `χ(n)=−1` for every II lift; `n|h²+4Gpλ²`;
    **zero** atoms with `m<p` at which p is a unit square at every prime of m (square safety confirmed empirically).
  * The "both G, x/G negative at `k=Bt²`, `χ(B)=χ(k)=1`" claim holds with zero violations.
* **The four §2 rows.**
  * The basic data hold: p prime with `p≡1 (840)`, n prime with `n≡−1 (4b)` and `n|p+4gz²`, g squarefree, `4|z`, `χ(n)=−1`,
    `H>b`.
  * Every level identity, `4|j`, `4|V`, the `G′` representation and the exact 4/p identity hold (Fraction arithmetic).
  * **I also brute-forced the minimum debt at `k₁`.** It equals b at rows 1 and 3. It is **smaller** at row 2 (debt 7 < b=64,
    credit 461720) and row 4 (debt 107 < b=112). This is expected, because CHARGE (2) needs `k₁ ≫ n⁶b⁸`, far beyond these sizes. The
    note does say the rows do "not [check] the old lock", but a reader could take the rows as instances of the strict path. They are
    not.
  * At `k₂` the minimum debt 1 is confirmed.
* **Lemma spot-check.** At 87 primes `p≡1 (840)` below 2·10⁵ and small g, z:
  * the sign transfer `χ(q)=(−g/q)` for primes `q|p+4gz²`: 5629 checks, 0 failures;
  * every divisor of N that is `≡−1` or `≡−p` modulo 4g is χ-negative: 1027 checks, 0 failures;
  * `(q/k)=χ(q)` on the second branch: 3779 checks, 0 failures.

## 3. Required fixes (by location)

1. **§2 Small controls.** Replace "the primes from 409,2521,3361,8401,15121,30241" with the five primes actually used. 8401=31·271 is
   not prime, and the counts 1193/1582 exclude it. Also note that 409 ≢ 1 (840): the chart algebra does not need the class, but §1
   is stated at `p≡1 (840)`.
2. **§2 Small controls.** Add that the CHARGE lock genuinely **fails** at rows 2 and 4 (minimum debt 7 and 107 below b). The rows
   illustrate the identities and the payment only. The strict path `H→b→1` needs `n=p^{o(1)}` through CHARGE (2).
3. **Replayability (AGENTS §2/§6).** The EVIDENCE is "inline Python" with no committed script. Commit a short
   `scripts/z133_fall_controls.py` with its output under `data/z133/`, or downgrade the sentence to "not replayable".
4. **§0 Result.** "misses all seven short periods" is imprecise, because a lift has the four I-periods or the three II-periods.
   Write "every §1 period of its type". The Result block also runs to four sentences against AGENTS' one; compress it.
5. **Notation clashes.**
   * `T` is both the type constant (`T=1` or p, in `k|T+4Gu²`, reused in §2 "take symbols in `k|T+4Gu²`") and the period
     threshold.
   * `n` has four meanings: the I quotient, the II label, the terminal prime and `n₀`.
   * A and B are flagged, but `B` is also a shift coefficient in item 2.

   At minimum rename the type constant, for example `T_I=1`, `T_II=p`.
6. **§2 First loss.** "every Type II complementary n has `χ(n)=−1` when h≤R": the sign holds for every h. Move the qualifier to
   the following "Thus" sentence.

Optional:
* State explicitly that the `n_b` are indexed by pairs `(g,z)`, not by b. For example `b=32` arises from (1,8) and (2,4), and these
  need distinct primes.
* In §4 "Its level is no larger", add "than z79's D".

## 4. Scope, labels and falsifiers

* **Scope.** The scope is honest. It is a method obstruction at constructed soluble primes, every one of which has an explicit ES
  solution through the planted n. There is no lower bound on the minimum over levels, and the endpoint congruence is planted, not
  inferred. The −1 mod b hit already solves ES, and the note says so.
* **F-screens.**
  * F1: square safety is verified.
  * F2–F4: no assertion is made at 131/241, 4545, 409/2521/3361.

  Correct.
* **Label.** PROVED rel. the listed inputs is acceptable for this BARRIER-SCOPED note, given that §§3–4 inherit z79 §§8–9 (audited
  earlier) "with the qualifications on sources there". The note's "Review: none" should now cite this report.
* **Novelty.** The κ-range interpolates the z79 κ<1/4 record, and the note correctly says that `α→0` gives no improvement. The
  support result refines z129 SIGN §5 and z132 FORCE §4. **Triage:** a FRONTIER §6 one-liner, merged with the existing
  short-period/sign-obstruction line. Not STATUS.

## 5. Not checked

* The z79 §§8–9 machinery itself (LLL supermartingale, energy inequality (6), clean-scale transfer (4)), beyond the interfaces used.
* Elsholtz–Tao Prop. 1.4 and z78 §6.2.
* The greedy-block higher-moment proofs and the Hölder interpolations in §3, in detail (sampled only).
* The `j`-th moment claims behind C₀.
* The z78 parameter dictionary in §1.
* The comparisons with z129 SIGN §5, z131 SMALL §3, z132 HINGE §6 and CUT (2).
* The priority claim (none is made).
* No asymptotic regime was tested numerically, and none can be at these sizes.
