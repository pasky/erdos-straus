# REVIEW_WIDE_OPUSE — independent hostile review of WIDE §§4–6 (and §0 additions) at `0c563b8d6`

Reviewer: Claude Opus (cross-lab reviewer of Astra work), side-agent z131-rwidee.
Object: `git show 0c563b8d6:notes/z131/WIDE.md`, diff `2e93b544e..0c563b8d6` (only `notes/z131/WIDE.md`: §0 Result/Label/Scope for §§4–6, new §§4–6; §§1–3 unchanged, no scripts or data in the diff).

**Verdict: ACCEPT-WITH-FIXES** for §§4–6 as *PROVED relative to WIDE §1 and the cited sibling notes*. I found no mathematical error in §§4–6 and no CLAIMED proof of ES. The required fixes concern labels, scope and wording. One structural point about iteration (D below) should go into Scope. **Triage: NULL (partial descent input).** It supersedes COSINE §4's count `X exp(−L^.60)` of distinct final debts with `X exp(−O(w log²w))`. This is an internal quantity, not in STATUS. STATUS delta: none. WAVES line only.

## 1. Coverage

**Checked by hand, line by line:**
* §4: the three-level chain, its integrality, the classes mod 4, the ranges, and credit and debt. I also checked the lock inequalities of CHARGE §3 (2) at all three levels, and the size of `D` and `Q₀`.
* §4.1: the small and large ranges of (5) and the exponent bookkeeping.
* §4.2: the `g₀` choice and `|Ω|`.
* §5: the supply conditions on `t`, the root discrepancy via the `Q₀` cosines, the pair-count lower bound and its exponent, and the weight conversion via COUNT (1)/(5)/(6).
* §6: the size of the `s` set, the sign-theorem parameters (μ, exceptional mass), the deduction from the signed-rank deletion to the `f` set, the reciprocity `(r/n)=1`, the parity requirement, the COVER interface (ρ, γ, `D₀`, interval fit, union bound over g) and the distinct-debt Cauchy argument with COSINE (7).
* Interfaces read at their pinned commits: CHARGE §3 `a0563abc2`, COVER §§1–3 `34d59edc1`, COUNT §§1–4 `1aff9c7d1`, DENSE §§1–3 `265005188`, FLIP §3.1 (F-only variant) `5adf09fca`, COSINE §4 `51ae2e9cb`.

**Replayed (one process, `ulimit -v 2000000`, `timeout 90`, scratch `mktemp -d`, uv + sympy, total under 1 min):**
1. Constants:
   * `D(.6)=.0935046`, `η+(1−η)D(.6)=.0935055<.094`.
   * `D(.9)=.0051755<.0052`.
   * `.9 log 2=.62383>.60`.
   * `.421·.233=.098093`, with `−.098093+.00002<−.094`.
   * `10 log 2=6.93`, `10 log .51=−6.73`.
2. The mean of `|cos(2πa/ℓ)|` over nonzero `a`, for all primes `3≤ℓ<400`, is at most `.636<1/√2`.
3. The `g₀` trick: for 20 Mordell-class primes `p≈10⁸` and every prime `r<3000` with `r≡±3 mod 8`, exactly one of `(−p/r)`, `(−2p/r)` equals 1. There were 0 violations.
4. **The signed-rank deduction of §6** (the key elementary step), on 3,000 random `n=4bs−1` with `D|b`, D a product of 2–6 primes in `[5,80]`:
   * `(r/n)=1` in every case.
   * In all 548 cases where the D-columns fail to span the parity hyperplane, an odd nonsquare `f|n` exists with `f≤√n` and `(r/f)=1` for all `r|D`. It was found by brute force in 548 of 548 cases.
   * Whenever the span is full and `(−p/n)=1`, a `g|D` exists with `−4pg` a square at every prime of n: 1,224 of 1,224 cases, 0 failures.
5. **The chain identities of §4** for 96 toy chains at `p≈10⁸` in the Mordell classes, with `g₀∈{1,2}` both exercised:
   * Level 0 (`k₀=(p+4H²)/t`, t prime `≡3 mod 8` with `(H,(t+1)/4)=1`) gives (credit, debt) = `(1,H)`.
   * Level 1 (`m=4H−1≡−1 mod 4g₀`, `m|b²+4pg₀`) gives `(H,b)`.
   * 55 full chains also reach level 2 (`n=4bs−1`, `g|b`, least root `c<b`), giving `(bs,c)`.
   * In every case k is integral, `≡3 mod 4` and lies in `(0,p)`, and the `d=(u,x/G)` formula gives exactly the stated credit and debt.
   * Before I restricted to `4Hb²<p`, 55 toy draws failed only `k₁<p`, a toy-scale artifact. The asymptotic sizes give `Hb²=p^{.15+o(1)}`.
   * As information only, the exhibited debt equalled the brute-force unrestricted minimum at levels 0/1/2 in 43/54/53 of 55 chains. CHARGE (2) does not hold at toy scale, so this neither tests nor refutes the lock.

