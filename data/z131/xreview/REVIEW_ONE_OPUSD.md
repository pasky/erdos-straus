# REVIEW_ONE_OPUSD — hostile cross-lab review of z131 ONE §7 at `32cdc090e`

Reviewer: Claude Opus (Pi side agent z131-roned). Author lab: Astra (GPT). This review is independent of
REVIEW_ONE_OPUS (§§1–2, `f64147059`), REVIEW_ONE_OPUSB (§§3–4, `a1e471d32`) and REVIEW_ONE_OPUSC (§§5–6, `969dc4f2f`).

**Object.** `git show 32cdc090e:notes/z131/ONE.md` and the diff `074bf4032..32cdc090e`. Only the note changed: a new §0
Result line, Label/Scope "§§3–7", the triage, the screens, and the new **§7**. No scripts or data were added.

**Inputs read at `32cdc090e`.** z128 SWAP §1, z129 CHARGE §3, SIGN §4, BIT §§1–2, and ONE §§1, 3.1 and 5–6.

## 0. Verdict

**ACCEPT-WITH-FIXES.** No CLAIMED proof or disproof of ES, and no major flaw.

* The §7 Theorem is correct as stated, relative to Dirichlet GRH for the supply. I checked §7.1 and the whole §7.2
  incidence estimate line by line, with all exponents and every case.
* Triage **METHOD-CX** for §7 is acceptable, scoped as one FRONTIER §6 line merged with the BIT/SIGN sign-obstruction
  dead end. **STATUS delta none** is agreed.

The fixes are about form and framing:
1. **The "continuation to 1" is the classical identity.** It is the elementary `k|p+1, k≡3 (4)` ES solution, which
   every prime of the family has because `p≡−1 mod r`. Its link to b and H is a congruence-imposed divisibility. This
   is REVIEW_ONE_OPUSC's F1, which now applies verbatim to §7 and is unapplied.
2. **"Cheap" and "all" overstate the scope.** The exclusion covers Type II **debt** `≤Y^.0001` at direct levels with
   `b|x`, and nothing else.
3. **"Hard" is undefined in ONE.**
4. **The exclusion is a sparsity count, not a structural mechanism.** It should say so.
5. Bookkeeping carry-overs from the earlier reviews remain, including `Review: none`.

## 1. Release, payment and actual solution: what §7 does and does not say

I use three notions throughout, with debt and price as in SWAP §1 (1):
* **release (transfer)**: the previous debt divides the exhibited credit at the next level;
* **payment**: a lift of debt 1;
* **actual solution**: an ES representation. A payment is one, by SWAP §1.

**What §7 proves.**
* **Releases** `b→H→1`. b divides the H-level x, with credit x. H divides the terminal x′ (credit x′).
* **One payment**, at the terminal level `k′=(p+1)/(2r)`. Being debt 1, it is an actual solution.
* **Exclusions** at every direct level with `b|x`:
  * every Type II lift with debt `≤Y^.0001`, so in particular every Type II payment there, which would be an actual
    solution of that shape;
  * the unit exit (8);
  * every Type I lift with price `<Y^(.0175−o(1))`.

**What it does not say.**
* **The terminal payment owes nothing to b or H.** For every family prime, `p≡−1 (r)` with `r≡3 (4)` already gives
  the classical solution at `k′`. The release "H divides x′" is forced by the two congruences `r≡−1 (4H)` and `p≡1 (H)`.
  It is bookkeeping and adds no ES coverage. In the population of §5, `(p+1)/2` without a prime factor `≡3 (4)` is
  heuristically a `≍L^(−1/2)` minority (REVIEW_ONE_OPUSC §4 F1). So this family is solved by the most elementary
  identity anyway.
* **The exclusions concern shapes of continuation from b, not solvability.** The note's last paragraph is honest here
  ("No lower bound on solution counts at a prescribed input follows"). §0 and the §7 Theorem should nevertheless name
  the classical family explicitly.
