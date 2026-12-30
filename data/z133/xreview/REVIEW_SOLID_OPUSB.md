# REVIEW_SOLID_OPUSB: hostile cross-lab review of z133 SOLID §§7–8 at `c876dbe31` (Opus, of Astra work)

Target: `notes/z133/SOLID.md` at `c876dbe31`. The diff `9be5d09a5..c876dbe31` touches only this note. It appends §7 (the
common high half and the arity transfer) and §8 (the quadratic veto on the cubic law). The `§0` addendum ("Result §§7–8")
is part of the same diff. There are **no lane scripts or data**. §§0–6 are unchanged from `9be5d09a5`, which
[REVIEW_SOLID_OPUS](REVIEW_SOLID_OPUS.md) (`cd161245a`) reviewed.

Inputs re-read:
* SPLICE at the cited pin `b953b0e10`, and the diff to the integrated reviewed SPLICE at HEAD (`141cdf529`), including its
  §7.2.
* REVIEW_SPLICE_OPUS (A) and REVIEW_SOLID_OPUS (A).

## Verdict: **ACCEPT-WITH-FIXES**. Triage **NULL** (agreed). STATUS delta: none (agreed)

* There is no CLAIMED proof or disproof of ES, so I sent no alert.
* There is one **substantive but locally repairable error**: §7's congruence `M≡−1 mod D` is false as written (Fix 1). The
  repair is a one-line change of the high-pool class, and no estimate changes.
* Relative to the stated inputs, everything else in §§7–8 checks: the Hölder diagonal control, the AM–GM coupling, the total
  variation transfer, the uniformity in the arity r≤K=⌊w^.01⌋, the SPLICE size changes, the tag choice (7), and the first
  moment (8).
* All other fixes concern pins, labels, wording and integration.

## 1. Line-by-line checks

### §7 setup
* **Tags.** They lie in `(w^40, w^40(1+w^−2)]`, so `P₀/P_*∈[1,(1+w^−2)^{J₀}]=1+O(w^−.82)`. The interval has about `w^38/log w`
  primes, far more than J₀. Each tag r≡3 mod 8 splits for exactly one of `−p` and `−2p`, because `(2/r)=−1`. That justifies
  the pigeonhole for g₀.
* **Sizes.**
  * The high prime is `V^{1/2}U^{2K}=X^{1+o(1)}`.
  * Over all tests, `M/Y` lies between `U^{1.5K}` and `U^{2K−1}` up to constants. I replayed this for K=100 and K=1000; it
    fits `(YU, YU^{3K}]`.
  * `A=H/j≥YU/(4J)>4B`.
  * `M≤Y^{1+o(1)}=p^{o(1)}`.
