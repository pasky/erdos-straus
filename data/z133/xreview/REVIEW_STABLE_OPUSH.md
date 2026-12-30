# Hostile review H of STABLE §13 (z133), commit 989e93841

Reviewer: Claude Opus (claude-opus-5-6), cross-lab review of Astra work. Object: `git show 989e93841:notes/z133/STABLE.md`.
The diff 6a5185798..989e93841 touches only that note (+76 lines: the §0 "Extension (§13)" line and §13). It adds no
scripts or data.

**Verdict: ACCEPT-WITH-FIXES** (all fixes are minor: wording, scope and explicitness). I found no mathematical gap in §13.
**Triage:** NULL (or BARRIER-SCOPED at most). This is a necessary condition on cheap lifts at the constructed level, not a
payment or an exclusion of ES. **STATUS delta:** none (agree with the note). No CLAIMED proof. No major flaw.

## 1. What §13 claims (restated)

A variant of the §10 join changes f to a prime in `(e^{βn},2e^{βn}]` and makes every bank prime `≡1 mod f`. At every
offered receiving level k of (18), every lift of either type with debt `z≤e^{βn/4}` (`n=⌈L^.35⌉`) must satisfy two
conditions. Here `A/H` is `d/v` reduced, with the Q- and P-powers stripped.
- (i) `AH` has a prime outside b. Because AH | x = QbV, this is a prime of V above `e^{γ₁n}`.
- (ii) `AH>T=X/(P e^{.02n})`, with `log T/log k→1/2`.

Debt one, i.e. any ES completion at this x (CHARGE §3 two-divisor reading: `G=x/(ab), u=a ⇒ d/v=a/b`), is included. The
note does not exclude ES at p or payment at other x. I checked CHARGE §3 and confirm the reading.

## 2. Line-by-line check of the main deductions

**(23), the reduction mod f.** Write `dv|x`, `(k,x)=1` (since `k<p`) and `g=(d,v)`. Then `k|v'+αd'z²`. `Q∥x` (x=QW, W
prime to Q, §11) gives `u₁+u₂≤1`. Primes of P are `≡1 mod f` and vanish mod f whatever their power. `f|k` gives
`f∤AH`, and `z<f` gives z a unit. Correct. *Replayed* (§4 below).

**§13.1, AH>1.**
- Type I with A=H=1 needs `−pQ^{±1,0}` to be a square mod f. This is false since `(−1/f)=(Q/f)=1` and `(p/f)=−1`.
- Type II: the representative `Q^{u₁}+Q^{u₂}z²` is positive and at most `Q(1+e^{βn/2})<e^{βn}<f`.

Correct.

**§13.1, the supply of f and P.**
- P primes `≡1 mod f` with all n signs `(−m_j/s)=1`. Main term `U/((f−1)2^n)` with `U≈e^{100n}`, against error
  `√U(nL)²`. There is ample room.
- Nonprincipality of the twisted products: every nonempty product of the `−m_j` has an odd-valuation prime r. The m_j
  are pairwise coprime and nonsquare, since `χ(m_j)=−1`. Choosing f after the shifts, off their product, gives `r≠f`,
  so a character mod f cannot cancel the ramification at r. Correct.
- The order of choices is consistent: shifts → f → P → launch, all before launch.

**§13.1, the knock-on in §11.**
- Markers `(Y⁴,2Y⁴]` and requests `D≤Y^σ` lie below f, because `log Y≤L^.16≪βL^.35`. Hence `(D,2Qf)=1` is now
  automatic.
- `N₀≤e^{(β+o(1))n}`, since the marker product is `e^{O(log²Y)}=e^{o(n)}`.
- (20): its main term `|I|/(bN₀u)≥e^{−(.004+β)n−o(n)}` still dominates the ET error `e^{−.02n}`.
- The Markov exception count is independent of N₀: the cosine product only sees `N^{-1} mod s`, and `s|P` is coprime
  to N₀ (s≡1 mod f and s>f).
- Sieve errors: `∑_{u≤e^{.002n}}2^{ω(u)}e^{−.02n}` against `e^{−.0021n}/n²`. Fine.
- (22) still gives `≥e^{.5n}`, since `2^n=e^{.693n}`.
- W is a unit at f (f|k, (k,x)=1). Type I with dv|Q is still killed at f.

All correct.

**§13.2, (i).**
- AH only uses primes of h. P is stripped, and Q∤b since `Q≪L²` is below the roughness of h. Exponents satisfy
  `|ε|≤1/ρ` since `AH≤x<p`.
- Given the other positions, the selected prime satisfies `π^ε≡const mod f`. This has `gcd(ε,f−1)≤|ε|` roots
  (replayed).
- The box count is valid as an upper bound because box scales are at least `p^ρ/2≫f`.
- Counted over boxes (`e^{O(w^{1.1})}`), exponent vectors (`e^{O(w^{.1}log w)}`), types, Q-exponents and z, the
  deletion is at most `(X/P)e^{βn/4+o(n)}/f≤(X/P)e^{−.6βn}`.
- The test is independent of j and c. So (i) holds at every retained h, for every later shift and request. Correct.

**§13.3, (ii).**
- Bad c gives `AH|W|m_j+c²` (AH odd, prime to 4j since its primes exceed `e^{γ₁n}>2Y`). Also `(AH,PN₀)=1`, and the
  primes of AH exceed `f²` (β<γ₁/5).
- Primes `r|m_j` (all `>Y^σ`) with `r|c` and `r≤T` are removed in three ways:
  - `r|N₀` is impossible by the unit condition, since `(m_j,4j)=1`.
  - `r≤e^{.001n}` is removed per h via (20) with `u=r`. The relative loss is `n²L/Y^σ+n²Le^{−.0179n}=o(1)`.
  - Larger r: a global CRT count, where `PN₀T≤|I|` holds because `XN₀e^{−.02n}<Xe^{−.002n}`.
