# Hostile cross-lab review (Opus): `notes/z106/PACKET.md` + `scripts/z106_packet.py`

Assigned commit: `54485b049` (read via `git show`, not the working tree). Reviewer: Claude Opus, 2026-12-13.
Dependencies: Lean-checked Dirichlet GRH (STATUS §1B convention, unrefereed), Weil–Estermann, Mertens, the linear
sieve (f, F at s ≤ 3), Shiu (§4), `notes/z102/RECORD.md` §18 (B), `notes/z99/RECORDS.md` §1 (opposite signs).

**Verdict: ACCEPT-WITH-FIXES.** §2 and §4 Propositions and the §3 uniform obstruction hold as stated, at the stated
scope and with GRH as the only non-classical input. The **finite evidence is inconsistent with the stated filter**
(required fix F1 below): the script uses `t≡1 mod 4`, while the note says `y≡D mod 4D²`, i.e. `t≡1 mod 8`. Several
quoted instances depend on this. Triage BARRIER-SCOPED and `STATUS delta: none` are appropriate. No ES claim; no CLAIMED.

## 1. Proofs checked line by line

**§1 setup.** (1) together with `y|(p+k)/4` is equivalent to (B) of z102 §18 (`4xy | p(x+y)+1`) in both directions. The
denominators `dx,dy,pdxy` sum to 4/p. The López substitution `k=4yA−1, x=yB−1 ⇒ p=4yAB−4A−B` is correct, and so is
`4D|k+1 & 4D|p+k ⇒ 4D|p−1`.

**§2 Proposition.**
* **Sizes.** `k=aK∈[.82p,.869p]`, `x=bX∈[H,1.0404H]` and `x/y∈[1.149,1.22]` are as claimed.
* **Congruences.** `K≡−p (4D²)` and `abKX≡1+pD (4D²)` with `a,b≡1 (4D)` give `k≡−p (4D)` and `y≡D (4D²)`. Since D is
  even, `1+pD` is a unit mod `4D²`, so the progression for X is a single unit class. ✓
* **Sign twin.** The two realizations share y, and their x differ by `b/a` with `χ(ab)=−1`, so exactly one has
  `χ(xy)=−1`. Each pair arises from at most two `(K,X)`. ✓
* **Level of distribution.** For `(m,pDab)=1`, `m|t ⇔ abKX≡1 (pm)`, and `g(m)=φ(m)/m²` is right. Estermann's bound and
  the frequency bookkeeping give an error of `q^{1/2+o(1)}`, with `q=pm` larger than both box sides. Summed to
  `L=H^.303` this is `p^{.5+o(1)}H^{.4545}` against `N≫Hp^{−.010}`. The margin at α=.95 is `p^{.0082}`, which is
  positive. ✓
* **Sieve.** I checked:
  * `s=.303/.101=3`, so the lower constant is `f(3)=(2e^γ/3)log 2`.
  * For the upper count, `s=3−u∈(.0297,2]`; F(s)=2e^γ/s is valid there, and the `z^s` truncation handles s<1.
  * Enlarging the weight from `1−u/2.97` to `1−u/3` gives the exact integral `(2e^γ/3)log 3`.
  * The cost satisfies `ω−log H/log Y ≥ 5/3` when ω≥5.
  * `(5/3)log 2=1.155 > log 3=1.099`, so the margin is small but positive.
  * Discarding square factors ≥z costs `≪H^{.899+o(1)}`, which is negligible.

  The phrase "at most three times" is loose but harmless: mℓ with `m|P(z)` and ℓ≥z determines ℓ.
* **Reciprocity.** `(−p/k)=(y/k)` follows from `py≡−1 (k)`. `(D/k)=χ(D)` follows from `k≡7 (8)`, `p≡1 (8)` and
  reciprocity on the odd part of D. Together these give `χ(xy)=−1 ⇔ (k/t)=(−p/t)`.