**Not checked:**
* WIDE §§1–3: the growing-K uniformity of the Hughes adaptation, the cross moment (3), and the unsigned model of §3. §§4–6 use §1 as a black box, and I verified only that §1's hypotheses are met in §6.
* Hughes arXiv:2612.15815 itself, and GRH.
* Full re-audits of the internals of COUNT, FLIP, DENSE, COVER and COSINE. I checked only the adaptation claims made in WIDE.
* Any asymptotic numerical realization, effective onset or priority.

## 2. Substance: the main deductions

**§4 chain.** I checked these by hand and by toy computation:
* `t x₀=p(t+1)/4+H²` gives `(H,x₀)=1` from `(H,(t+1)/4)=1` and `H<p`.
* At level 1, `m x₁=H(p+(H/g₀)b²)`, so `x₁=HV` with `mV=p+(H/g₀)b²`. This holds because `4H≡1 mod m` and `(m,4g₀)=1`. Then `(V,b)|p`, `d=H/g₀`, credit H and debt b.
* For `g₀=2`, `m≡7 mod 8` makes H even, so `k₁≡3 mod 4` still holds.
* Level 2 is the same with `g|D|b`, g odd.

The CHARGE §3 (2) left sides:
* Level 0: at most `L^{O(1)}p^{.4}`.
* Level 1: `(x/k)²R²W⁴≈p^{.1+.4+.2}`.
* Level 2: the same, with `s²≤L^{.9}`.

All are `≤p^{.7+o(1)}<k≈p^{.95−o(1)}`, so the locks hold. **OK.**

**§4.1, (5).**
* Small range: for a primitive character of modulus `f≤exp(300w log w)` at primes near `y=w²⁰`, `√y log²(yf)/y≍w^{−8}`, so `≤.51` per draw is generous. The expectation is `O(w log w)L^{−6.73}`, and Markov at `L^{−4}/2` together with the collision bound `O(w²/w²⁰)` gives a valid D.
* Large range: the bound is deterministic for any distinct draws. It uses reciprocity at fixed `f mod 4` and density `≤2^{−⌈10w⌉}` mod 4D. Dyads start at `exp(300w log w)≥4D·exp(89w log w)`, so the total is `O(L·L^{−6.93})`. **OK.**

**§4.2.** `(−2p/r)=(2/r)(−p/r)=−(−p/r)` for `(2/r)=−1`, so exactly one `g₀` works per r. Fixed-AP PNT gives about `w³⁰/(60 log w)` such primes, far more than `2J₀`. `log Q₀≤J₀(30 log w+log 2)≤160000w log²w`. No GRH is needed at this tiny scale. This is correct and is a neat way around the lack of split primes below `log²p`. **OK.**

**§5 supply.**
* The t-conditions are classes of `q` mod `8t·rad((t+1)/4)`. `t∤Q₀P` and `q≠t` make `t∤m` automatic.
* Splitting for `−pg₀` is a p-ramified twist, so it is independent of all moduli coprime to p.
* Root discrepancy: by CRT the Fourier coefficient factorizes over primes of m. The `Q₀` factors are `|cos(2π j z_ℓ (m/ℓ)^{−1}/ℓ)|`, with `(m/ℓ)^{−1}` uniform and independent over `q mod Q₀`. At most `≈17w` primes `ℓ≥w³⁰` divide `j≤exp(500w log w)`. The mean is therefore `≤2^{−(J₀−17w)/2}≈exp(−1733 w log w)`. Erdős–Turán at height `exp(500w log w)` then gives mean discrepancy `≪exp(−500w log w)`, Markov at `exp(−300w log w)`, and failure proportion `o(1)`, against an interval `≥1/(64DZ₁)=exp(−(211+o(1))w log w)`.
* The equidistribution error `p^{−.025+o(1)}` over `φ(Q₀)=p^{o(1)}` classes is negligible.
* Pair count: `(Z₁X/(Q₀PL))·2^{J₀+ω(P)}/(DZ₁)` summed over P equals `|Ω|L^{−1}∑2^{ω(P)}/P`. The block Stirling bound gives `L^{−η−(1−η)D(.6)+o(1)}`.
* Each b has `O(1)` large q and at most `W₀(b)` P per q. **OK.**

**§5 weight conversion.** The direction is right: if `|A|≤|Ω|L^{−.233}`, then COUNT (1)'s ledger gives `ν(A)≪L^{−.09807}<L^{−.094}`. COUNT's `η≤5·10⁻⁶` and `h≤10⁻⁵` hold.