* **Other Type I payments from b are not excluded.** The note says so ("does not exclude other Type I exits"). At
  `b|x` levels Type I lifts merely cost price `≥Y^.0175`, and the H-level lift itself has price `≈xH`.
* **Type II steps from b to intermediate debts are not excluded.** This includes debt H itself (`H≍Y^.001>Y^.0001`).
  The note says so.

## 2. §7.1 construction — checked, correct

* **Fixed primes.** `H≡1 (8B)` gives `H²≡1 (8B)`. `J≡−1 (4B)` gives `2J≡−2 (8B)`. So `T=2J+H²≡−1 (8B)`, T is odd, and
  `1<T≍Y^.015<l≍Y^(.05−o(1))`. Hence `(T,8b)=1` and `−T⁻¹ (8b)` is a unit ≡1 mod 8B, so `p≡1 (840)` and `p≡1 (8)`.
* **Moduli.** The six moduli `8b,m,t,J,H,r` are pairwise coprime by the disjoint size ranges: B-primes `≤A`, t
  polylogarithmic, P-primes `≍L²⁰`, `Q≍Y^.045`, `l≍Y^.05`, `H≍Y^.001`, `r≍Y^.003`, `J≍Y^.015`. All classes in (11) are
  units: `(b,m)=1` by the P/Q exclusions, and `t∤H₀`.
* **GRH supply.** It needs modulus 8B, `B=Y^(o(1))` but not polylogarithmic, so Siegel–Walfisz does not suffice and GRH
  is genuinely used. The r-supply has main term `Y^.002` against error `Y^(.0015+o(1))`: fine.
* **BIT arrival is independent of p mod b.** I checked each ingredient:
  * `k₁=(p+4H₀²b²)/m` is integral via `p≡−b²/4 (m)` and `4H₀≡1 (m)`;
  * `x₁=H₀V`, `mV=p+H₀b²`, so `(b,V)=1` because p is a prime larger than b;
  * P avoids `1+64ps²≡1−16b²s² (P)`;
  * −p is a square mod m and mod t;
  * `b∈(1.2Z,1.8Z)⊂(p^.05,2p^.05)` and `40Z<m≤60Z⊂(32X,32X e^{.001J})`;
  * t and P lie in BIT's ranges with `L=log p` versus `log Y`.

  So dropping (7)'s `p≡1 (8b)` is harmless. The sign obstruction is SIGN §4's general 3⇒1 test: `(n|p)=(p|n)=+1` by
  reciprocity at `p≡1 (4)`.
* **Sign tests.** Each `n_s` is coprime to 2, 3, 5, 7, b, P, Q and t by §5. The deletion for H, J and r costs
  `O(S(1+Z/(BY^.001)))` of `Y^(.05−o(1))` b's. So every `n_s` is coprime to `M*`, and the labels are pairwise coprime
  nonsquares, which supplies the private primes that (5) needs. This also settles REVIEW_ONE_OPUSB's S1 for the §§5/7
  realizations.
* **Count.**
  * `M*=Y^(.05+.05+.015+.001+.003+o(1))=Y^(.119+o(1))≤Y^.48`.
  * (5) gives `Y^(.881−o(1))` primes per pair `(b,Q)`, since `2^S=Y^(o(1))`.
  * There are `Y^(.05−o(1))·Y^(.045−o(1))` pairs.
  * Multiplicity is `Y^(o(1))`: b divides `Tp+1` with T fixed, then `Q|4p+b²`, and t and P are functions of b.
  * Total `Y^(.976−o(1))`. ✔ The note writes "+o(1)" on lower bounds in two places; use "−o(1)" (cosmetic).
* **H-level.** `k=(pH²+1)/(2J)`:
  * `pH²+1≡2 (8)` and `J≡3 (4)` give `k≡3 (4)`, and `H²<2J` gives `0<k<p`;
  * `8Jx=pT+1` gives `b|x`;
  * `8Jx≡2J+1 (H)` gives `(H,x)=1`.

  The lock in §1 with `d=y=1`, `q=H²`, `x/k≍J/(2H²)=Y^.013` leaves both sides of (1) at `Y^(.034+o(1))`, far below
  `k≍Y^.985`. ✔
