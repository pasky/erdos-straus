# Hostile cross-lab review B — z128 `notes/z128/SCARCITY.md` at `9d04ddbe1`

Reviewer: Opus 5.5 (Claude), independent of the Astra author. Scope: the note in full (§0, §§1–2) and the immediate master
correction `git diff 752b47eba..9d04ddbe1 -- STATUS.md WAVES.md FRONTIER.md`. Sources compared line by line: z127
`BANK.md` §8 (and §6 "Limit"), z80 `EXTREME.md` §1 (1), sparse-set transfer and moment, §7 "Coverage proof", z81
`GEOM_COMB.md` §7. The commit adds no scripts or data, so there is nothing of that kind to replay.

**Verdict: ACCEPT-WITH-FIXES (minor; form, credit and scope wording). The mathematics is correct.** No CLAIMED proof of
ES, and no major flaw. ES remains open. The refutation is of the **universal positive answer** to a FRONTIER §7 Assessment
question when BANK richness is retained. It is not a refutation of any theorem: BANK §§1–6, BANK §8's supply and the
implication "root u | x/G ⇒ Type II" all stand. The note says this correctly in §0 Scope and Triage.

## 1. Line-by-line check of §1 (the reduction)

* `k=4x−p>0` holds automatically, because `1/x<4/p`. `(k,p)=(4x,p)=1` uses `p∤x` and p odd, and `(k,x)=(p,x)=1`. ✓
* `(ky−px)(kz−px)=(px)²`: both factors are positive (each of `1/y,1/z<k/(px)`). Write `d=ky−px | (px)²`. Then
  `d/(px)=e/f` with e,f coprime divisors of px, because the exponents of `d/N` lie in `[−v_q(N),v_q(N)]`. From `d≡−px (k)`
  and `(px,k)=1` we get `k | e+f`. ✓
* Because `v_p(px)=1` and e,f are coprime, p divides at most one of them. This gives `{a,b}` or `{pa,b}` with
  `(a,b)=1, a,b|x`, hence `ab|x`. In case 2, `pa+b≡4xa+b=b(4a²c+1) (k)` and `(b,k)=1`, so `k|4a²c+1`. Swapping e and f
  gives the same condition. ✓
* Each k fixes `p=4x−k`, so the number of primes per x is at most `w(x)`. The function is **identical** to z80 `EXTREME.md`
  (1) after the relabelling `d→c`. I confirmed this term by term. ✓
* The divisor bound gives `w(x)≤X^{o(1)}`, because `4a²c+1≪X²`. ✓ The sketch of `Σw²≪Z log^B` matches EXTREME §1 (Cauchy,
  `τ₃³≤τ₂₇`, the shifted τ⁴ moment, greedy blocks for `4dv²+1`, `4a²v+1`). It is a faithful summary. It is correctly cited
  rather than re-proved, and EXTREME §1 has three Opus reviews.
* "One can choose x after seeing p provided S covers all possible choices" is correct. S is fixed for the whole dyad, which
  is exactly the scope of EXTREME's sparse-set transfer ("not a per-p estimate for sets S_p").

## 2. Line-by-line check of §2

* **(2).** Take `h=⌈c log X/log₂X⌉`. Then `#{n≤N: ω(n)≥h} ≤ N(Σ_{r≤N}1/r)^h/h!`, by summing `N/(r₁⋯r_h)` over the h-subsets.
  With `h!≥(h/e)^h`, the exponent is `h(1+log(log₂X+O(1))−log h) = −c log X(1+O(log₃X/log₂X))`, so the count is
  `X^{1−c+o(1)}`. Multiplying by `max w = X^{o(1)}` gives the claim. ✓ (Sanity check, `N=10⁶`: the counts for
  `ω≥5,6,7` are 44785, 2293 and 8, all below the bound. The bound is very loose at this scale, as expected.)
* **τ claim.** Markov gives `#{x≤2CX: τ(x)>log^{B′}X} ≪ X log^{1−B′}X`. Cauchy with `Σw²≪X log^B` then gives
  `≪X log^{(1+B−B′)/2}X`, so `B′≥B+1+2A` suffices. ✓
* **Application to BANK §8.** There are at least `exp(c_ε log p/log₂p)` distinct squarefree `G|x`, so
  `2^{ω(x)}≥` that number and `ω(x)≥(c_ε/log2)log p/log₂p ≥ (c_ε/log 2) log X/log₂X` on the dyad, because
  `t/log t` is increasing. ✓ The statement covers every such x, not only the one the proof selects, every G, every lift
  and both types, since all ES triples are counted. ✓
