# REVIEW G — BACKBANK §§13–17 at `d3012fea6` (hostile, cross-lab: Opus on Astra)

Reviewer: Claude Opus (side agent z133-rbackbankg). Object: `notes/z133/BACKBANK.md` at `d3012fea6` (diff `642ebe5f0..d3012fea6`:
only this note changed, +114/−1, adding the §0 §§13–17 Result/Label line, the triage change and §§13–17; no scripts or data in the diff).
Interfaces read: HOP §7 at `05aa09888` (the cited pin) and at `2e0e6fdf4` (diff checked), CUT §§0,2–4 and KIT §1 at `d3012fea6`, and BACKBANK §§9–11 as the interface for §17B.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical gap in §§13–17 at the level checked. All fixes are about labels, scope and notation. No CLAIMED proof of ES. Nothing is claimed beyond one jointly engineered path per p.
**Triage:** NULL, as proposed (an engineered path with a terminal whole transfer; nothing about arbitrary minima, nothing at ES level). STATUS delta: none. Agreed.

## 1. Coverage

| item | how checked |
|---|---|
| §14 scales, (16), all exponent inequalities | by hand, then replayed numerically (script below) |
| §14 three-prime `m_R` modification of HOP §7.2 | line by line against HOP §7.2 (units, pole check, Cauchy over (V,4V], arc, count) |
| §14 per-m count for n (Cauchy/Weil, ET through `M^.07`) | by hand: powers −.1175, −.1025; discrepancy `≍M^−.07` < arc `M^−.062` |
| §15 (18) second moment, both kinds of pair, 2-D ETK, the differencing by multiples of D | line by line; exponents replayed; toy numerical sanity check |
| §15 (19) Cauchy step | by hand: `(N W M^−.062/log²)²/(W N² M^−.124)=W/log⁴` |
| §16 (20) first moment, fourth/second moments of U₁,U₂, Hölder 3, 3/2, deletion `δ^{1/4}`, rough-y sieve | by hand |
| §17A CUT §§2–4 at `X_CUT=Y`: actual moduli 4ys−1 against CUT's progression/multiplier conditions; scale-dependent comparisons; last lift identities; reduction to squarefree coefficient; cost `t^−4.95` vs `t^−4` | line by line against CUT text |
| §17B: removal costs, high-order fibre collision count, low-order support expansion, sampling, the final §9 transfer | line by line against §§9–11 and KIT §1 |
| §13 | read; class conditions, the size of j, the lock bounds and the chain (15) checked |
| Quantifiers in §14 and §17 | checked (below) |
| Not checked | §§1–12 (not redone, as instructed, except §§9–11 used as statements); the internals of CUT/WIDE/CORREL/PRIMITIVE/Hughes; KIT §7.2 Kummer explicit formula and ERH; CHARGE §3 lock proof; HOP §§1–7 internals beyond §7.2 (relied on HOP reviews E/F); no brute-force minima at toy levels; no onset or priority audit |

## 2. Main deductions, line by line

**§14 scales.** `.5005·1.878=.939939<.94`, so `F/y_R^.5005 ≫ M^{6.1·10^−5}/8 ≥ L^.61/8→∞` (thin, but a genuine power). The strict decreases hold: `y_{R−1}≍M^{1.8945} > y_R≍M^{1.878} > y≍M^{1.7719}`. For `i=R−1` we have `F_R≍M=M_{R−1}^{.995}` and `.995/1.885=.5279>.525`. The dyads of `m_R` sum to exponent 1. In units of `M_{R−1}` the first prime has exponent .24875 and `b₁,b₂` have .3317 and .4146, so all are units at `m_{R−1}` and `2U<M_{R−1}^.25`. The count is `.995−.112=.883` in `M_{R−1}`, i.e. `.887` in M, which is ≥ .87. Also `Y∈[L^17719, L^17808]`. All of this is correct.

**§14 per-m count.** With `U=W^.25=M^.235` and `V=M^.705`: m's smallest prime is about `M^.25 > 2U`, so the poles in the b-correlation are distinct at all three primes. Every `j≤M^.07` is a unit. The nonunit removal `U V/M^.25=M^.69` is negligible against `M^.878`. Correct.

**§15.** For pairs sharing a prime there are `O(N M^.75)` pairs and the single bound applies. This needs `N≫M^.812`, which holds. For coprime pairs, D is the product of the two distinct `M^{1/3}` primes, so `(D,Q)=1`. The shifts by `jD` cancel the D-component exactly. For j prime to Q, at each prime of Q the function `(F+jD)^{-1}−F^{-1}` has two distinct simple poles, and the excluded nonunits coincide with those poles. Completion is legitimate since `W<Q≍M^{4/3}`. `1/H` and `√Q/W` are both `M^{−.2733}`, giving `M^{−.1367}` after the square root, which is less than `M^{−.125}`. ETK through `M^.126` gives `o(M^{−.124})`. Correct. In a toy test (M=10⁶, six coprime pairs of three-prime moduli) the normalized inverse sums mod mm′ were of square-root size (`≈1/√N`), and the joint box counts matched the product prediction within 2%.

