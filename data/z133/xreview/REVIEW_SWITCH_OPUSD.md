# REVIEW D — z133 SWITCH §11 (and the §§8–10 base it extends), hostile cross-lab, Opus 5.5

Target: `notes/z133/SWITCH.md` at `7ef1b43cb`. The diff `e3a0cbccf..7ef1b43cb` touches only this note, in two commits:
`c8b91e29a` (§§8–10, §0 "Main strengthening") and `7ef1b43cb` (§11, §0 "Extension", the joint §§8–11 Label, and an
edited closing paragraph of §10). There are no scripts or data in the diff. Pinned inputs read: MATCH §4 at `013465381`.
Its §4 is byte-identical through the later `35aaec2e3`. I also read HUB §§0–4 as present at `7ef1b43cb`; the last HUB
commit there is `74171cbb2`. Reviewer: Claude Opus 5.5, hostile, independent of the author lane. I did not consult any
other review of §§8–11. The earlier SWITCH reviews A and B cover §§1–5 and §§6–7.

**Verdict: ACCEPT-WITH-FIXES** (minor: scope wording in §0, label and pins, clarity). I found no mathematical error in
§11 and no flaw in the §§8–10 deductions that §11 uses. **No CLAIMED proof of ES**, and the note does not claim one.
**Triage NULL agreed**, with at most an optional clause merged into the existing MATCH/RELEASE next-credit line in FRONTIER
§6. STATUS delta: none.

## 1. Coverage

* **Checked by hand, line by line:**
  * the §11 support extension statement and proof;
  * the larger-modulus digit estimate;
  * the V-list weight `(1+1_S)/r`;
  * the bad-cost exponent and the index ledger;
  * the `exp(.001wL^.5)` corollary;
  * the squarefree HUB variant and the uniqueness deduction;
  * the §0 Extension and Label lines.
* **The §§8–10 base §11 relies on:**
  * (9), the lift identities for (15), and the exact gcd B;
  * the rank exponent (11) and its b-cost;
  * (12);
  * the sign tests (13), including the diagonal analysis;
  * (14) and the §9.3 subtraction;
  * the MATCH parameters in §10 and the interval-length check;
  * the full §10 lower-bound argument (`h′`, `b|ph′+1`, divisor count).
* **Against pins:**
  * MATCH §4 (6), (7) and §4.3 (j-multiplier counts) at `013465381`;
  * HUB §1 statement, §2 root count and q-uniformity, and the §3–§4 upper bounds, for the squarefree variant.
* **Not checked:**
  * the proofs of MATCH §4, ONETAG §5, HUB §§2–4, MESH §2, DENSE §4 or COVER;
  * the GRH and Lean inputs;
  * the §2 and §9.1 van der Corput chains, beyond their exponent bookkeeping;
  * the §2 400th-moment transfer at `J=L^.946`, beyond its size check;
  * the §4 rank proof as reused in §8.1;
  * the later SWITCH commits `7b086c170` and `b3f650a8f`, which are outside the target;
  * priority.

## 2. Replay

The replay was run in scratch `/tmp/tmp.4Pg5pnhxFM` (`mktemp -d`), with `uv`, `ulimit -v ≤1.5 GB`, one process, and each
run under 45 s.

**Numerical margins (`c.py`)** — all as claimed:

| quantity | value |
|---|---|
| binomial exponent `1.3·H(.001/1.3)` | `.00817 ≤ .009` |
| §11 b-cost exponent, worst over the mesh `β₀∈[.5,1.6]` with `β∈[β₀,β₀+.001)` | `−.15535 < −.14` |
| §9.3 b-cost exponent | `−.15396 < −.15` |
| `σ` | `≤.94540` |
| `ρℓ−σ` | `≥.85678 > .856` |
| `R₀` range at `m≤p^{10^−22}` | `[19.00, 38.04] ⊂ [18.9, 38.1]` |
| shift saving `.005·.024/2^38` | `4.4·10^−16 > 10^−16` |
| HUB `J/w` | `>.4729/ℓ = .68225 > .68` |
| `γ+2δ` vs `ρℓ` | `.46 < .4713` |

**Toy lift enumeration (`t.py`, sympy).** It used three hard primes near `4–6·10⁶` (3919441, 5293801, 5756521),
squarefree `31≤b≤60`, and `j=1..3`: 162 levels in all. At each level it took all `G′|x`, both T, all roots `u₀ mod k`, and
`u=u₀+kt` for `t<40`. That gave 306,240 lifts, of which 131,667 cover b. There were zero failures of each of the
following:

* the necessary sign test `(−T·sf(G′)/r)=1` at every odd `r|k`;
* `H₀ | credit/b`, where `H₀` is the part of `sf(G′)` coprime to b;
* at squarefree credit: `G′=sf(G′)` and `d=credit/G′`.

These are deterministic-identity checks only. They test none of the asymptotic counts.

## 3. Substance

### 3.1 §11 support extension — correct