The extension from `B≤L` (COUNT §1) and `B≤L^.414` (COUNT §4) to `B=DQ₀=exp(O(w log²w))` is legitimate for these reasons:
* Every 𝓜-prime is coprime to B.
* The b-to-residue map is invertible at every 𝓜-prime.
* FLIP §3.1's F-only moment uses only CRT upper bounds for lists of `O(w)` primes, whose products are `p^{o(1)}`.
* The rounding is `B/X=p^{−.05+o(1)}`.

I found no use of `B≤L` other than rounding. **OK** (but see fix F5).

**§6 sign step.** The class-dependent set `𝒮(v)` has `≫L^{.44}` elements. μ for "exactly `⌊.9w⌋−K` primes" at reciprocal mass `(1−η+o(1))w` is `L^{−D(.9)+O(η)+o(1)}≥L^{−.006}`. The exceptional mass is `L^{−.434+o(1)}≤L^{−.42}`, far below `L^{−.233}`. The bands lie in 𝓜 because `exp(w₁)=exp(L^{.05+o(1)})>L²⁰`. **OK.**

**§6 signed-rank deletion.** This is the most important new elementary step.
* Every r-column lies in the parity hyperplane because `(r/n)=1`: `n≡−1 mod r` and `n≡3 mod 4`.
* The target lies there iff `(−p/n)=−χ(n)=1`.
* If the span is a proper subspace, the annihilator has dimension ≥2. That gives `y∉{0,v̄}`, hence a squarefree `f` or the nonsquare `n/f` with `(r/·)=1` for all r. The smaller of the two is `≤√n`.
* The (5) sum counts all odd nonsquares, so this upper bound is valid even though it also counts `f` with `n/f` square.
* `(f,B)=1` follows from `(r/f)=1⇒r∤f` and `(n,Q₀)=1`. The one class mod f costs `≤2/f`, since `f≤X^{1/2+o(1)}≪X/B`.
* Hensel applies at prime powers of n, which are coprime to `2pg`.

All of this is confirmed by toy check 4. **OK.**

**§6 COVER.**
* `γ=.60<.9 log 2=.6238`.
* Squares of 𝓜-primes are removed, so every one of the `⌊.9w⌋` primes has exponent exactly one.
* `D₀nL^{−.6}≤8XL^{−.14}<Y`, and `s≤L^{.45}` with `α=.45<γ`.
* The union bound covers lists (`≤L^{.995}`), g (`2^{⌈10w⌉}=L^{6.93}`) and s (`L^{.45}`), against `L^{−A}`. It is valid even though g depends on the signs. **OK.**

**§6 distinct debts.** COSINE (7) uses only squarefree `g=p^{o(1)}` coprime to 2p and `F_g(c)≤X^{22}`, so it applies uniformly to `g|D`. The fibre over c is at most `L^{.45}∑_g τ(c²+4pg)`. Cauchy then gives `|E|≥(|Ω|L^{−.24})²/(XL^{O(1)})`. Combined with `|Ω|≥X/(DQ₀)≥X exp(−170000w log²w)`, this yields (4). **OK.**

## 3. Required fixes (by location)

* **F1 (§0, Label for §§4–6).** State explicitly that §§4–6 are PROVED relative to **WIDE §1**, which is itself an unreviewed adaptation of unrefereed Hughes §§4–9 with new growing-K uniformity. That is the weakest link in the chain, and this review did not check it. Mark "cross-review owed on §§1–3" in `Review:`. Also note the pin skew: COUNT pins DENSE `76f61b8d4` and FLIP `56f6ae5e3`, while WIDE cites DENSE `265005188` and FLIP `5adf09fca`. Say that the cited sections are unchanged or re-pin.
* **F2 (§0, Result/Triage).** Say that §§4–6 supersede COSINE §4's `X exp(−L^.60)`. Change the triage to "NULL (partial sign input; partial descent input for §§4–6)". Update the F-screen table for §§4–6: at an odd square, `χ(n)=+1`, so `(−p/n)=−1` and no g exists.
* **F3 (§4 Theorem, last sentence).** "The price is the sparseness of the b classes, **not** a loss of one inverse-log power in (4)" is confusing, because (4) does lose `L^{−Θ(log²w)}`. Reword it, e.g.: "the bank is paid once through the density `2^{J₀}/(DQ₀)` of Ω, not by a cardinality factor per coefficient as in COSINE §4."
* **F4 (§6, COVER interface).** COVER §2's theorem assumes g is "supported on the M-primes of b". Here `g|D` has primes in `(w²⁰,2w²⁰]`, outside 𝓜. Write "COVER §1 applies; the CRT transfer of COVER §2 is re-run in each class mod B, with g fixed by the class (no `1/g` saving) and a union over the `2^{⌈10w⌉}` divisors". The text nearly says this already, but "applies ... to these g" overstates it.
* **F5 (§5, weight conversion).** Record that COUNT (1) and FLIP §3.1 are stated for `B≤L` (COUNT §4: `B≤L^.414`). Then say that the only B-dependence is the per-residue rounding, so `B=exp(O(w log²w))=p^{o(1)}` is admissible.
* **F6 (§0/§4, onset).** Add a numerical-vacuity sentence for §§4–6:
  * `B≤U` needs `w^{1/4}≳1.7·10⁵(log w)²`, i.e. `log log p≳e^{85}`.
  * The constant `10⁶` in (4) absorbs COSINE's `L^{C_*}` with `C_*≈2^{201}` only once `6.6·10⁵(log w)²>2^{201}`.

  "Sufficiently large" is correct, but the explicit `10⁶` should not be read as effective.