**§16.** The prime lists have moduli ≤16W and ≤4W^{1.5}, both `≪Y/B` (since `1.5<1.885`), and the harmonic dyad sums are bounded. Hölder gives `∑I^{4/3}≪Y/B`, and the deletion cost `(Y/B)δ^{1/4}` follows. The first moment `#𝒩·Y/(4WB)` gives `(Y/B)(log M)^−4`. Correct.

**§17A: CUT §3 input against the actual moduli (requested focus).**
* Here CUT's b is y, and the actual moduli are exactly CUT's `n_s=4ys−1`, with y in a fixed Ω-progression `v mod B`, `B=RP`.
  * `R|y` gives `n_s≡−1 mod R`.
  * `y≡v mod P` makes `(4ys−1,P)=(4vs−1,P)=1`, CUT's multiplier condition.
  * `D²E|y` gives `eD²|ys` in CUT §4.
* Compatibility with the labels: `(B,n)=1` since B has primes `≤2Z^40=(log t)^{O(1)}` while n's primes exceed `W^.25`. There is no parity conflict: the n-level lift with G=1 needs no condition on y, `(y,V)=1` is automatic, and `4|y` is harmless.
* CUT §3's exception is a relative mass over all of ℬ. The note does **not** assume the exceptions avoid the thin set of arrivals. It uses the deterministic 4/3-moment bound, which is the right device: cost `(Y/B)(T^{−1.98})^{1/4}=(Y/B)(log Y)^{−4.95}` against the lower bound `(Y/B)t^{−4}`. The margin is only `t^{.95}`, but it is a margin. CUT §4's further `T^{−8}` and `T^{−100}` are smaller.
* The scale-dependent inputs pass:
  * GRH large-prime use: `L≤x^{1/17000}<x^.0011`.
  * `4suB<U⁴` and `log B<log U`, as in CUT, with `l=log Y`.
  * `B√(8YT²)=o(Y)`.
  * The conductor `4suBq′<p`, so the p-twist stays nonprincipal.
  * The construction of g and P in CUT §2 uses only the parity trick at primes with `(2/r)=−1`, so no GRH at tiny conductors is needed.
* I could not find a CUT comparison that uses `X=L^1000` other than through `L≤x^c`. KIT §1 performs an analogous reparametrization of CUT.
* Final lift: `4Gu²=4ys·dz²≡dz²≡−4pGd=−4pys≡−p mod n_s`. Also `n_s x=ys(p+dz²)`, and the gcds are `d` (unreduced) and `ad` (reduced). The exhibited lift (coefficient `ea²`) attains the locked minimum z with credit `ys⊇y`; the squarefree-reduced lift has credit `ys/a`. This is the same convention as CUT §4. `F_end/y=s≤T²`. Correct.

**§17B.**
* Removal costs: bank primes `O(Y n_A/L^900)`, squares `O(Y/Z)`. KIT's P has primes at about `w^{36}<Z`, where w is KIT's `log log X` (≍ `log t` in this note), and `n_A=⌈exp(w^{1.2})⌉ ≥ exp(w^{1.15})`. Rough y is odd and coprime to `2gP`.
* Miss implies near: `2y·exp(−n t^{−1000}/4)=o(1)`.
* Sampling: failure probability `≤2h t^{−400}`, giving the factor `(1−o(1))^{−1}`.
* High order: the fibre has size `≥2^{h−1}U/(2Y)>U²`. The values fall in a chordal ball of radius `ht^{−300}=o(1/J₀)`, so `O(U/J₀)` residues occur. Each difference has `O(t^13)` prime divisors. This gives `O(t^13U/J₀)` primes l per d, and `O(Yt^{−86})` in total.
* Low order: conductors are charged by `2Y/f≤2Y∏U_i^{−1}`. Dropping distinctness before expanding the nonnegative weight is fine. The bounds are `t^{−4000}` per nonconstant factor (with `log U_i=O(t)`, `U_i≥t^{10000}`) and `2J₀²` per constant factor. With `j=O(t/log t)`, the total is `O(t^{−3999})`.
* Deletion: `Y(t^{−80})^{1/4}=Yt^{−20}`, against `Yt^{−4}/log t`.
* Final §9 transfer: y odd, so `y|(m+1)/4=H`; the debt is b, and `F_end=p^{o(1)}`. Correct.

**§13.** n is prime `>L^20` and k's primes exceed `L^100`, so kn is rough and Dirichlet GRH suffices given the bank (§9). Both conditions are reduced unit classes since `(4A,k)=1`. We have `c≤p^.06`, `A y_j=c/4≤p^.08`, and `j≍.06L/(20 log L)`. Then y odd gives `y|H`, and `b<L^{2000}<y`. Correct.

