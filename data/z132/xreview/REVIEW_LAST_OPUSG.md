# Hostile cross-lab review G of `notes/z132/LAST.md` at `036f59453` (§§8–10 and the §0 changes)

Reviewer: Opus (Claude), independent of the Astra author. Base for the diff: `dd02ffa60`. The commit adds §0's
"Result (§§8–10)" and Label sentence, and §§8–10 (component theorem, §9 locks, §10 rational-slot closure and
nonvacuity). §§1–7 are unchanged in this commit. I did **not** re-review them, except the static branch of §2, which §10
uses for the slot `pC`.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are wording and precision fixes. I found no counterexample to the isolated
three-triple component inside the stated hypotheses, whether through a duplicate lift, a permuted-role representation, a
Type I representation, an ES triple, or the shared nonintegral denominator. The one counterexample I did find has z=51. It
lies outside the size hypothesis and outside the Mordell classes, but it shows that the size hypothesis in §10 really
matters (F2).

Triage: **BARRIER-SCOPED** (agree). It is a no-go for one local-move graph: direct levels, shape (10), debt ≤U, edges by
exact equality of denominators. It belongs on one FRONTIER §6 line, merged with the RAW/REMDESC graph lines if the
orchestrator judges the root cause to be the same. STATUS delta: none (agree). No master file quotes LAST yet
(`git grep` on the six master files is empty), so there is no consistency debt.

No CLAIMED proof. No major flaw.

## 1. Line-by-line check of the main deductions

**§8 parametrisation.** I re-derived `kc=b+αh²a` from CHARGE §1's `k|T+4Gu²`, with `a=(u,x/G)`, `h=u/a` and `b=x/(Ga)`.
This gives `(h,b)=1` automatically. The two key facts are `p≡4x (mod k)` (not `−4x`) and that factors of x are units at
k. I also checked identity (10) for both types by clearing denominators: `c(4Gab−p)=b+αh²a`. The reverse direction holds,
so every CHARGE lift is a (10)-lift and conversely. ✓

**Table.** I substituted all three rows by hand:
* Row 1: `zC=x₀+4`.
* Row 2: `x/G=zv²` and `(4v,zv²)=v`.
* Row 3: `k=Z+64C`, `(8C/w,CZ/w²)=C/w²` because `(w,Z)|(C,Z)=1`.

Debts 2, 4, 8w ✓. `C`, `x₀` and `Z` are odd, because (1) and `p≡1 (mod 8)` force `n≡z≡3 (mod 8)` ✓. `(C,Z)=1` ✓.
Directness needs `(n−1)(z−16)>64` ✓. The rational slots are nonintegral ✓. The three triples are distinct
(`x₀<Cz<CZ`). Row 2 gives the *same* triple for every `v`, and row 3 for every `w`: duplicate lifts are merged, as stated.

**§8 classification of `Gac=C`.** The derivation `nb=pc+h²a` and the congruences (11) are correct. They use no bound on
k, which matters for O1 below. `(h,c)=1` ✓. In the vanishing case `h=4, a=c` gives row 2 with `k=z+16` ✓. In the
non-vanishing case `G·min(a,c)≤(16+h²)(n+1)/(4n)`:
* If a is the smaller, `Ga²h²=4` with G and a odd gives row 1 (`b=(pC+4)/n=x₀` ✓).
* If c is the smaller, `64Gc²=h²` with `(h,c)=1` gives `c=1, G=w², h=8w`, hence `b=Z` and row 3 ✓.

The section is airtight and has no exceptional set. It needs only `n` larger than about `(16+h²)²h²/4` for `h≤U`.

*Wording defect (F1).* In Type I, `b(4Gac−1)=p(c+ah²)` gives `p | bn`. One needs `p∤b`, which holds because `b≤x<p`, to
conclude anything. The text says "imply `p|(4Gac−1)`" and omits that step.

**§9 first row.** I checked both congruence triples mod z for II and I. The equality cases are:
* `Ga²h²=4` gives row 1.
* `Gb²=4h²` is impossible by parity.
* `b=16h²a` is impossible by parity.

For the count, fix `G`, `h` and the smaller factor. The nonzero dividend then gives divisor-many `z`, and the larger factor
lies in one class mod z. The rounding `+1` is controlled because the larger factor is `≥z/(1+16U²)`. That makes each `+1`
at most `U²X/(G·small·z)`, and the total is `X^{1−ε+o(1)}U³` as claimed ✓.

**§9 second row.** A splitting `G=γz₁, a=Az₂, b=Bz₃` always exists prime by prime, even if `(C,z)>1`. It is not unique,
which is harmless for an upper count. `p≡−64C (mod k)` ✓. Test (12) for I, after cancelling the unit `B`, ✓.

Large-variable branch:
* The `+1` rounding sums to `X^{1+o(1)}/U²·U`.
* The main term is `X^{1−ε+o(1)}U`.
* The Type I unit square root gives divisor-many classes.