* **The "no u | x/G" deduction.** `4Gu²≡−p≡−4x (k)` and k is odd, so `Gu²≡−x`. If `x=Guv`, then `(Gu,k)=1` gives
  `u≡−v (k)`, which is a Type II completion through the converse direction of the EXTREME §7 coverage lemma. ✓
* **Hard classes.** The exceptional set `X^{1−c+o(1)}` is `o(π(X;840,r))`. ✓
* **The k=3 example.** `p≡1 (840)` and `p≡−3 (44)` are compatible mod 4. Then `11 | x₃`, and the triple
  `(x₃, 4px₃, 4px₃/11)` works because `1/(4px₃)+11/(4px₃)=3/(px₃)`. The relative density in the class is 1/10. ✓ This is
  needed for the "soluble inputs" remark: Vaughan's exceptional-set bound alone would also do, but less concretely.
  I replayed it at 26881, 45361, 54601, 63841 and 100801.
* **Planted alphabet.** The count is `(2CX/F)(2X^{δ−η}+1)=X^{1−η+o(1)}`. The gcd version is
  `Σ_{D|F,D≥X^η}2CX/D ≤ τ(F)X^{1−η}`. ✓ BANK §8's F is the product of odd primes up to `(δ_B/(2H₀))log p` with ℓ removed.
  On a dyad the cutoff moves by less than one unit, so `x_p` is divisible by `F₀` or `F₀/ℓ` for one of `O(log X)` lists.
  These are fixed sets, as the counting needs. ✓ The scope caveat ("does not exclude a large change") is correct:
  BANK's k can reach `p^{θ+ε}`, far beyond `X^{δ_F−η}`.

**Sharpness (reviewer addition, Assessment / rel. Dirichlet GRH).** The power-saving exceptional set cannot be removed,
and the exponent `1−c` is optimal in form, so this is strictly a **universality** refutation:
* Take M as the product of the primes in `[11,y]`, with `y≈c log X`, so `M=X^{c+o(1)}` and `ω≈c log X/log₂X`.
* Take `p≡1 (840)` and `p≡−3 (4M)`. Then `x=(p+3)/4` is divisible by M.
* At k=3, half of the `G|M` satisfy `4G·1²≡−p (3)`, the root `u=1` always divides `x/G`, and BANK's lift gives `e=0`.
* So BANK-type rich k=3 levels pay at `≍X/(φ(4·840M)log X)=X^{1−c−o(1)}` primes, by Dirichlet GRH for `c<1/2`.
* Replay: 84 primes with `M=11·13·17·19·23`, all with `ω(x)≥6`, 16 of the 32 G admissible, and the triple verified.

This means the rich level does **sometimes** answer the original question positively. It cannot do so universally.

## 3. Prior coverage by z80 (requested focus)

The theorem is essentially already in z80 `EXTREME.md`. The note says "No novelty claimed for reverse incidence", but
it should say exactly how much is already there:
* At a BANK level `k<p`, so `y,z>px/k>x`. The level x is therefore necessarily the **smallest** denominator. The EXTREME §1
  machinery (same w, sorted ET) applies verbatim. The "any p-free slot ≤Cp" generalization is correct and mildly new,
  but the refutation does not need it.
* The τ statement is EXTREME's sparse-set transfer applied to `S={τ>log^{B′}}`.
* EXTREME's transfer gives only `X^{1−c/2+o(1)}` for (2). The full `1−c` comes from the pointwise bound `w≤X^{o(1)}`.
  That step is trivial, but it is the only step beyond EXTREME.
* The divisor-ratio criterion of §1 is EXTREME §7's "Coverage proof", which is uncited.
* z81 GEOM_COMB §7 Thm E is correctly described as a related application of the same reverse incidence to gaps.

## 4. Master correction (`752b47eba..9d04ddbe1`)

* **FRONTIER §7.** The rewrite is accurate. It keeps BANK's supply text verbatim and says that the implication stands.
  Two gaps:
  * "No such x occurs in any ES triple" should say "as a denominator".
  * "A different, thinner level" is unquantified. The note's own second theorem says how thin: off `O(X/log^A X)` primes,
    every paying p-free slot has `τ(x)≤log^{B′}X`, so at most polylog many trial divisors G. As written, "thinning remains
    open" invites attempts that keep superpolylog richness, which the theorem already excludes almost everywhere.
* **STATUS §4.** The bullet is correct in substance. Its wording "same-rich-level **target**" may be read as a STATUS §2
  target; it was a FRONTIER §7 Assessment question.
  * The diff also joins the two-line H⁻ bullet into one very long line. This keeps STATUS at exactly 250 lines (it was 250
    before). It is legal, but it is cosmetic compression rather than real compression.
  * By the STATUS test ("would a number theorist reading only STATUS be misled?"), this item is borderline. The question
    never appeared in STATUS, and the triage is closer to METHOD-CX or a §4 screen. AGENTS §3 does literally route
    refutations of FRONTIER items to STATUS §4, so I leave this to the director.