* **Reduction.**
  * Every lift has `G′|credit|x`.
  * Split `sf(G′)=E′HH₀`, where `E′|b` takes every prime shared with b. There are no shared M-primes, because the
    M-primes of x occur once.
  * Then `(H₀,b)=1` and `b|credit` give `H₀|credit/b≤p^{10^−22}`.
  * Since `r|k` forces `r∤u` (as `r∤T`), `k|T+4G′u²` forces `(−T·sf(G′)/r)=1` at all M-primes of k.
  * The negation of the claim is "H has `≤.001w` primes outside S". This is exactly what is counted.
* **No diagonal needed.** This is genuinely right.
  * In the `E′=E` case the fixed integer `−TEHH₀` is negative, so it is never a square, and the character is nonprincipal
    with conductor `≤p^{1.03}`. The GRH tail from `L^100` is `≪L^{2−50}`.
  * In the `E′=b/E` case the test is `(s/r)` times a fixed symbol, with `s=b/E`. This is exactly half of the nonzero
    s-digits, conditional on `r|k`.
  * The §8 candidate itself is therefore covered by the count. Its F must have `>.001w` primes in `M∖S`, which is
    consistent with `F≤X^{1.3/w}` and with only `.001w` prescriptions.
* **Weights.**
  * The bound `#H≤2^{#S-hits}·Σ_{i≤.001w}binom(#nonS,i)` gives V-list mass `w+|S∩M|≤1.5w+o(w)`, hence the factor
    `L^{−D₀(a)+a log 1.5}`.
  * A single E-convolution gives `L^{βℓ}`. There is no B-choice and no second test, so `L^{−ρℓ}`.
  * Together these reproduce the displayed exponent.
  * `ΣH₀^{−1}` outside M is `O(w)·O(w²)`.
  * The b-cost is `σ−.019+bad ≤ −.155`. It survives the sum over `L^{o(1)}` choices of S and `O(w)` choices of β.
* **Index ledger.**
  * From `L^.019`, three losses of `<L^.019/4` each (rank §8.1, §9.3, and the pair deletions in §8.1/§10) leave `L^.019/4`.
  * §11 removes `<L^.019/8` more, leaving `.125L^.019 > L^.018`.
  * The arithmetic is consistent, but §10's "at least `L^.019/2` up to…" leaves the third quarter implicit (fix 5).
* **Larger modulus.**
  * With `m≤p^{10^−22+o(1)}`: `N≥p^{.025−10^−22−o(1)}`, and `R₀∈[19,38.04]`, so `r≤39` and at most 37 differencings.
  * The main term `1/m²≥p^{−2·10^−22}` dominates the error `p^{−10^−18}`.
  * Paying `m²·#H₀` costs `p^{3·10^−22}`, which is harmless.
* **Corollary.**
  * For `S={r≤exp(L^.5)}` the reciprocal sum is `.5w−O(log w)`.
  * Each of the more than `.001w` primes is `>exp(L^.5)` and coprime to b, so `credit/b>exp(.001wL^.5)`.
  * Above the ceiling, `p^{10^−22}=exp(10^−22L)` is larger eventually, though only at astronomically large L (`L≳10^45`
    numerically). The note says it is ineffective, which is fine.
* **Complementary half.** The mass `.5w−2log w−O(1)` also fits.

### 3.2 Squarefree variant and uniqueness — correct as adapted

* **Change of root count.**
  * HUB's label is `m=Pq`, with b a root of `b²≡−4pg mod m`. So the "interval for `b/(Pq)`" is the normalized
    position, with `λ=X/m≥L^{−.16}/64`.
  * Roots are units mod `Pq`, so no prime of P or q divides b.
  * MATCH §4 applies: `m≤p²`; the selected `⌊.68w⌋` primes are exact factors `≥L^C`; and the orientation grids are
    independent and uniform nonzero as q runs over units mod P.
  * The q-uniformity holds by GRH at modulus `4gP=p^{o(1)}`. The bad fraction `L^{−40}` is negligible against the
    t-supply `w^{−4}`, since both are q-events.
* **Raised prime floor.**
  * Raising the floor to `L^C` keeps the quotas and changes the first-block mass by `O(1)`, a constant factor.
  * New profiled P are a subset of the old ones, so HUB §3–§4 upper bounds still apply.
* **Squarefree count.**
  * For `w²<r≤L^.14`, use the j-multiplier count of MATCH §4.3 at `j=r²`. Here `λ/r²≥L^{−.45}≥L^{−(γ+2δ)}`. The choice
    `δ=.145` is exactly what makes this fit while `.46<ρℓ`.
  * The relative loss is `O(1/w²)` against `≫1/log w` from (7).
  * The case `r>L^.14` goes into HUB's deletable set: `O(XL^{−.14}+√X)`, which is less than `L^{−κ}` mass.
  * Net loss in (1): `L^{o(1)}`. HUB's `1.9·10^−6` exponent margin survives asymptotically.
  * The minima stay unrestricted, because HUB §2's size checks do not depend on Z.