* **Terminal level.** `k′=(p+1)/(2r)`:
  * `(p+1)/2≡1 (4)` and `r≡3 (4)` give `k′≡3 (4)`;
  * `p(2r+1)+1=8rx′`, and `≡0 (H)`, `(8)` and `(r)` hold as stated, so `8Hr|8rx′`.

  Debt 1, hence an actual solution. ✔
* **Unit exit from b.**
  * At `8b`: `(a*+1,8b)=((T−1)/T,8b)=2`, using `T−1≡−2 (8B)` and `0<T−1<l`.
  * At J: `H²−1<J`. At H the residue is 2. At r it is 0. At m and t, §5's exclusions apply. So `(a*+1,M*)=2r`. ✔
  * **Divisor classes.** A shortcut gives `k≡T⁻¹ (4b)`. Since j₀ is even, `8b | 4bj₀ | p(j₀+1)+1`, so `j₀≡T−1 (8b)`. ✔
  * The minimal z is `≥4b/T` or `≥T−1`. The CRT count is `≪(Y/M*)·2r·L·Y^(−.015)=Y^(.869+o(1))` per pair, against
    `Y^(.881−o(1))`. ✔
* **Price claim.** `l|Tp+1` and `l|x` give `l|Tk−1>0`, so `k>l/T=Y^(.035−o(1))` and `Gu≥√((k−1)/4)`. ✔ It is trivially
  correct, but it says little: the H-level minimizer itself has price `≈Y^1.001`.

## 3. §7.2 incidence estimate — checked, correct; margin `.0031`

* **Reduction (12).**
  * At `x=GDV` we have `k|V+Dh²`, as in §1 (2) II.
  * Put `g=(D,V)`. Since `g|x` and `(k,x)=(k,p)=1`, g is a unit mod k, so `(a,c)=(D/g,V/g)` and `G′=Gg²`.
  * `(k,h)=1`: a common prime would divide V, hence x.
  * `l|Tk−1` follows from `p≡−k (l)`.
  * All of this is a **necessary** condition, which is all that an upper bound needs. ✔
* **Case `l|G`.** Fix `a,c,h,α,β`. Then k has `τ(αa+βc)=Y^(o(1))` choices, l has `O(L)`, and G has `⌊2Y/(ac l)⌋`. With
  `∑1/(ac)≤L²` this gives `Y^(1.0001+o(1))/D₀=Y^(.9501)`. ✔ No "+1" rounding term arises, because a floor of zero gives
  no choice.
* **Case `l|a`, `k≤2βc`.**
  * β is a unit mod k, so c lies in one class mod k: `O(1+C₁/k)≤O(βC₁/k)`.
  * Summing `1/k` costs L, and `∑h²≈Y^.0003` over h.
  * Total `Y^(.9503)`. ✔
* **Case `l|a`, `k>2βc`, `j≠Tβc`.**
  * `jk≤2αa` gives `j≤4h²A₁/K`.
  * l divides the nonzero `Tβc−j`, which has polynomial size: `O(L)` choices.
  * k lies in one class mod l with `K≫l/T`, so `O(KT/D₀)` choices. Then a is determined.
  * K cancels, giving `Y^(1.0003+.015−.05)=Y^(.9653)`. ✔