**Quantifiers.**
* The prefix through `m_{R−1}` and its root are fixed once. 𝓜 consists of the continuations, and each `m∈𝓜` re-settles `y_{R−1}`, so `K_{R−1}` depends on m (a separate path per m, as the note says).
* 𝒩 consists of distinct n, each with one fixed m; y is chosen last.
* In A, p is arbitrary large. In B, the bank is given, with no existence claim.
* M is fixed before the path is built.
* No growing-index use of fixed-index estimates.
* Strict decreases of locked minima force all levels to be distinct.

All of the quantifier statements are consistent with the text.

**Replays.** Scratch in `mktemp -d`, `uv --with sympy`, each run under 45 s. Toy prime `p=1773560837480881≡1 mod 840`.
* 150 random trials gave 298 identity checks with 0 failures. They covered:
  * three-prime `m_R` with its root and `s≡r_mF^{−1}`: integrality, `K≡3 mod 4`, exact gcd `F_R` and debt `y_R`;
  * the n-level: exact gcd F;
  * the A-type label `4ys−1` with e=a=1: `n_sV=p+dz²`, credit ys, debt z.
* 3 B-type §9 transfers (`m≡−1 mod 4y`, `m|b²+4p`) passed: `y|H`, `(I,b)=1`, exact credit H.
* No minima were brute-forced; locks are the CHARGE §3 input.

## 3. Plausible failure points stressed (all survived)

1. **CUT exceptions concentrating on arrivals.** Handled deterministically by the 4/3 moment, with no independence assumed.
2. **`.5005` margin.** It is a fixed positive power, `M^{6.1·10^{−5}}`, and suffices since `M≥L^{10000}`.
3. **(18) needs the full square of the arc** (`M^{−.124}`). The differencing supplies `M^{−.1367}`, the single-frequency part `M^{−.25}`, and the shared-prime pairs need only `N≫M^{.812}`.
4. **Completion when the modulus is far above the interval** (`mm′≍M²≫W`). This is why D is introduced, and the shift by multiples of D works.
5. **Composite second factor in HOP's Cauchy step.** Unique factorization across disjoint dyads gives weight ≤1 per integer.

## 4. Required fixes (by location)

1. **§0 Result/Label (§§13–17), the sentence "§14–16 supply and §13's separate HOP §6 join PROVED rel. …".** It is garbled and mislabels §13. Split it:
   * §§14–16: PROVED rel. Dirichlet GRH, HOP §7 at `05aa09888`, CHARGE §3, CRT, Cauchy, Hölder, ETK, differencing, rational Weil and completion. §16's rough-y variant also uses the lower linear sieve and Mertens; add them.
   * §13: CONDITIONAL on a supplied KIT §1 bank (hypothesis, not asserted to exist), via §9 with Dirichlet GRH, the upper and lower linear sieves and Mertens at the rough modulus kn, plus HOP §§1–6 at `05aa09888`.
2. **§0 and §17A label.** Say that A inherits CUT's **full dichotomy label for §§2–4**: WIDE/CORREL/PRIMITIVE §§1,4,5 internals and their inputs, the Hughes proof adaptations, Perron and Borel–Carathéodory, and the E-construction of PRIMITIVE (6) at the new scale. Not just "Hughes adaptations". Also state that the rescaling `X_CUT: L^1000→Y∈(L^17000,L^18000)` is a new, unreviewed internal adaptation. CUT itself records that its last fixes were not re-reviewed.
3. **§14 bullet A: "under CUT's §3 inputs".** This conflicts with §0 and §17A ("§§2–4"). §4 (the E test and PRIMITIVE §1) is also used. Change it to "CUT §§2–4 (setup, §3, first part of §4)".
4. **§17B input list.** It uses the unsifted law at orders ≤J₀, hence KIT §7.2 Kummer estimates (Dedekind ERH), plus the lower linear sieve and Mertens from §16. Point to §0's B label explicitly. B also inherits §§9–11 as statements.
5. **Notation (form).** §§13–17 reuse symbols with new meanings without a reset:
   * W (versus §1's `exp(10^−6J)`) and t (versus `t∈{1,h}`);
   * three different pairs (U,V) within §14 and §16, and CUT's U in §17A;
   * H in §15 versus H in §1, §13 and §17B; Q and D in §15 versus §1's Q and CUT's D (`D²|y` in §17A);
   * N in §14 versus `N=p+64z²`; h in §17B versus the prime h of §1; l and w in §17A versus §9's w.

   Add a "Notation resets" line at the start of §14 (as §9 does), with local names for §15's D, Q, H and §17A's imported CUT symbols.

## 5. Optional

* Optionally re-pin to HOP `2e0e6fdf4`. Its §7 changes relative to `05aa09888` are expository: the explicit `q₁` unit comparisons that §14 reuses, Weil `≤4√l`, and "exhibited minimizing credit". Both pins are compatible with §14.
* Say in §17A that the exhibited final credit `ys` belongs to the non-squarefree coefficient `ea²`, while the reduced lift has credit `ys/a`, as CUT §4 does.
* Note the numerically vacuous onset that A inherits from CUT (`w≳6·10^63`).