* **F7 (notation).** §§4–6 reuse §§1–3 symbols with new meanings:
  * `m` (`|𝒮|` in (1) and §6, versus `4H−1`);
  * `Y` (the dyad in §2 versus `XL^{−.1}`);
  * `T` (`U^{1000}` versus `{1,p}`);
  * `D` (Hughes's `DZ` versus the bank);
  * `t` (determinant versus lock prime);
  * `Q` versus `Q₀`;
  * `W` versus `W₀`;
  * `B` (the lock symbol in CHARGE versus the modulus).

  §6 uses m in both senses within one paragraph. Add a notation reset at the top of §4, or rename, e.g. `m_s:=|𝒮|`.
* **F8 (§4.1, minor).** State the Markov threshold (`L^{−4}/2` for the small range). Say that the larger-range bound holds deterministically for every distinct draw, and that "≤.51" includes the Jacobi value 0 when `r|f`.
* **F9 (§5, minor).** For "one unit orientation mod t", add that `t∤m` is automatic because `t∤Q₀P` and `q≠t`.

## 4. Debate and challenge: what the construction cannot do (Assessment, for Scope)

**D. No iteration of the bank.** The correcting coefficient g must divide the credit `bs`. Since `s≤L^{.45}` is far too small to carry a bank, D must divide the debt b. Planting it costs density `1/D`, with `log D≍w log w`. Making D's primes split everywhere needs the separate `Q₀` bank, with `log Q₀≍w log²w`.

For a third drop the new debt c would have to lie in a class mod a fresh bank `D′` of size `exp(Θ(w log w))`. §6 can prescribe c only modulo `D₀≤L^{.01}`, and COVER §3 caps this at `D₀<L^γ/(4s)`. The gap is a factor `exp(Θ(w log w))` against `L^{O(1)}`.

The bank cannot be much smaller within this method. The (5)-type deletion needs `≳(5/log 2)w` bank primes, and making GRH effective on the small range needs primes `≳(w log w)^{2+ε}`. So `log D≫w log w` is forced here.

Recommended addition to Scope: "the bank is planted in the *old* debt b; the new debt c inherits only a class mod `D₀≤L^{.01}`, so §§4–6 do not iterate". This is a candidate one-line FRONTIER §6 METHOD-CX entry if a third drop is attempted along these lines.

**Sharpest claims, stress-tested.**
* The `L^{−.233}` vs `L^{−.42}` margin is comfortable.
* The COUNT conversion margin is `.098073` vs `.094`.
* The γ margin is `.024`.
* The `.51^{10w}` vs `L^{−4}` margin is about `L^{−2.7}` before Markov.

None is fragile. The only fragile constants are inherited from COUNT (`η`, `h`), which I did not re-audit.

**Labels and scope.**
* "PROVED relative to …" is appropriate for §§4–6, once F1 is fixed.
* "Unrestricted minimum at each selected level, not over levels" is correct.
* "distinct final debts", not distinct histories, is correct.
* There is no ES or eventual-ES claim, and none is implied.

## 5. Brief summary

ACCEPT-WITH-FIXES. In §§4–6 the chain identities, the CHARGE locks, the bank-selection sum (5), the `g₀`/`Q₀` construction, the `Q₀`-cosine discrepancy, the pair count, the COUNT weight conversion, the signed-rank deletion, the COVER exit and the COSINE distinctness count are all correct by hand check and toy replay.

Fixes:
* F1: label the dependence on the unreviewed §1/Hughes adaptation and the pin skew.
* F2: triage and supersession of COSINE §4.
* F3: reword "not … one inverse-log power".
* F4: COVER §2's g-support hypothesis is re-run, not applied.
* F5: the B range in COUNT and FLIP.
* F6: numerical vacuity.
* F7: notation collisions.
* F8, F9: minor.
* Add Scope note D (no iteration).
