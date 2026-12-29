# Hostile cross-lab review D: z132 CUT §§0,2–4 (the dichotomy) at `1d6fdf7ac`

Reviewed: `git show 1d6fdf7ac:notes/z132/CUT.md`. The diff `f28d2ba4b..1d6fdf7ac` touches only that note; there are no scripts or data.
Reviewer: Claude Opus (cross-lab review of Astra work), independent of reviews A–C/E.
Focus as tasked:
* the new §0 dichotomy result, label and scope;
* §2 (launch dyad, incidences (5), the case split);
* §3 (the Hughes-dependent wide-sign parameter check);
* §4 (span test, primitive spacing, third lock, and the closing of the dichotomy);
* dependency precision and exact coverage, including the high-multiplicity ("high-q") branch.

§1 was reviewed at `f28d2ba4b` in [REVIEW_CUT_OPUS](REVIEW_CUT_OPUS.md) (A). Here I re-checked it only where §§2–4 interface with it.

**Verdict: ACCEPT-WITH-FIXES (minor).**
* I found no mathematical error in §§2–4, given the cited inputs.
* No CLAIMED proof of ES, and no major flaw.
* **Triage NULL agreed. STATUS delta none agreed.**
* The fixes concern notation, the numerical-vacuity statement, honest sizing in §0, dependency precision, and the A fixes that were still unapplied at this pin.

## 1. What the new part actually does (reconstruction)