* **Pool separation.** Dyads for distinct r are separated by a factor `V^{1/(r(r+1))}≥V^{1/K²}`, so they are disjoint.
  All low primes exceed `Z^{w^.06}=exp(w^1.16)`. Low primes near r=K may fall below L⁸, as the note acknowledges ("omitting
  t equal to a fixed factor"). For such a fixed factor s dividing `(t+1)/4`, the gcd condition is automatic, since
  `H≡1/4 mod s`. Checked.
* **GRH sizes.** For a class mod D, the condition is `log(V^{1/r}/U)≫l/K≫w log w`, which holds. For the split test at p, it
  is `V^{1/r}/U≥L^{20−o(1)}` at r≤100, which beats `√x L²·φ(D)`. For r>100 the pool is retained only conditionally, as
  stated. This is honest, and the dependence on p is harmless: pools are fixed before B.

### §7 congruence: **error** (Fix 1)
* The tests use high ≡ −1 mod D, low-2 ≡ 1, low-3 and low-6 ≡ −1, and a low r with 4|r ≡ (3 mod 8, 1 mod J). Each
  product then has `M≡−P₀ mod D=8J`.
* The note checks only mod 8, where `P₀≡1` because J₀ is even and every tag is 3 mod 8.
* **Nothing makes `P₀≡1 mod J`.** The tags are drawn at random from the split subpool (§8). J has `⌈10w⌉` prime factors of
  size about w⁵, so `φ(J)=exp(Θ(w log w))`. That is far too large to impose 1 mod J on tags of size w⁴⁰.
* §1 handled exactly this point with `a′=−(P₀a)⁻¹`, and so does SPLICE §7.2 (integrated) with D_SOL=8J.
* Without the fix, `J∤H`, so `A=H/j` is not an integer and the launch (1) is undefined. All the transfer arithmetic of §7
  then collapses.
* Toy replay: with J=7·11·13 and six random tags 3 mod 8, `P₀·(−1)·1≡−1 mod 8J` held in 0.15% of draws. With the high class
  set to `−P₀⁻¹ mod D`, all three test shapes give −1, and the new class is 7 mod 8.
* No other step uses the high class: the high–high count needs no congruence, and the launch residues mod t are unaffected.

### §7 counts (5) and the mixed counts
* **Normalized lengths.** The modulus of an r-tuple is `≤2^{r+1}Y/U^r`, so every root class is an AP of length at least
  `U²/8`, uniformly in r≥2.
* **Bonferroni at order w^.05.**
  * The rounding is `Z^{w^.05}=exp(w^1.15)`, which is `o(ρε^{10}U²)` since `U²=exp(2w^1.155)`.
  * The truncation is `(C log w)^k/k!=o(ρε^{10})`.
* **Repeats.** They cost `r²·max(2/s)/λ`, which is negligible uniformly in r≤K.
* **Mixed and high–high counts.**
  * These reduce to §4's Fourier argument over the last high prime mod P₀. I checked the exponent bookkeeping: with
    `M≤YU^{4K}`, the requirement is `.4w^1.17>3K w^1.155+w^1.16+…`, which holds **only from log w≈411**.
  * At `4K log U=4w^1.165` versus `w^1.17` the margin is a single factor `w^.005`. It is valid asymptotically but very
    thin, so the onset deserves a clause.
  * The ET frequency count `o(J₀)` and the union over exp(O(w^1.16)) values of d carry over unchanged.
  * The launch misses `O(exp(−.4w))` are `≪ε^{10}=exp(−10w^.04)`.

### Hölder diagonal step
* `m^r−(m)_r≤r²m^{r−1}`: replayed for all r<40 and m<400, with no failures. For m<r it needs m≤r², which holds.
* The inequality `S≤1+O(ε^{10})+r²λ^{−1}(|E₁|/W)^{1/r}S^{1−1/r}` is algebraically correct; I rederived it.
* The coefficient is at most `exp(2log r+O(w log w)−.115w^1.1/K)`. It is o(ε^{10}) for r≤K=w^.01 (onset log w≈121).
* The note's "log Z/K≥w^1.09 versus log(1/λ)=O(w log w)" is right. Here `log φ(D)≈50 w log w`.

### AM–GM coupling
* **Weights.**

  | test | weights `a_i` | sum |
  |---|---|---|
  | high and low 2 | 1/2, 1/2 | 1 |
  | high, low 3, low 6 | 1/2, 1/3, 1/6 | 1 |
  | high and low r (4\|r) | 1/2, r/2·1/r=1/2 | 1 |

  So each sum is 1, and every positive weight is at least 1/6.
* **The live mixed count.** It is at most `∑_{E₁}∏N_i^{m_i}`, and every live observation lies in E₁ when there is no
  bridge. Checked.
* **The gap inequality.** It is `∑a_iT_i−∏T_i^{a_i}≥Var_a(√T)=∑_{i<j}a_ia_j(√T_i−√T_j)²`, because `(∑a_i√T_i)²≥∏T_i^{a_i}`.
  This is correct, and I replayed it on 2·10⁵ random instances with no failures.
* **Total variation.** Cauchy gives `∑|T_i−T_+|≪ε⁵W`. Adding the diagonal and the off-E₁ factorial mass, each O(ε^{10}W),
  gives TV O(ε⁵), which is better than the claimed O(ε⁴). The final `(1+O(ε/r))T^{1/r}` holds with cost Kε⁴=o(ε). Checked.

### §8 and the SPLICE interface (§§1–3 at `b953b0e10`)
* **Classes and ranges.** The low-3 primes are 7 mod 8 and lie in `(L^600,L^700)`, at about `L^{666.7}`. The tags lie
  below `(log L)^{10000}` (BACKBANK's primes) and the q's above it, so `(y,m)=1` holds as in SPLICE.
* **Exponent checks with K_sp=4·10⁶.**
  * `600K_sp=2.4·10⁹>2·3.55·10⁸+4011`. This covers both `G/D₀>y` (which needs only `>3.55·10⁸+4019`, including `D₀≤L⁸`)
    and `y²=o(m)`.
  * `log G≪l·(K_sp+2l/w^1.1)≪l²/w^1.1`.
  * `a≤L^{4001}` and `4at≤L^{4100}` are unchanged.
* **Veto threshold.** The §3 length `K_sp+dim W+1` with `dim W≤ω(B)` gives a veto when `N≥K_sp+ω(B)+2`. K_sp is even.
  Checked.
* **Small N.** On E₁, `(K_sp+3l/w^1.1)³·Z^{−.115}≪ελ₃³`, since `l³=e^{3w}` against `Z^{.115}=e^{.115w^1.1}`. Checked.
* **Hypotheses nest.** §8's hypothesis (no chain with debts `≤exp(Cl²/w^1.1)`) contains §7's no-bridge hypothesis, because
  the §1 debts satisfy `A≤Y^{1+o(1)}`. So the TV transfer of (6) to the other laws is legitimate. The note leaves this
  implicit (Fix 4).

### Tag choice (7)
* **Characters.** For squarefree d>1 supported above Z, `r↦(r/d)` is a primitive nonprincipal character mod d. Its twist at
  8 and pairwise quotients are nonprincipal.
* **GRH error.** In the short interval it is `O(w^{20}(w³)²)=w^{26}` against a main term of about `w^{38}/log w`. Checked.
* **Gram threshold.** It needs `2(.9c)²>c(1−c)`, i.e. c>0.382, and c≥1/2 holds.
* **Constant signs.** For d≠d_*, `P(constant sign)≤2(.95)^{J₀}=2e^{−.0513J₀}`. Over d≤e^{w³} the 1/d-weighted sum is
  `O(w³e^{−.0513J₀})`, so Markov gives a tag choice with `≤e^{−.04J₀}/2`.
* **d beyond e^{w³}.** The bound is deterministic: `2^{1−J₀}φ(P₀)` constant-sign classes mod P₀ times about `2e^w` dyads
  gives `e^{−.69J₀+w}`. Checked.
* **Reciprocity.** It contributes the common sign `(−1)^{(d−1)/2}` because r≡3 mod 4. Checked.
* **Deleting d_*.** It costs `O((1/Z+1/U³)/ρ)` on cubic progressions of length ≫U³. When the prime divides the modulus it
  costs zero, since `q|B` and `q|F(B)` would force `q|4pg₀`. Checked.

### First moment (8)
* **Small d.** The modulus is `dP₀q≤Y^{5/6+o(1)}`, with 2D₀ classes. The cost is `(D₀Y/P₀)λ₃e^{−.04J₀}=Wλ₃e^{−.04J₀}/ρ`.
* **Large d.** With `e=B/d≤√(2Y)`, the two roots at each tag have opposite Legendre symbols (r≡3 mod 4; replayed, 0
  failures). So `(B/r)=(d/r)(e/r)` fixes the root at every tag, leaving 4 classes mod P₀q per e. The cost is
  `O(Ylλ₃/P₀)=Wλ₃·l/(D₀ρ)≪Wλ₃e^{−.035J₀}` because `D₀=e^{.693J₀}`.
* **Small N on V₀.** `exp(.02J₀)·(8)` is `o(εWλ₃³)` because `λ₃^{−2}=e^{O(w log w)}≪e^{.015J₀}` (onset log w≈73).
* The claim "(8) only used the tag half" is accurate. (8) is a first moment, which is consistent with a full third moment,
  since N≤L/l pointwise. It is not a contradiction.

### Poisson diagnostic ("where it stops")
* `E(N)_m=μ^m` was replayed symbolically for m≤4. Hence every mixed factorial moment equals `δ^{1−∑m_iα_i}∏λ_i^{m_i}`, and
  every critical one matches the full model under total concentration.
* This also shows that §7's TV conclusion is extremely **non-generic**. In an unconcentrated Poisson world the low-r and
  high laws are almost singular, because under the high law `P(N_r≥r)≈λ_r^r`. §7 is a rigid alternative, not a plausible
  state. That is consistent with NULL.
* The `r log(r²/λ)` versus sparsity obstruction to reaching `log q=w^{O(1)}` is correct.
* Remark (optional): (8) gives `#{B∈V₀:N≥1}≤Wλ₃e^{−.035J₀}`. That is a sparser support than (2) (`e^{−cw^1.18}` versus
  `Z^{−.115}`), but J₀≤w^{1.2−o(1)} keeps it at `w^{O(1)}` in log. So it does not move the stop, and the note's conclusion
  stands.

## 2. Challenges

1. **Is §8 new relative to the integrated SPLICE §7.2** (`c796700b4`, which predates `c876dbe31`)? SPLICE §7.2 already
   derives a single veto d, stronger in kind: (12) holds on all prime factors through the cutoff and gives `(d/r)=1` on the
   high primes. It does so on a SOLID §1-type low–low triple law, with exp(.01J₀)<d and B/d bounds. What is new in SOLID §8:
   * the veto under the **cubic** pool and, via §7, under every arity law;
   * the forced multiplicity `N≥exp(.01J₀)`;
   * the first moment (8).

   §8 does not cite SPLICE §7.2. It should, and it should state the difference (Fix 3).
2. **Label scope.** §0's "Failure of the SPLICE join" conflicts with the named **Join** of SPLICE §5, which is the
   DIRECT §7 special-bank dichotomy. §8 uses only SPLICE §§1–3 plus §5's Gram method. Reword (Fix 2).
3. **Previous pin.** The fixes of REVIEW_SOLID_OPUS (A) to §§0–6 are **not** present at `c876dbe31`: the orientation
   quantifier, the low-pool wording, the TENSOR re-pin, the label additions and the onset clause. The cited SPLICE
   `b953b0e10` and BACKBANK `d3012fea6` are pre-review pins.
   * SPLICE's reviewed fixes (`bedad8ac1`, `141cdf529`) touch §4's padding and the `(y,v)=1` justification, not the §§1–3
     statements used here.
   * The `(y,v)=1` fix holds here too: y is a unit mod 4a and v=B².

   So the substance survives, but the pins should move to the integrated versions with a recheck sentence.
4. **Vacuity.** Every estimate in §§7–8 is asymptotic in w:
   * K≥100 needs w≥10^{200} (log w≥460.5);
   * the §7 discrepancy needs log w≳411;
   * §§1–6 already need log w≳534;
   * SPLICE needs L≳6·10^{10}.

   No effective claim is made, but say so.

## 3. Required fixes (by location)

1. **§7, pool classes / "All products satisfy M≡−1 mod D".** Give the high pool the class `−P₀⁻¹ mod D` (it is still 7 mod 8),
   as in §1 and SPLICE §7.2. Alternatively choose tags with P₀≡1 mod J, but that is infeasible at these sizes. Then
   re-state "All products satisfy…" with the reason `P₀·(−P₀⁻¹)=−1`.
2. **§0, Result §§7–8.**
   * Replace "Failure of the SPLICE join" by "absence of a SPLICE §§1–3 chain to b with all debts `≤exp(Cl²/w^1.1)`".
   * Prefix the first sentence with its hypothesis: no §1-type bridge for the §7 tests.
   * Name the classes: low-3 primes 7 mod 8 in `(L^600,L^700)`; `K_sp=4·10⁶`.
3. **§8 (and §0).** Cite SPLICE §7.2 (`c796700b4`/integrated `141cdf529`) and state what §8 adds:
   * the cubic and all-arity laws;
   * `N≥exp(.01J₀)`;
   * the first moment (8).

   Also state what it lacks relative to SPLICE §7.2: no all-factor odd character (12) and no high-prime sign.
4. **§8, first paragraph.** Add one sentence: the §8 hypothesis contains §7's no-bridge hypothesis (the §1 debts are
   `Y^{1+o(1)}`), so §7 applies.
5. **§0 Label.**
   * Add the elementary inputs: Hölder, weighted AM–GM, Cauchy–Schwarz, Markov, Gram/Bessel and quadratic reciprocity.
   * Cite SPLICE §5's Gram/tag method alongside §§1–3.
   * Re-pin SPLICE to `141cdf529` and BACKBANK to its integrated reviewed version (`7b98c2cae`), with a one-line recheck
     that the §§1–3 and §§9–11 statements used are unchanged.
6. **Integration.** Apply the still-open fixes of REVIEW_SOLID_OPUS (A) to §§0–6. Update `Review:` to cite both reviews.
7. **Scope.** Add "numerically vacuous; §7 needs K≥100, i.e. log w≥461".

Recommended:
* (R1) §7: state that the TV bound is O(ε⁵), which the proof gives.
* (R2) Avoid the T/T_i/T_+ overload: T is the ET frequency in §4, T_i the normalized powers and T the high value in §7.
  Also avoid the N overload (§1's N versus §8's N=N₃).
* (R3) §8: optionally record the sparser support corollary of (8) (§1, last item) and why it does not move the stop.

## 4. Falsifiers and screens

* F1–F4 of §6 still apply. §§7–8 use the same launch, so they do not cover odd unit squares, and nothing is claimed for
  8/131, 8/241, 4545, 409, 2521 or 3361. p stays fixed.
* §§7–8 produce no payment, no ★/López/II₁, and no exclusion of concentration. The note says so ("No new diffuse-branch
  assertion"; "is still missing").
* The scope claims are not oversold apart from Fixes 2–3.

## 5. Coverage pin

Checked:
* SOLID §§7–8 and the §0 addendum at `c876dbe31`, line by line.
* The SPLICE §§1–3 interface at `b953b0e10` (size, class, K_sp and BACKBANK-range changes), and SPLICE §5's Gram method.
* The diff to the integrated SPLICE, including §7.2.
* Consistency with SOLID §§1–5 as reviewed in (A).

Replays: one process each, `ulimit -v 2000000`, `timeout 45`, uv with sympy/mpmath, scratch `mktemp -d` =
`/tmp/tmp.nerDjoUldd` (`c.py`, `o.py`, `k.py`; not committed):
* the weighted AM–GM variance gap (2·10⁵ random cases, 0 failures);
* `m^r−(m)_r≤r²m^{r−1}` (r<40, m<400, 0 failures);
* the M mod 8J toy, showing the Fix 1 error and its repair;
* the opposite Legendre signs of the two roots at r≡3 mod 4 (4 primes p, g∈{1,2}, r<600, 0 failures);
* the Poisson factorial moments (symbolic, m≤4);
* the M/Y exponent ranges;
* the onsets: discrepancy ≈411, Hölder ≈121, small N ≈73, K≥100 at 460.5 (all log w), and SPLICE L≈6.5·10^{10};
* the exponent arithmetic `600K_sp>7.1·10⁸`.

Not checked:
* the full reproof of the §4 Fourier/Bonferroni estimate with r/2+1 primes (only the exponent bookkeeping);
* the §3 launch with up to K fixed factors (only its structure);
* the (2) absolute bound (inherited from TENSOR via review A);
* SPLICE's middle lock and CHARGE §3 minimality (relied on SPLICE review A);
* BACKBANK §§9–11, the Dirichlet GRH, Dedekind ERH and Hecke inputs, and the external Lean reports;
* any numerical test at actual scales (infeasible);
* priority.