* **Twins at individual ℓ.** They cannot both be in the full class since `|a−b|<ℓ`. ✓
* **Uniformity in D≤p^.001 and α∈[.95,.9999].** The GRH twin count is `p^{.002}/400 ≫ p^{.0015}log²p`. V(z) is
  unaffected by `g=0` at primes dividing `Dab`. The error term is D-free. ✓

**§3 obstruction (H=p^.9999 only).**
* **I exits.** From `u≤v≤2u` we get `dn²≤(3/2)(pz+1)/z²≪p^{.0001}`. The identity
  `(4dnu−p)(4dnv−p)=p²+4dn²` is verified, both factors are positive, and τ gives `p^{o(1)}` per (d,n).
* **II exits.** `dun≤(p+z)/(2z)` and `z(4dun−1)=p+4du²` are verified. There are `≪p^{.0001}log²p` triples.
* **From z to D.** `(p+k)x=pz+1`, so `x|(pz+1)/4` and D|y give `p^{o(1)}` choices of D per z.
* **Static label.** It forces `D|(p−1)/4`.
* **First-slot II.** `k>p/1.3` gives `(p+k)/4+1<k`.

The exceptional set of even D therefore has size `p^{.0001+o(1)}`, out of `≍p^{.001}`. ✓ This is scoped correctly to
H=p^.9999. At α=.95 the same count is `p^{.05}`, and the argument gives nothing. The note does not overclaim this.

**§4 Proposition.**
* **Prime pairs.** GRH supplies them: `Q/(rφ(4D)logQ)≈e^{.099w}/w² ≫ e^{.05w}w^4`. A product of r members lies in
  `[Q^r,1.0101Q^r]`. `A≤e^{.02}Q^{2r}≤1.03p^{.01}`. ✓
* **Sign matrix.** Switching i multiplies the vector by the column `(a_ib_i/ℓ)`. A rank deficit is equivalent to some
  s satisfying (2).
* **s=t is excluded.** `(a/t)=(t/a)=(−pD/a)=χ(a)` since `a≡1 (8)` and `a≡1 (D′)`, so the column product is −1.
  Numerically 34564/34564 instances agree (below).
* **Bad t.** Condition (2) has density 2^{−r} by CRT over disjoint pairs, and `t/s` lies in one class mod A with
  `H/(Ds)≥z>A`. This gives `≪H/(DA)·2^{−r}log p`, and the `A/z` term is negligible.