CUT §§2–4 is PRIMITIVE §§2–5, rerun at `X=L^1000` (the scale PRIMITIVE's "Limit" paragraph gives up on), with one parameter change: the spacing parameter T is now `l^10`, not `log p`.
* Then `Z=10w`, so `B=exp(O(w(log w)^2))<U=exp(w^{5/4})`, and WIDE's progression and multiplier budget fits.
* The price is that the launch multiplicity loss `I_b≪L/l` can no longer be absorbed. The deletions are `T^{-1.98}=l^{-19.8}`, which is far larger than `1/L`.
* Hence the dichotomy on the incidence weight:
  * **case 1:** at least half of the incidences come from b with `I_b<⌈l^7⌉`. That gives `≫|Ω|l^{-8}` b, which beats the deletions.
  * **case 2:** otherwise there are `≫|Ω|/L` b with at least `l^7` distinct q, and §1 applies to them.

The diagnosis is coherent. The trade-off is genuine: making `T^{-1.98}<1/L` forces `Z≍log L`, so B exceeds U again. The closing remark of §4 states this honestly.

## 2. Line-by-line checks

### 2.1 §2 setup and the incidence bound (5)
* **Sizes.**
  * `log R≤(2·10000·20+100·40)Z log Z(1+o(1))=404000 Z log Z≤450000 Z log Z`.
  * `log P≈30·10⁹ Z(log Z)^2`, so `log B≤4·10¹⁰Z(log Z)^2`.
  * With `Z=10w`, `log B<w^{5/4}` holds eventually. Also `4suB≤e^{40w}U≤U^4`, and `S=l^{20}≤U`.
* **Choice of g.**
  * For r with `(2/r)=−1`, exactly one of `−p` and `−2p` is a residue, so the majority choice works.
  * There are `≍Z^{30}/log Z≫J` such primes, by PNT in a fixed progression. This needs no GRH.
* **E test (PRIMITIVE (6)) at T=l^10.**
  * Small range `f≤exp(5000Z log Z)`: `log²f≪√(Z^{40})`, and the mass is `O(Z log Z)·.51^{100Z}=T^{-67+o(1)}`.
  * Above it, period counting modulo 4E gives `O(2^{-100Z})=T^{-69.3}` per dyad. That covers non-squarefree f too, because the period count is exact.
  * There are `O(l)=O(T^{0.1})` dyads. Markov gives `≤T^{-10}`.
  * Only auxiliary conductors appear, so the test does not depend on p. ✓
* **Incidences.**
  * There are `≫X/(Pl)` split q in the dyad.
  * GRH relative error per class: `L^{2+32}·X^{-1/2+o(1)}=X^{-.466+o(1)}`, as stated.
  * t-pool (DENSE §2):
    * marginal probability `≫1/t`, joint `O(1/(tt′))`;
    * `∑1/t≍1` over `(L^8,L^{16}]`, so Cauchy–Schwarz gives a positive proportion.
  * Exclusions at the primes `r|(t+1)/4`:
    * `t≡3 mod 8` makes `(t+1)/4` odd;
    * if `r|P`, then `m≡0≢−1`, so the exclusion is automatic;
    * hence `(H,(t+1)/4)=1` and `d₀=1`.
  * The CUT situation (`t>P`, primes of P tiny) is the reverse of DENSE's (prime factors of P exceed t). The note handles this correctly.
* **Discrepancy.**
  * Only `≤2·10⁷Z log Z/(30 log Z)=O(Z)` primes of P divide a frequency.
  * The mean absolute cosine product is `≤(1+o(1))2^{-(J−o(J))/2}`, where `J log2/2≈3.47·10⁸ Z log Z`.
  * Erdős–Turán at cutoff `exp(2·10⁷Z log Z)` with Markov threshold `exp(−1.1·10⁷Z log Z)`: the failure probability is `exp((3.1·10⁷−3.47·10⁸)Z log Z)=o(1)`. ✓
  * The normalized length is `(X/R)/m∈[1/(64R),1/(32R))`, which is far above the discrepancy. So `≫2^J/R` roots fall in range.
  * Each such b lies in Ω, and the t-conditions depend only on m. So every in-range root of a good q is an incidence.
  * Total: `≫X2^J/(PRl)=|Ω|/l`. ✓
* **Upper bound.** `F≤4X²+8p≤9p` and `q>32X/P≥X^{.9}`, so `I_b≤1.12L/l`. ✓
* **The first two lifts** (H≍X, `d₀=1`) were re-derived:
  * `tx₀=p(t+1)/4+H²`;
  * `x₁=HV`, `mV=p+(H/g)b²`, `(V,b)=1`;
  * `D_CH=H/g`, `W=b`, credit H;
  * `k₀,k₁≡3 mod 4`, because `p≡1 mod 8`, `4g|b` and `g|H`.
  * CHARGE §3 (2) holds with every quantity `L^{O(1)}`. ✓
  * `4b<H≤17X` holds, since `H∈(8X,16X+¼]`.

### 2.2 §3 (the Hughes-dependent input)
**The replacement is the right one.**
* The band primes are `≤exp(l^{.05+o(1)})`, which is far below `L=e^{l/1000}`. So WIDE §2.3's GRH band-prime bound (error `∝log²p`) is useless here, and PRIMITIVE §3's "harmless" argument (`log f≫Z+w²`) does not transfer. The note correctly replaces it.
* The cancellation instead comes from the Q-prime k:
  * `N′≥X^{.18}≥x^{1/6}`;
  * the twist is nonprincipal modulo `p·4suB·q′`;
  * CORREL §6 gives `(N′)^{-1/4}(log p+l)l^{O(1)}`;
  * even with `L²`, the bound is `≤x^{-1/24+.002}=x^{-.0397}≤x^{-.015}`, using `L≤x^{.001}`. ✓
* WIDE §7 (7) controls the exceptional measure:
  * `log` of the bound is `≤log4Y′+j(2A w^{5/4}+K log j+O(K))`, with `j≪l^{.95}` and `K=√w`;
  * that is `o(l′/w²)`, and it is p-free. ✓
  * On that set, `x^{-.03+o(1)}` beats every `U^{-A}`. Off it, `U^{-2H}` together with (8.14) does. Both copies are handled. ✓
* **Unchanged parts** (WIDE §§2.1–2.2): χ enters only as unimodular band values. CORREL §6 also says no hypothesis of Thm 24 changes. The dirty Schur ratio is `.05w^{3/2}/w^{5/4}→∞`.
* **Ranges.**
  * The length condition `.18l−l′/6≫l` holds, with `l′=l+O(log l)`.
  * `k>exp(l′^{.95})` and `k>U^4`.
  * `|ν|≤S≤U`, and band primes `>U^{1001}>q`.
  * The truncation `⌈w^{3/2}⌉` gives `exp(−(½+o(1))w^{3/2}log w)≪U^{-20}`.
  * `m₀=exp(−O(√w))=T^{-o(1)}`.
  * Chebyshev gives exceptions `O(T^{-2+o(1)})≤T^{-1.98}` and at least `T^{2−o(1)}/24≥T^{1.9}` negative s. The cross terms need only `U^{-20}≪T^{-2}`. ✓
* **The note's framing is accurate.** The new combination is WIDE §7's proof skeleton, with CORREL §6's full-length large prime and no ξ-randomization, since `(r|p)=±1`.

What I could **not** verify is the substance of WIDE §§2.1–2.2 and Hughes §§4–8 themselves. CUT inherits them, and the label says so.

### 2.3 §4
* **Reciprocity.** `(r/n_s)=(n_s/r)(−1)^{(r−1)/2}=(−1/r)(−1)^{(r−1)/2}=1`, since `n_s≡−1 mod r`. ✓
* **Annihilator argument.**
  * S is any vector other than 0 and π. The candidate `f=min(h,n_s/h)` is odd, nonsquare, `>1`, `≤√n_s`, and satisfies `(r/f)=1` for every r.
  * `n_s/h` is a square only when `S=supp π`, which is excluded.
  * The mass is `≤2/f` per s, and the union over s gives `2S·T^{-10}=O(T^{-8})` relative to b. ✓
* **Root step.** Hensel applies because `(n_s,4pe)=1`.
* **PRIMITIVE §1 union.**
  * The required inequalities hold eventually: `K=⌊√w⌋≥10⁵log(10w)` and `r_i≥exp(l^{.05}/2)≥exp(Z(log Z)^3)`.
  * The bound per list is `T^{-300}/A`, with `∑1/A≤∏V_i≤1`.
  * Summing over s, e, M and the translates (the latter are already inside PRIMITIVE's `MT^{-300}`) gives `T^{2+70+1−299}`. ✓
  * Rounding `X^{-1+o(1)}`. ✓
* **Spacing.** `Mn_sT^{-8}≤8XT^{-5}<X/T²=Y/T`, and `(Y,2Y)⊂(1,b)`. ✓
* **Third lift.**
  * Integrality: `dc²≡−4pbs≡−p mod n_s`.
  * `x₂=bsV`, `n_sV=p+dc²`, `(c,V)=1`.
  * Debt `(dc,dV)=d`, so the debt is c and the credit is bs.
  * Reduced debt: `(adc,x₂/e)=ad`.
  * CHARGE (2) holds with `x/k≍XT²`, `R≤X^{O(1)}`. ✓
* **Dichotomy close.**
  * Case 1: `≥(c|Ω|/l)/l^7` b. The deletions `O(|Ω|(T^{-1.98}+T^{-8}+T^{-100}))=o(|Ω|l^{-8})` are defined from b alone, before any q. ✓
  * Case 2: `≥(c|Ω|/l)/(CL/l)=|Ω|/L=X^{.999−o(1)}`.
  * §1's hypotheses at those b:
    * `P|F` from Ω;
    * `P≤X^{.1}` and odd;
    * the q lie in the same dyad, with `Pq≡−1 (4g)`;
    * the q exceed `2L^{80}`, so `t∤P` is automatic.
  * §1 retains exactly `⌈l^7⌉` primes, so arbitrarily high `I_b` (up to `≍L/l`) is covered. ✓
* **Strictness.**
  * `H/b∈(4,16.1)`;
  * `c<2Y=2X/T<X<b`.

### 2.4 Exact coverage of the case split (including the high-q branch)
* Every large hard p lands in at least one alternative.
* The alternatives are not exclusive, and the note says so.
* Case 1 makes no claim about the high-`I_b` b. Case 2 makes no claim about (6) at its b, because `T^{-1.98}>1/L` permits all `|Ω|/L` of them to be exceptional. The note's last paragraph says this correctly.
* There is no hidden third case.

## 3. Challenges
**(a) Sizes in §0.** "Two strict whole-debt decreases at polylog scale" conceals how small they are.
* The first is a bounded factor (`4<H/b<16.1`).
* The second is `≍T=(log X)^{10}=(1000 log log p)^{10}`.

§4's last paragraph only says "neither ... a fixed power". §0 should give these sizes.

**(b) The concentrated alternative is weak in absolute terms and heuristically absent.** A's points (a) and (b) become more important here, because the alternative now appears in a headline-shaped "either/or".
* Its drop is `exp(Θ((log log p)^8))`. That is far below the **unconditional** CHARGE §4 drop `exp(c log p/log log p)`.
* On A's random-F model the hypothesis (1) at a given `(b,g,P)` has probability `exp(−(8+o(1))l^7 log l)`.

So, heuristically, the dichotomy is the diffuse branch. That is a heuristic, not a proof. Stated honestly, the result is: "two polylog-scale strict drops, unless the launch incidences are absurdly concentrated on few b." That is a NULL.

**(c) Dependency precision.**
* The case split, (5) and the concentrated alternative use no Hughes. They rest on GRH, the progression PNT, DENSE §2/BIT §2, PRIMITIVE §4's (6), Kneser, the fundamental lemma and CHARGE §3.
* Hughes (through WIDE/CORREL) enters **only** the third level of the diffuse alternative.

The label says "§1 and the launch count §2 do not use Hughes", which is true but stops short of this sharper statement. Stating it would make clear exactly what a Hughes failure would cost.

**(d) Numerical vacuity misstated.**
* `w^{1/4}>4·10¹¹(ln 10w)^2` holds only for `log₁₀w>63.80`, i.e. `w≳6·10^{63}`. The bound `10^{46}` only drops the log factor, `(4·10¹¹)^4≈2.6·10^{46}`.
* "needs w>10^46" is literally true but misleading.
* "on the large branch" is wrong or at least unclear. This budget is needed for §§3–4, i.e. for the **diffuse** (small-multiplicity) branch, and hence for the theorem as stated.

**(e) Notation clash that reads as a contradiction.**
* In the Theorem's Concentrated bullet, "the first arrow of (4)" has `H≤17X`. The next sentence says "In (2) `H/d₀≥exp(l^8/4)` ... the price H ... new price Hb". These are different H's: §1's `(m+1)/4` with `m` a product of about `l^7/2` primes, versus §2's `(Pq+1)/4`.
* Lesser clashes:
  * e (the divisor of E vs PRIMITIVE's translation parameter, which the note avoids naming);
  * J (§1's stabilizer vs §2's prime count);
  * R (CUT's bank vs CHARGE's `Gu²`).

**(f) Robustness and falsifiers.**
* The F1–F4 screens are appropriate. The negative bit and the conductor-p large-prime saving both fail at odd squares, as F1 now says.
* Nothing here predicts small cases, so there is no finite falsifier. The toys below test only the exact algebra and the locks.

## 4. Required fixes (by location)
1. **Theorem, Concentrated bullet, and §0 Result (§§2–4):** rename §1's H, e.g. `H′` (and its `d₀′`) whenever it sits next to (4). State explicitly that it differs from the H≍X of the first arrow.
2. **§0 Scope, "Numerically vacuous":** replace `w>10^46` with "`w≳6·10^{63}` (the bare `w^{1/4}>4·10¹¹` already needs `>10^{46}`)". Replace "on the large branch" with "for §§3–4 (the diffuse branch), hence for the dichotomy".
3. **§0 Result (§§2–4):** give the sizes. The first drop is by a factor in `(4,17)`, the second by `≍(log X)^{10}`. The concentrated drop is `exp(Θ((log log p)^8))` in absolute terms, smaller than the unconditional CHARGE §4 drop; "superpower" refers only to the polylogarithmic b.
4. **§0 Scope:** carry A's fix 2. The hypothesis (1) is heuristically of probability `exp(−(8+o(1))l^7log l)` per `(b,g,P)`, so the concentrated branch is heuristically never the operative one (heuristic only). It is not implied by failure of MICRO (M).
5. **§0 Label (dichotomy):** state that the case split, (5) and the concentrated alternative are Hughes-free, and that Hughes enters only §3, i.e. the third level of the diffuse alternative. Add quadratic reciprocity to the §1 label (A's fix 4).
6. **§1:** apply A's fix 3 (orientation wording).
7. **§0 Review line:** update when the reviews land.

Recommended:
* in the Theorem, give the diffuse count as `≫|Ω|l^{-8}` with `|Ω|∼X2^J/B` (sharper than `X^{1−o(1)}`);
* mention once, in §2, that the reversal relative to DENSE §2 (`t>P`) is why the exclusions at `r|P` are automatic;
* rename the clashing J and R in §2.

## 5. Replays (scratch `mktemp -d` = `/tmp/tmp.xbNxm0wd0o`; `uv`, sympy; `ulimit -v 2000000`; each run under 15 s, one process)
* **Third-level algebra and lock (§4), 600 instances.**
  * Setup:
    * p is prime in the six classes mod 840, in `[10^16,10^18]`;
    * `g∈{1,2}`, `e∈{1,3,7,21}`, `a∈{1,3,5}`;
    * `b=4g e a²·{1,2}`, `s≤5`, `n=4bs−1`;
    * c is a root of `c²≡−4pea² (n)` with `1<c<min(b,30)` and `(c,a)=1`.
  * Asserted in all 600: integrality, `k₂≡3 (4)`, `0<k₂<p`, `x₂=bsV`, `nV=p+dc²`, `(c,V)=1`, `(u,x₂/G)=d`, `(au,x₂/e)=ad`.
  * Brute-force unrestricted minimum (both types, all `G|x`, all `d|x/G`, debts `≤c`):
    * In all **149** instances satisfying CHARGE (2), the minimum was exactly c, every minimizer was Type II, and credit bs was attained.
    * Off the lock, in 451 of 451 instances the minimum was also c. This is not needed.
* **§2-shaped first two levels:**
  * 10 instances at `p∈[10^13,10^15]`, all with minimum b and credit H attained, none in the lock range;
  * many toy draws had `k₁>p`, an artefact of the toy scale (`H²b²≫p`), which cannot occur asymptotically.
  * A's 650 replays already cover this step.
* **§4 span/annihilator implication, 3000 instances.**
  * Setup: `E={3,7,11,19,23}`, `b=4E·j`, `n=4bs−1` with `(n|p)=−1`, `p∈[10^9,10^11]`.
  * `(r/n)=1` held for every r in every instance.
  * Whenever no `e|E` made `−pe` a residue at every prime of n (40 cases), an odd nonsquare `f|n`, `f≤√n`, with all `(r/f)=1` existed (40 of 40).
* **Exponent ledger.** The vacuity threshold `log₁₀w=63.80` was computed with a bisection. The other constants above were checked numerically: 404000, 3·10¹⁰, ET/Markov, −.466, −.0397.

## 6. Coverage pinned
**Checked:**
* §0 (both Result/Label/Scope blocks and the screens);
* §2 line by line, including the DENSE §2 and PRIMITIVE §4 interfaces at `471e59584`;
* §3 at parameter level against WIDE §§1–3,7 (`eab23f878`) and CORREL §2.2,6 (`5b03c1cca`), which were reread;
* §4 line by line against PRIMITIVE §§1,5 and CHARGE §3 (2) (reread);
* the case split and its coverage;
* the §1 interface (hypotheses at the case-2 b).

The pins of WIDE, CORREL and CHARGE are unchanged up to `471e59584` (`git log` empty), and no z129/z131 note changed between `471e59584` and `1d6fdf7ac`.

**Not checked:**
* Hughes §§4–9 and the WIDE §§2.1–2.2 adaptations themselves (taken as input);
* the GRH, fundamental-lemma, Kneser and PNT statements (standard);
* the Lean GRH report;
* §1's internals beyond A's review;
* the rarity heuristic beyond A's calculation;
* asymptotic-scale numerics (impossible);
* onset;
* priority.