So the bound `≪X^{1+o(1)}/U` is correct ✓.

Small branch:
* `|D|,|E|≪U⁸` ✓. Nonvanishing holds by positivity (II) or parity (`z₃` odd vs even, I) ✓.
* Multiplying by `z₁z₂` or `z₁z₃` and using `z≡−16` gives the exact identities, since `U²⁴<k` ✓.
* The sign and parity exclusions are correct.
* The surviving identity `h²Az₁z₂²=16B` gives `Ga²h²=16C`, then `h=4v₀`, `b=azv₀²` and `v₀=1`, which is row 2 ✓.

**§9 third row.** `k=Ly+M₀` is linear with positive coefficients, because the largest factor sits in exactly one of `C` or
`Z`. The reduction `k | L^{deg F}F(−M₀/L)` is valid without any coprimality ✓. Cost `X^{5/6+o(1)}U` ✓.

In the zero case (II), I checked all four placements by matching coefficient ratios:
* `y∈{A,Z₃}` gives `h²a/b=64C/Z`.
* `y∈{Z₂,B}` gives `Z/(64C)`, which is impossible by parity.

From `Ga²h²=64C²` we get `G=w²`, `h=8u` (a 2-adic count), `u|w` and `w/u | (C,Z)`, which is row 3 ✓.

For I, the quadratic case `cy²+1` has no real zero, so `y∈G`. The `Z₁` placement is excluded by parity. The `γ`
placement gives `Ga²h²Z=16C`, so `Z|C`, which is impossible ✓.

**Upshot for minima.** Since any lift of debt `<8` has `h≤U`, the "unrestricted minima exactly 2, 4, 8" claim follows
off the exceptional set ✓.

**§10, closure of the component.** Integer and p-adic bookkeeping:
* An integral shared slot cannot be the neighbour's third, since that neighbour would then be an ES triple.
* `x'` is a p-unit below `p/2`, and `pG'a'c'` is divisible by p. Hence a shared `x₀`, `Cz` or `CZ` fixes the level, and a
  shared `pC` means `G'a'c'=C` (§8).
* A Type I neighbour cannot share `pC` (§8), and its third has no factor p ✓.

For a nonintegral shared slot, `RY'≡1≡RC (mod p)`. I verified the three expressions for `4p/R` ✓. The
"next multiple of 4" step gives `4x'−4p/R≥3−e`, which together with `x'<p/2` gives `Y'<p/R<p` ✓.

**§10 nonvacuity.** I checked this at the bookkeeping level only. The prime-B deletion costs
`β^{−(d−2)}/β^{−(d−1)+1/2}=√β=δ` against the main term `√δ`, so it is absorbed ✓. `B≡3 (mod 8)` with split support has
an odd number of prime factors that are `3 (mod 8)` ✓. `z=17qB/n≡3 (mod 8)`, and both factors exceed `X^β` ✓. The sieve
itself rests on §§5–7 and UNLOCK §3 at careful-sketch level, which I did not re-audit.

## 2. Hunting for a counterexample to the isolated component

These are the routes I tried, and how each one is closed:
* **Duplicate lifts.** Same triple, different `(G,a,b,c,h)`: rows 2 and 3 for all `v,w`. Any duplicate has `Gac=C`, so §8
  applies.
* **Permuted roles.** The first slot of a (10)-triple is always the p-unit `(p+k)/4`. The second is always divisible by p.
* **Type I representations.** Excluded by §8, and for the integral third by the ES clause.
* **ES triples as extra vertices.** All four integral slots are ES-free, and a nonintegral slot cannot lie in an ES triple.
  So adding all ES triples as vertices would not change the component.
* **Shared rational third.** This is the only delicate route, and it genuinely fails at small sizes. At `p=51137`,
  `n=1003`, `z=51` the vertex below has `k'=16043`, `(G,a,b,c,h)=(1,16795,1,67,8)` and debt 8:

      {16795, p·1125265, 67p/64}

  It shares **only** row 3's nonintegral `pZ/64`, and `Y'=1125265≡C (mod p)` with `Y'>p`, as §10's congruence predicts.
  Here `256/z≈5.02`, so `4p/R` sits 0.02 above a multiple of 4. This p is ≡737 (mod 840) (not Mordell), but §10's algebra
  does not use the Mordell classes. Hence F2.
* **Sharing `pC` at a nondirect level, or through an ES completion.** See O1 below.

## 3. Independent replays (EVIDENCE only; these are finite checks, not checks of the asymptotic exponents)

All runs used `uv run --offline --no-project`, `ulimit -v 2–3·10⁶`, `timeout ≤88 s`, one process, scratch
`/tmp/lastrev.QqOd` (from `mktemp -d`). Script hashes (sha256 prefix): `replay.py 23b55fa9`, `s810.py ea62a1d4`,
`s9.py 66b727dd`, `pc.py 76b98206`, `cx.py 2f18938b`.