* **WAVES.** z128 content is spliced into the z127 `→` line, which is a dated snapshot. It belongs in a z128 entry at
  export. The question in that line is still open in its thinner form, so the line was not wrong and needed no error fix.
* **Labels.** "PROVED rel. §0" is appropriate, and the §0 inputs are complete (divisor bound, Mertens/Stirling,
  fixed-AP PNT, EXTREME §1 moment).
  * The masters do not mark the result "cross-review owed". AGENTS requires that only for HEADLINE/RECORD, not for a
    refutation with a written proof, so this is acceptable.
  * No other master quotes needed to change: `git grep` finds BANK §8 quoted only in FRONTIER §7, the WAVES z127 `+` and
    `→` lines, and now STATUS §4.

## 5. Required fixes (by location)

1. **§0 Result.** Replace "window denominator" and "linear-size denominators" with "p-free denominator x≤Cp". Denominators
   `px′` are not covered, as Scope already says.
2. **§1, third paragraph.** "Without sorting or discarding Type I" is unclear, since EXTREME (1) contains both types. Say
   instead: arbitrary p-free slot ≤Cp rather than the sorted smallest one. Also cite EXTREME §7 "Coverage proof" for the
   divisor-ratio criterion.
3. **§0 Label or §2.** Add one sentence:
   * BANK's x is necessarily the smallest denominator (`k<p`), so the refutation is an immediate corollary of EXTREME §1,
     using w and the divisor bound.
   * The τ claim is EXTREME's sparse-set transfer with `S={τ>log^{B′}}`.
4. **§2, last paragraph.** Rename the exponent δ of F, which clashes with BANK's `δ=ε/(10H₀)`. Note that
   `F=X^{δ_B/(2H₀)+o(1)}`.
5. **FRONTIER §7 and the WAVES `→` line.** Quantify "thinner": off `O_A(X/log^A X)` primes, every paying p-free slot
   ≤Cp has `τ(x)≤log^{B′}X` (SCARCITY §2). Add "as a denominator".

**Recommended, not blocking:**
* Add the GRH sharpness remark from §2 here, so readers do not read the result as "rich levels never pay".
* STATUS wording: "FRONTIER §7 question (universal form)" instead of "target".
* Consider adding a FRONTIER §4 screen line: "rare-slot screen: forcing the small denominator into a fixed set of size
  `X^{1−c}`, or with superpolylog τ, pays on at most `X^{1−c+o(1)}` (resp. `O(X/log^A X)`) primes (z80 EXTREME §1, z128
  SCARCITY)". This is the durable lesson. It would have screened the z127 question before export.
* Move the WAVES parenthetical to a z128 entry at export.

**Triage.** I agree with REFUTATION of the universal answer, scoped to retained richness. An equally defensible
alternative is METHOD-CX plus a §4 screen line. No STATUS §1 row changes. No ES claim.

## 6. Coverage: what was and was not checked

**Checked by hand:**
* every deduction of §§1–2;
* the BANK §8 constants and the cutoff and ℓ bookkeeping;
* the identity of (1) with EXTREME (1);
* the Cauchy exponent arithmetic;
* the Stirling estimate;
* the k=3 example;
* the master diff, against AGENTS §§2–5.

**Replayed:** one Python script, about 2 s in total, `ulimit -v 2000000`, scratch dir `/tmp/scarcity_rev.70X2vj`
(`check.py`, sha256 prefix `3d1eff46930b66ea`):
* **Exhaustive at small scale.** All primes `5≤p<700` (123 of them) and all p-free x in `(p/4,2p]` (C=2). Every ES triple
  was found by enumerating `d|(px)²` with `d≡−px (k)` and verified exactly with `Fraction`. That gives 5278 solutions.
* **Lemma results.** The §1 necessary condition (`k|a+b` or `k|4a²c+1` for some `abc=x`) held for **every** solution
  (0 failures). The number of primes per x never exceeded `w(x)`; the maximal ratio was 0.205.
* **Examples.** The k=3 example primes and the sharpness toy, as reported above.
* **ω counts** at `N=10⁶` against the Mertens–Stirling bound.

**Not checked:**
* the EXTREME §1 moment, beyond comparing the summary with the cited proof (it is inherited from three prior Opus reviews);
* BANK §8 itself (z127 reviews E and F);
* external priority. Results of this reverse-incidence type are likely folklore, in the spirit of Elsholtz–Tao solution
  counting; the note claims no novelty;
* any asymptotic at a scale beyond the toys.