* **Uniqueness.**
  * A is squarefree. §8 at `U=1` gives `T=1`, `sf(G′)=G` and credit exactly A.
  * Then `G′|A` is squarefree, so `G′=G`, `d=A/G=B` and `u=Bz`. The interval minimizer is therefore unique.
  * This is "unique within `b|credit|A` at that level", not an unrestricted minimum. The note says so ("Not a minimum
    over arbitrary credits").

### 3.3 §§8–10 points that §11 uses — checked

* **(9) and (15).**
  * `4Gu²=4bBFz²`;
  * `x/G=B(V/F)`, so `(z,x)=1` gives gcd exactly B and credit `bF`.
* **(13) diagonal.** With `T=1`, the quotient character is `BFEH` up to squares. It is principal iff `B~E` and `F=H`,
  that is iff `E′H=sf(G)`.
* **Statement scope.** §8's "every lift with credit `A′|AU`" holds even without `b|A′`. For example it excludes coefficient
  1, which is consistent because `E′=1` is counted.
* **Exponents.** (14), §9.3, the (11) b-cost (`.30ℓ−D₀(a)−.020=.1468`) and §10's MATCH condition
  (`γ′+2δ=ρℓ−.006<ρ′ℓ`) all agree with my calculations.
* **Interval length.** `L^{−.82−σ}/16≥L^{−γ′}` follows from `ρℓ−σ>.83`.
* **Lower bound.** `h′≤X^{8/w}y²` is generous (the actual bound is `X^{6.2/w}`). Then `b|ph′+1` and
  `τ≤X^{O(1/w)}` give `o(XL^{−.14})`.

### 3.4 Challenges considered and dismissed

* **E-sum mass.** Is the E-sum through `√(2X)` really `L^{o(1)}`? Yes: the outside Euler factors are `O(w)` below `L^100`
  and `O(w²)` above `X^{1/w²}`.
* **H₀ at small primes, including 2.** These are fine: `1/H₀` is exact in the digit model, and the Legendre tests are at
  odd `r|k`.
* **Choice of the sets S.** S may be arbitrary (non-interval) sets fixed in advance. GRH is not used on S.
* **T=p.** `−pE′HH₀` is non-square, and the extra factor 2 is a constant.
* **Order of choices.** Does U depend on F? The count runs over `(F,H)` jointly, so it does not matter.

## 4. Required fixes (by location)

1. **§0 "Extension".**
   * Scope the first sentence: it holds "after §11's further deletion, with `S={r∈M:r≤exp(L^.5)}` in the prescribed list".
   * Replace "At subpower multiples" with "For `credit/b≤p^{10^−22}`". The theorem holds up to a fixed small power, which
     is stronger than subpower; the current text undersells it and is vague.
   * Replace "many actual outside letters" with "`>.001w` M-primes of V outside S, to odd exponent".
2. **§0 Label §§8–11.**
   * Pin HUB, for example at `74171cbb2`, the HUB at `7ef1b43cb`.
   * Name the HUB §§1–4 internals that the variant **adapts**:
     * the prime floor `L^C`;
     * MATCH §4 (6), (7) and §4.3 replacing the DENSE §4 root count of HUB §2;
     * the MESH §2 q-uniformity.
   * Add that HUB's existing reviews do not cover this re-run.
   * Mention the §11 extension of the digit estimate to moduli `p^{10^−22}`, which is internal but new.
3. **§11 proof, `E′=b/E`.** Write "half the nonzero **s**-digits, `s=b/E`" to match the §9.1 pair `(s,V)`.
4. **§11 larger modulus.** `r≤39` gives at most 37 differencings, so "38 square roots" is conservative. Optionally say so.
5. **§10 / §11 ledger.** State the index count explicitly: `L^.019 − 3·L^.019/4 = L^.019/4` before §11, then
   `L^.019/8` after it. §10's "at least `L^.019/2` up to the negligible pair deletions" should say `L^.019/4` after them.
6. **§11 squarefree variant.** Add one line each:
   * the roots are units mod `Pq`, so b is coprime to Pq;
   * the HUB minima remain unrestricted at `Z=L^.16`;
   * the uniqueness step: `G′|A` squarefree gives `G′=sf(G′)=G`.
7. **Review line.** It still reads "none". Record this review and A/B, and mark the §§8–11 label "cross-review owed"
   until a §§8–10-specific review lands. I saw none in `main` for `c8b91e29a`.

## 5. Labels, scope, triage, falsifiers

* **Label.** PROVED relative to the inputs listed, once fix 2 is applied. The §§8–10 base has not yet had a dedicated
  cross-lab review that I could find.
* **Scope.** The scope statements are honest:
  * fixed p;
  * selected levels only;
  * not the unrestricted minimum;
  * no iteration;
  * the variant only at `Z=L^.16`, not `.47`.
* **Falsifiers.** F1–F4 are unaffected. §11 introduces no new parity, square or composite dependence: its sign tests use
  primality of p, and the variant keeps HUB's split t.
* **Triage.**
  * NULL is right for STATUS.
  * §11 is a scoped no-go: at the selected levels, a credit covering b costs `>exp(.001wL^.5)`. If it is kept in
    FRONTIER at all, merge it as a clause into the MATCH/RELEASE next-credit §6 line, which has the same root cause
    (fixed-p rarity of cheap next credits). Do not give it a new line.