* **Identity case `j=Tβc`.**
  * `αa=βc(Tk−1)` and `(a,c)=1` give `c|α` and `D=α/c≤h²`.
  * Verified **symbolically** (sympy residual 0): `D(Tp+1)=(4GcβT−D)(Tk−1)`.
  * J divides `Tp+1` and does not divide D (since `D≤h²<J`; this should be stated). Then `T≡H² (J)` gives (13).
  * Both dividends are positive, and the coefficient `4cβH²≤4h⁴H²<J` is a unit.
  * The reciprocal sum along the class is `≪H²h⁴/J+L/J`, and `Gk≪Yh²/T`. That is `≪Yh⁶H²L/(TJ)` per `(h,c,order)`.
  * Summed with `≤h²` choices of c, the total is `Y^(1+.0009+.002−.03)=Y^(.9729)`. ✔ With `τ(h²)` in place of `h²` it
    is `.9727`.
* **Conclusion.** The largest term is `.9729<.976`. Both are fixed exponents and the `±o(1)` losses are
  `Y^(O(1/log log Y))`, so the exceptional set is negligible for Y large. The proof is logically sound: the bad count
  runs over **all** p, not just family primes, so the correlation the construction creates (`b,J | Tp+1`) does not
  matter.
* **Stress.**
  * **The margin is thin.** It is only `0.0031` in the exponent, set by `h≤Y^.0001`.
  * **The threshold cannot be raised to H.** With `h≤H=Y^.001`, the identity term becomes `Y^(.9809)>.976`. The note
    correctly does not claim it.
  * **Where the J prime matters.** Without J, the identity count is `≈Yh²L/T=Y^(.985+)`, which exceeds the supply.
    That is the only place J matters for §7.2, besides being the H-level lock denominator.
  * **Not a structural mechanism.** The exclusion is an exceptional-set count. In the family, `Tp+1≡1 (T)`, so
    factorizations `Tp+1=(4GT−1)(Tk−1)` with `l|Tk−1` are perfectly possible at an individual p. Each such
    factorization is a Type II **payment** at a `b|x` level, shown by `D=a=Tk−1`, `V=c=1`, `G`, `h=1`. The theorem
    removes these p by counting, not by obstruction. I verified this family algebraically.
  * **Toy illustration (not evidence).** See §5: at toy family primes, debt-2 Type II lifts at `b|x` levels do occur at
    the smallest levels. Asymptotic exclusions of this kind are not visible at any accessible size. The note should
    add BIT's "numerically vacuous" sentence; this is REVIEW_ONE_OPUSC's F2, still unapplied.

## 4. Required fixes by location

* **F1 (§0 Result §7; §7 Theorem; §7 last paragraph).** State the following:
  * the terminal step is the classical `k|p+1, k≡3 (4)` solution, available to every family prime from `p≡−1 (r)`
    regardless of b and H;
  * `H|x′` is congruence-imposed;
  * §7 adds no ES coverage, and its content is the exclusion at `b|x` levels.

  Apply REVIEW_ONE_OPUSC F1 to §6 at the same time.
* **F2 (§7 title, §0, Theorem item 1, last paragraph).** Replace "cheap" with "low-debt (`≤Y^.0001`)". SWAP's *price*
  is a different quantity, and item 2 uses it. Drop "**all**" from the title, or qualify it as "all low-debt Type II at
  direct levels with `b|x`".
* **F3 (§0 Result §7, §7 Theorem).** Define "hard primes": BIT's six Mordell classes. Here `p≡1 (840)`.
* **F4 (§7.2 end).** Add one sentence:
  * the exclusion is an exceptional-set count over all p, with exponent margin `.0031`;
  * the identity family `Tp+1=(4GcβT−D)(Tk−1)` does give low-debt Type II payments at individual primes;
  * raising the threshold to `h≤H` fails (`.981>.976`).
* **F5 (§0 Label/Scope).** "Numerically vacuous at accessible sizes" (`S≥1` needs `J₀≥10⁵`), per REVIEW_ONE_OPUSC F2.
* **F6 (§0 Review).** Replace "none" with the four Opus reviews (OPUS, OPUSB, OPUSC and this one), giving the scope of
  each, and note that §7 has had only this review.