1. **`replay.py` (exhaustive).** Over Mordell-class primes `p≤2·10⁵` with (1) and every split `n,z≡3 (mod 4)` with
   `min≥200`, and `h≤8`:
   * 12 splits, 4 fully clean.
   * 0 `Gac=C` exceptions.
   * 0 foreign neighbours through a rational slot, searched over all integer pairs, any h.
   * No ES completion of `pC`.
   * Identity (10) was asserted for every lift found.

   With `p≤6·10⁴`, `min≥20` and `h≤8`, there are 22 splits. Every `Gac` exception there has n below §8's size threshold
   (for example n=59, h=5).
2. **`s810.py` (§8 and §10 as exact statements).** Random n, z ≡ 3 (mod 8) with `p=nz−16` prime:
   * Samples, by seed: 1) 300 with `h≤8`, one factor in `[26403,1.6·10⁵]` and the other in `[27,3203]`; 2) 400 with
     `h≤16`, both factors `≤3203`; 3) 1500 with `h≤16`, `n,z∈[267,2403]`; 4) 600 and 5) 800 with `h≤8`, one factor
     `≥26403` and the other in `[267,3203]`.
   * §8 failures with `(16+h²)²h²/4<n`: **0**. All 76 failures recorded were below that bound.
   * §10 failures: one, the z=51 case above (seed 2). There were none in the 2900 samples of seeds 3–5, all with
     `n,z≥267`.
3. **`cx.py`.** Mordell classes plus (1), all `z<400`, `n<4000`: no rational-slot neighbour.
4. **`s9.py` (§9 at the three levels, h≤8, plus ES completions of `pC`).** Random Mordell primes with (1):

   | n, z range | fully clean |
   |---|---|
   | 3·10²–3·10³ | 63/150 |
   | 3·10³–3·10⁴ | 130/150 |
   | 3·10⁴–3·10⁵ | 96/100 |

   Minima `[2,4,8]` held in 112/150, 145/150 and 98/100 respectively. This is consistent with a sparse exceptional set.
   It does not test `X^{1−δ}`.
5. **`pc.py`.** `pC` is ES-free for every `n≡3 (mod 8)` with `11≤n<1100` on a grid (z<400), and in 400 random larger
   cases. The only hits are at n=3.

**Not checked:**
* §§1–7, apart from the static branch of §2.
* The sieve in §§5–7 and §10 nonvacuity beyond the exponent bookkeeping.
* Any effective onset: `U=X^{ε/100}≥8` alone needs `X≥8^{100/ε}`.
* Priority.
* Lean.

## 4. Required fixes

* **F1 (§8, Type I sentence).** Replace "imply `p|(4Gac−1)`" with: "give `p | b(4Gac−1)`; since `p∤b` (`b≤x<p`) this
  forces `p | n`, impossible as `n<p`."
* **F2 (§10, "within o(1)").** Make the threshold explicit, since it is load-bearing. It suffices that `n≥19`, so that
  `x₀C>p+1` (row 1); `n≥16` (row 2: `15z<p`); and `z>256` (row 3). Then every error is `<1`, the gap is `>2`, `R>3`, and
  `Y'<p/R`. Add one sentence citing the z=51 example (§2 above) to show that the hypothesis `z>X^ε` cannot simply be
  dropped.
* **F3 (§0, Result §§8–10).** Name the graph: shape-(10) triples at direct levels `k<p` with debt `h≤U=X^{ε/100}`, and
  edges for an exactly equal denominator. Add that the claim holds for every `8≤U≤X^ρ`, by monotonicity, so it is
  meaningful at a fixed debt cap. "Debt rebounds to a small power of p" alone does not say that moves outside shape (10)
  or with `k≥p` are excluded from the graph.
* **F4 (§8, Theorem prose).** "change k at least twice" should read "change k twice; further moves retaining a
  denominator stay among the same three triples". Within the component there are exactly three levels. Update `Review:`
  in §0 to cite this file.

## 5. Optional improvements

* **O1 (§10, slot `pC`).** You do not need (2) here, and so you do not need its exceptional set. An ES completion of `pC`
  is SMALL §1's static configuration at `r=n`: `ac|C`, `nb=pc+a`, with no constraint on k. That is exactly (11) at `h=1`,
  whose derivation never used `k<p`. Then:
  * `a=16c` is impossible, since a is odd.
  * Otherwise `G·min(a,c)≤4`.
  * For `n>1024`, both `Ga²−4` and `64Gc²−1` are nonzero and smaller than n in absolute value.

  So `pC` is ES-free at **every** prime with `n≡3 (mod 8)`, `n|p+16`, `n>1024`. Replay 5 suggests the true threshold is
  far lower. The component theorem's exceptional set then comes from §9 alone.
* **O2 (§9 first row).** Say explicitly that the rounding term is absorbed because the larger factor is `≫z/U²`. As
  written, "including … rounding" hides the only point where that lower bound is used.