* **Shiu.** The modulus `pD≈p^{1+o(1)}` is below `(pH/A)^{.6}≥p^{1.16}`, and `A` is coprime to `pD`. Cauchy gives
  `2^{−r/2}` (the note's `log^{C+1}` is looser than needed).
* **Comparison.** The ratio is `D³2^{−r/2}polylog = e^{.003w−.0173w}·poly(w)→0`. ✓
* **Multiplicity.** There are `2^{r−ω}≥2^{r−4}` good choices and at most `2^r` preimages per pair, so the loss is at
  most a factor 16. ✓
* **Sieve margin.** With `N≫Hp^{−.011}` the margin at α=.95 is `p^{.007}`. ✓

**Label.** "PROVED rel. Dirichlet GRH as in STATUS §1B (Lean checks reported, unrefereed)" matches the STATUS convention
(lines 29 and 67). GRH is genuinely needed for §2. It is a least-prime-nonresidue-type demand at `p^{.003}`, far below
Burgess.

## 2. Finite controls: independent replay

* **Assigned script.** It runs in 2 s (`ulimit -v 500000`). Its output reproduces every table entry and every §4 pivot
  figure.
* **Independent engine** (sympy, `/tmp`, not committed):
  * **B column.** I enumerated B through `(4dx−p)(4dy−p)=p²+4d` over all d. The counts match at 409, 577, 1129, 1801,
    2521, 3361, 5569 and 9601 (7, 7, 4, 6, 0, 8, 11, 8), and balanced B is 0 at each.
  * **Partial column.** I enumerated it by y-then-x and got exactly the script's rows and exits.
  * **Reciprocity.** The §2 sign equivalence holds in 928/928 cases, over 40 hard primes in [10⁴, 3·10⁵] and
    D∈{2,4,6,10,12,30,60,84}, with `y≡D (4D²)`.
  * **§4 symbol.** The identity `(a/t)=χ(a)` holds in 34564/34564 cases.

**F1 (REQUIRED). Filter mismatch.** The script tests `y % 8 == 2`, i.e. `t≡1 mod 4`. The note's §3 says "`y≡D mod 4D²`"
(=16), and §2 has `t≡1 mod 4D`. With the stated filter (`y%16==2`, rerun of the same script with only that change):

| p | partial | I | II | signed | shifted |
|--:|--:|--:|--:|--:|--:|
| 1129 | 2 (not 3) | **0** (not 1) | 0 | 0 | 0 |
| 2521 | **0** (not 1) | 0 | 0 | 0 | 0 |
| 3361 | 2 (not 6) | 0 | 0 | **0** (not 4) | 0 |
| 5569 | 3 (not 9) | 0 | 0 | **0** (not 2) | 0 |
| 29761 | 31 (not 50) | 1 | 0 | 15 (not 27) | 3 (not 4) |
| 9601 | 7 | 0 | 0 | 5 | 0 |
| 83449 | 92 | 0 | 0 | 44 | 5 |
| 102001 | 92 | 2 | 0 | 49 | 15 |

The rows for 1801 and 409 are unchanged. The consequences are as follows:
* **2521.** The quoted sole partial row `(989,938,2391)` has `t=469≡5 mod 8`. It is **not** a §2-type row (`938≡10 mod
  16`); under the stated filter 2521 has no partial row at all.
* **§4 pivot sentences.** The figures for 5569 ("two signed") and 3361 ("four signed") likewise come from the looser
  filter.

The fix is one of the following:
* change the text to say the partial column uses `t≡1 mod 4` (a deliberate superset; the sign equivalence of §2 needs
  only that and `k≡7 mod 8`, both of which the script has); or
* switch the script to `% 16` and re-tabulate, replacing the 2521, 5569 and 3361 sentences. With `% 16`, 9601 (5 signed,
  0 exits) carries the pivot conclusion.

Either way the qualitative conclusions survive: balanced B is 0 everywhere, and some signed rows have no least-lift
exit. Only the quoted instances and numbers change.

**F2 (optional).**
* 409 and 577 are **not** in the six Mordell classes (409 and 577 are both ≡3 mod 7). They are line-zero controls,
  consistent with z99, but §1 says "fix p in the six Mordell classes" and the table lists 409 unmarked. Mark them as
  non-hard controls.
* The table omits 577, 5569 and 9601, although the script prints them and §4 quotes 5569.

**F3 (optional).**
* §2 states `F(s)=2e^γ/s` "for 0<s≤2". It is classically valid for s≤3; the statement as written is correct but
  understated.
* "At most three times" can be "once".
* A pointer to the earlier `Ω≤4`-type Richert weights in the repo (z83 `G11_OMEGA2`, almost-all-p) would help priority
  readers. The present result is at fixed p and is a different statement, so there is no priority conflict.

## 3. Scope

* The §0 scope is accurate. These are partial labels at each large hard p, conditional on GRH. The result is not a
  payment and does not force `k≡−p mod ℓ` at the ≤4 remaining primes.
* §3's obstruction concerns automatic repayment at the top scale only, for all but `p^{.0001+o(1)}` choices of D.
* The note correctly disclaims that the `2^r` switches give a vector space for signs only.
* Nothing here moves B2 or any STATUS row. `STATUS delta: none` is agreed.
* Promotion: at most one FRONTIER §6 line, merged with z102 §§18–21 if it has the same root cause, once F1 is fixed.

## 4. Not checked

* The z102 §18 "paid fresh maximum" consequence quoted in §1 (taken as reviewed there).
* The exact definitions of I/II exits in z80 `ES_JUGULAR` §11 beyond the script's implementation.
* Sharp constants in Shiu and in the linear sieve beyond the inequalities above.
* The Lean status of GRH.
* The large p (29761, 83449, 102001) on the second engine. Only the assigned script was run there, including the
  `%16` variant.