**Minor:**
* m1: in §7.2 state `J∤D` and the derivation of `(k,h)=1`;
* m2: "Y^(.881+o(1))" and "Y^(.05+o(1)) choices" should be "−o(1)" lower bounds;
* m3: the §3 intro says "throughout §§3–6"; it should be §§3–7;
* m4: Theorem item 1, "Even the credit need not be a multiple of b for the exclusion to hold", is garbled. Write:
  "the exclusion covers every Type II lift at those levels, whatever its credit";
* m5: the §7 intro sentence "remove the dependence on the multiplier and the label in one obstruction" is vague. Say
  "unlike SIGN §4, not restricted to labels `4bs−1`".

**Carry-overs still open at `32cdc090e`:**
* REVIEW_ONE_OPUS M2: §1 still says "credit is all of x", which holds for the exhibited lift only.
* REVIEW_ONE_OPUSB S3 (two-step cap), S4 (positioning), m2 ("relative density 1" in §0) and m5.
* REVIEW_ONE_OPUSC F1–F3 and O1–O2.

**Addressed:** OPUSB S1 (for §§5/7), S2, m3 and m4.

**Triage.**
* §7: METHOD-CX, as one FRONTIER §6 line, merged with the BIT/SIGN sign-obstruction line. Suggested wording: "thin
  GRH family: blocked BIT arrival with no Type II debt ≤Y^.0001 at any `b|x` level; ES there classical".
* The note overall: NULL (partial transfer).
* STATUS delta: none. No master-file errors were found.

## 5. Replays

The scratch directory was `mktemp -d` → `/tmp/opusd_one.b1odyf`. Everything ran under `uv run --offline --no-project
--with sympy`, `ulimit -v 2000000`, `timeout 90`, one process, each script under about 60 s. The scripts were not
committed.

* **`toy7.py`.** A toy §7 family: `B=1` (840 dropped), `H=17`, `J=307`, `r=67`, `T=903`, `l=b∈{907,911,919}`, no m, t
  or signs. I took three primes of class (11) each.
  * Asserted `(a*+1,M*)=2r`, `8bJ|Tp+1`, H-level integrality, `k≡3 (4)`, `b|x` and `(H,x)=1`.
  * Brute-force unrestricted minimum at the H-level: **9/9 equal H=17, all minimizers Type I, one with G=x**. The toy
    does not satisfy the inequalities (1), so this is stronger than the lock needs.
  * Terminal: `8Hr|p(2r+1)+1`, `H|x′`, and an exact Fraction check of the ES identity.
  * No unit exit from b, and no divisor of `p+1` violating the class lower bounds.
  * `Tk≡1 (l)` and `k>l/T` at the least `b|x` level.
* **Symbolic.** The §7.2 identity has residual 0.
* **Reduction (12).** Checked on all 3993 Type II lifts with `h≤4` at all direct levels of 40 primes `p≡1 (4)` in
  `[1000,6000]`.
* **`claim1.py`.** Sampled 3000 `b|x` levels per toy prime: the 1500 smallest plus 1500 random. **No h=1 Type II
  lift was found.** At the smallest levels, `h=2` lifts appeared (one or two per prime, from the `l|G`, `l|a` and `l|c`
  cases, not the identity case). The toy threshold is `Y^.0001≈1`, so these are not counterexamples. They illustrate
  that the exclusion is a sparsity count.

## 6. Coverage

**Checked by hand:**
* all of §7: the Theorem, §7.1 and §7.2, including every exponent;
* the dependencies on §1, §3.1 (5), §5 (t, P, Q, the locks), SIGN §4 (3⇒1), BIT §1 parameters and SWAP §1;
* the status of the earlier reviews' fixes.

**Not checked:**
* the GRH input or the z84 Lean report;
* the §§3–4 second moment, §6 and the §5 optional rank check, beyond reading them (covered by OPUSB and OPUSC);
* the CHARGE §3 lock proof (prior reviews);
* constants and onset;
* priority and literature;
* the Landau-type minority figure, which is heuristic and quoted from OPUSC.

No asymptotic numerics are feasible.