- Hence `(AH,m_j)=1`, and there are at most `2^{ω(AH)}` roots.
- Weight sum: in case A>1, A lies in one class mod f and `A>f²`. Writing `τ(A)=∑_{d₁d₂=A}` with `d₂≥√A>f` gives
  `≪L²/f`. Summing H over all values costs `≪L²`, so the total is `L⁴/f`. The case A=1, H>1 is symmetric.
- Times z and the 6 discrete choices, the bad weight is `≪L⁴e^{−.75βn}`. The large-r deletion `Le^{−.001n}` is
  dominated since `.6β<.001`.
- Transfer from c to h: each c lies over at most `2^{2/ρ}=e^{O(w^{.1})}` values h. Removing h that lose half of (22),
  over n shifts and `Y^{2σ+o(1)}` requests, costs `(X/P)e^{−.6βn+o(n)}≤(X/P)e^{−.4βn}`. Correct.

**Dependence on §§10–12 (the quantitative join).**
- Both h deletions are `e^{−Ω(βL^.35)}=o(e^{−L^.34})`. So §12's charge `O(B_iLe^{L^.04})·(bad fraction)` is still
  `o(e^{−n_i})`, and viability is unchanged.
- P stays below `p^{ρ_i}` and prime to k_i. `log P≈100n²≍L^.70=o(e_RL)` keeps the §12 progression length and makes
  `log T/log k=½+o(1)`; this uses `a_R≥w^{−.1}`.
- The (19) splitting test does not use f.
- Onset: the margin `.4βL^.35>L^.34` needs `L^{.01}>2.5/β` with `β<10^{−4}`. That is `log p>(2.5·10⁴)^{100}`, so §13 is
  numerically vacuous, like the rest of the note.

## 3. Debate and challenges

- **Force of the result.** (i) and (ii) are both met by a *single* prime of V above T. Note that `V≈p^{1−a_R}/Q` can
  itself be prime. So §13 rules out short, old-prime, bank-only and smooth exits only. It says nothing on whether a
  debt-one lift exists. Section 13 and the §0 line say this correctly ("No payments at other levels are excluded"). It
  should not be promoted beyond NULL/BARRIER-SCOPED.
- **Scope of "every offered level".** (ii) is obtained by *discarding c* (and h), so the offered set of (18) shrinks. It
  is still `≥e^{.5n}`. (i) comes from discarding h only. The §0 line does not mention the thinning or the cheapness
  threshold.
- **Q in (i).** Q is stripped, so (i) is correctly phrased as "outside the previous debt and Q".

## 4. Replays

All in `mktemp -d` scratch, run with `uv --with sympy`, `ulimit -v 2000000`, one process, each under 45 s. Not committed.
1. **The lift congruence `k|v+αdz²`**, for all lifts `(T,G,u)` (`u≤k`, `G|x`) at all direct levels of 15 primes
   `p≡1 mod 4` in [1000,3000]: 45 448 lifts, 0 failures.
2. **(23) with stripped P/Q parts.** Taking f as any odd prime of k, "P-primes" as the primes of x that are `≡1 mod f`,
   and Q any simple prime of x: 241 752 checks over 25 primes, 0 failures. This includes `f∤HQ^{u₁}`.
3. **`∑_{A≡c (f), f²<A≤T}τ(A)/A`** at `f=101`, `T=10⁶`, over four classes: ≈0.574, i.e. `0.30·L²/f` in each class.
   Consistent with `≪L²/f`.
4. **`#{y: y^ε≡c mod 1009}≤gcd(ε,f−1)≤|ε|`** for ε ∈ {1,2,3,4,6,−5}. Confirmed.

**Not checked.**
- §§1–12 were not re-reviewed, except the interfaces §13 uses: (13), (18), (20) and (22), the §11 Fourier and sieve
  margins, and the §12 charge.
- The GRH projection constants (§10.1, §10.2 TV bound) and the lower fundamental lemma constants were accepted as
  stated.
- The ES/lift correspondence was checked only against the CHARGE §3 lock text.

## 5. Required fixes, by location

1. **§0 "Extension (§13)" line:**
   - Quantify "sufficiently cheap" as `z≤exp(βn/4)`, `n=⌈L^.35⌉`, β absolute.
   - Say that (ii) holds after discarding some c (and h), so the offered set is a thinned subset of (18), still
     `≥exp(.5n)`.
   - Add one clause that a single prime of V above T satisfies both (i) and (ii), so no exit is excluded generically.
2. **§13.3:** rewrite the garbled sentence "We retain only possible A,H with (AH,m_j) arbitrary; …" as follows: "A
   priori `(AH,m_j)` may be >1, when the root count mod AH is not bounded by `2^{ω(AH)}`; we first remove such c."
3. **§13.3 weight sum:** state the case split explicitly. Case A>1: A in one class mod f given H, H summed freely. Case
   A=1: H>1 in one class. This gives `O(L⁴/f)`.
4. **§13.2:** "Count even integers in each dyadic position" reads as *even numbers*. Write "count all integers, not only
   primes".
5. **§13.1:** say explicitly that the new f replaces §6's `L⁸`-scale f in the §10 theorem bullet "(D,2Qf)=1 … f from §6".
   Coprimality to D is now automatic since `D≤Y^σ<f`.
6. **Optional:** record the §13 onset `L^{.01}>2.5/β` alongside the existing "numerically vacuous" remark.
7. **§0 Review line:** update after review (currently "none").
