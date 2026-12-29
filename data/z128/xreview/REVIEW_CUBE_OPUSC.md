# Hostile cross-lab review of z128 CUBE at `82116a9dc` (Opus, reviewer C)

Object: `git show 82116a9dc:notes/z128/CUBE.md` (146 lines). `git diff 752b47eba..82116a9dc` touches only this note: there are no
scripts or data to replay. Author: Astra. Reviewer: Claude Opus, independent; I did not see the other reviews.

**Verdict: ACCEPT-WITH-FIXES.** I checked every deduction in §§1–6 by hand and found **no mathematical error**. All the fixes
concern scope, quantification, credit and one sharpening of §6. Triage NULL is right, with §6 as a scoped barrier line.
STATUS delta none: agree. There is **no CLAIMED proof** and nothing here moves ES.

## 1. Coverage

| item | how | result |
|---|---|---|
| §1 algebra: `x/G=k(T+1)/(4G)−u²`, `4G∣T+1`, floor = BANK §8 `e`, `D∣e`; `X/G=UT−u²=uv+Te`, `e≤2u/Y`, `D∣X/G`; `4X₊−p=hT`, `h=4GJu−k`, `(h,J)=1`; `J=⌊U/u⌋`; `0<u<T/2<v` | by hand, then a toy replay (below) | correct |
| Matching BANK §8 definition (`j=⌊(x/G+u²)/(ku)⌋`, `e=(x/G−uv)/k`) and the REMDESC §1 / SCARCITY (3) Type II shape at label T | read the sources | correct: the static state is a Type II state at primary T with secondary k |
| (4) with `h=1` gives `4/p=1/(Guv)+1/(JGpv)+1/(JGpu)` | by hand and in the replay | correct, so "pays iff h=1" is right |
| §2: (5) is a unit mod M, the 2-adic and 3-adic exponents of `4D_sF_s`, `D_mF_m` suffice for `4G_sD_s∣k+1` and `4G_mD_m∣p+k` even when 2∣G_s or 3∣G_m; `v_i(z)=0` (evenness of `a↦(G/a)` checked; moving side via `(G/p)=1`); joint surjectivity; `w_i≠0` via 2, 3 and `s≡5 (24)`; `S≤p^{.11δ}` | by hand | correct. "Fixed-AP PNT" is only modulo 24 plus pigeonhole over `2^{1+π(B)}` patterns. Modulus 8F would **not** be in the Siegel–Walfisz range at `x=L²`, but it is not needed |
| Circuit rule (6): consistency of the last condition from `v_i(k)=0` and `(−p/k)=1`, which needs `(p/k)=−1` | by hand | correct |
| §3 alternative: the circuits `S h t_a t_b t_c` and `S h t_{ab} t_c`, the independence and nonzero projections of c, ab, distinctness, "exactly one sign works", the counts after pigeonholing α, the class mod M and (p/h) | by hand | correct |
| §3 character case: well-definedness of χ (the b-avoidance list is exactly what is needed for `z′ab, z′b∈𝒟`), multiplicativity, `χ=f` on 𝒟, condition (8), all four sub-branches (sign of (8) × dyad versus fixed q), the sizes `m≤H^{.4}`, `k≤p^{θ+ε}` | by hand | correct |
| §4: χ factors through `8F_sF_m`; Burgess on the APs mod 8F; the Vinogradov-type bound with `log(log V/log y)<1/2 ⇔ ξ<√e·ε/2`; the error `2^{π(B)}π(y)`; the 8-pattern count for `q∉𝒟`; BT cost, convergent-tail and `2^{−π(B)/2}log L=o(1)` regimes | by hand | correct |
| §5 Fourier formula `∏|cos(2πj z_s (bk/s)^{-1}/s)|` | hand derivation, numeric check on random 5-prime cubes | exact |
| §5: second moment `=1/2−1/(2(s−1))`; mean `≤2^{−(n−o(n))/2}`; worst-case `(1+H/S)` transfer to ℋ costing `2Y⁴`; Markov plus union over `exp(.04n)` pairs (j,b); Erdős–Turán | by hand | correct |
| §5 sieve: bijection "u∈I, u≡c mod Db" ⇔ arc of length `|I|/(Db)`; `Db≤exp(.02n)`; local densities (ρ(2)=1, ρ(3)≤2, primes of k automatically fine); remainder `≪n·exp(−.01n)`; `V(Z)≫(log Z)^{−2}`; main term `≥Y^{−5}` | by hand | correct |
| §5 large squares for r and for h (`k∣h²+4GpJ²` checked); `O_ε(1)` primes l per value; `2^{ω(m)}≤8·2^n` (at most three extra primes in m); total loss against `|ℋ|2^nY^{−5}` | by hand | correct |
| §6 identity `4/p=1/A+1/(pC)+Gu²/(pAC)`; reduced denominator equals (unfunded factor)²; CAP_TO_ES §1 trapping at `a=0` | by hand and in the replay | correct |
| §6 rarity: `Gu∣(k+1)/4` at e=0, one p class mod k, factorial tail | by hand | correct (and extendable: F2) |
| SCARCITY compatibility, against both the `82116a9dc`-era text and main `35f2d156f` | read §§2–4 | compatible (§4 below) |
| JOINT §§18–21 priority | skim | GRH-conditional there; the cube Fourier device is JOINT's (F3) |

**Toy replay** (`mktemp -d`, uv with sympy, `ulimit -v 2e6`, under 90 s, one process). I took 150 primes `p≡1 (24)` near 10⁶ and
random squarefree `k≡3 (4)` with `(p/k)=−1` built from 3–4 primes below 200, and for G in {1,2,3,5,6,7,10,14,15} all roots
`0<u<k/2`. For J ≤ 5 I asserted every identity of §1, (3), (4), the floor formula, `k∣h²+4GpJ²`, `(h,J)=1`,
`gcd(u,X/G)=gcd(u,U)`, the §6 identity on both tests, and the exact reduced denominator (when `(u,G)=1` and u is
squarefree). There were 25,120 states and no failures. As expected there were no `h=1` hits. A first run "failed" the
denominator assertion only at a u sharing the prime 3 with G, which is outside the note's hypotheses (r is rough), so the
hypothesis is genuinely used. The Fourier product formula matched direct evaluation to 1e−9 on 200 random cubes.

**Not checked:** Burgess, Linnik, BT, Erdős–Turán and the fundamental lemma as black boxes, together with their uniformity
in the stated ranges (I checked that the ranges are the standard ones); the internals of BANK §8, LEAST §2, REMDESC and
JOINT; any numerical onset; JOINT priority beyond a skim of §§18–20.

## 2. Substance: what the theorem really says (challenge)

The mathematics holds. The headline wording oversells sizes, however. With `n≍ε log p/(400 log log p)`:

* **Paid part.** It is `D≍Y=exp(10^{−7}n)=p^{Θ(ε·10^{−7}/log log p)}=p^{o(1)}`, while `u≍k≥p^δ`. "Actual partial root
  payment" pays a subpolynomial factor `D/u≤p^{−δ+o(1)}` of u.
* **"Exponentially small" floor.** The smallness is exponential in n, not in log p: `e/u≤2/Y=p^{−o(1)}`, and the absolute
  floor can be about `U/Y²=p^{δ−o(1)}`.
* **Number of u.** `exp(.6n)=p^{o(1)}`.
* **Onset.** For ε=.01, `n≥1` needs `log p≈5·10⁵`, and `D_s≥2` (that is `Y≥2`) needs `log p≈8·10¹²`. Below that the payment
  and the floor gain are literally trivial. The note disclaims any numerical onset; it should still say this once.

**Value.** Heuristically, minimising over BANK §8's `exp(c_ε log p/log log p)` (G,u) pairs would give `e/u` of the same
`p^{−o(1)}` quality. What CUBE adds is a *pointwise, unconditional* version with roughness and with large squares removed.
JOINT §18 needed GRH for this. That is a fair methodological gain (Burgess together with the circuit/character
alternative), and it is not a STATUS item.

**Failure points I stress-tested.**
* Correlation of ℋ with classes mod S: handled robustly by the worst-case `1+H/S` bound.
* Dependence of α on trial h and its reuse in the character case: harmless, since α only defines 𝒟.
* Collisions of Linnik primes with S and q: excluded by projections.
* Sieve primes dividing k, G, J or D: correctly automatic or singly forbidden.
* `Db` staying inside the discrepancy range: yes.
* Simultaneity over J and both sides at one l: obtained by Markov on summed losses. This is stated tersely ("all but a
  vanishing fraction") but is valid.

None of these breaks.

## 3. Required fixes

* **F1 (§0 Result and Scope).** Quantify the claims: `D≥Y/3`, `Y=exp(10^{−7}n)=p^{o(1)}`, relative floor `≤2/Y` (subpolynomial,
  "exponentially small *in n*"), absolute floor up to `p^{δ−o(1)}`, and `exp(.6n)=p^{o(1)}` choices of u. Add one sentence
  that the statement is vacuous until `log p` is of order 10¹³ at ε=.01. Without this a reader of the §0 line would
  overrate "payment" and "exponentially small".
* **F2 (§6 rarity).** The warning covers only (2) and h=1 in (4). It should also cover the **moving test**, since that is the
  first headline item. Exact `u∣x/G`, that is `Gu∣(p+k)/4`, puts p in one class mod `4Guk`. Summing
  `1+P/(4Guk)` over `u<k`, `G=P^{o(1)}` and k gives `P^{.34+o(1)}+P^{1−c+o(1)}` by the same factorial tail.
  *Recommended sharpening (reviewer sketch, author to verify):* all three exact events are Type II marks with k as **primary**
  (moving test) or **secondary** label (e=0 in (3) gives a mark at primary T with secondary k, and so does h=1). Then:
  * II primary at k: count triples `gab=(p+k)/4`, `k∣a+b`, giving `≪P log²P/k` primes per k.
  * II secondary at k: SCARCITY §4.1 second face, giving `P^{o(1)}(1+P/k)`.

  Both are rare over k with `ω(k)≥c log P/log log P`. So for almost all p *no* ES solution has such a k as a Type II label
  at all. I did not check the I-primary face `p(pk+1)/4`. Also label the §6 assertion: PROVED rel. Mertens, Stirling and the
  divisor bound.
* **F3 (credit, Prior paragraph).** State explicitly that the §5 Fourier product and discrepancy device (formula, Erdős–Turán)
  is JOINT §18's, where it was GRH-conditional through the selection. CUBE's novelty is averaging over one varying prime l,
  plus the Burgess/circuit construction of §§2–4.
* **F4 (§0 Label).** Add the divisor bound and Stirling (§6), and Chebyshev/PNT for the dyad counts in §3. Note the
  `(p/k)=−1` consistency requirement in the circuit rule; it is implicit now.

**Optional (form).**
* Overloaded symbols: e (Euler's number and the floor), h (the price and, in (7), the prime), v (the functional and the
  cofactor). Renaming the variable prime l throughout and writing exp(1) for Euler's number would remove two of these traps.
* Spell out the Markov step at the end of §5.
* The `SCARCITY.md` link does not resolve at `82116a9dc`. It resolves on main, but main's SCARCITY §4 has since been
  rescoped (`35f2d156f`, "all-label scope"). Re-read it when merging. CUBE remains compatible (§4 below).

## 4. Compatibility with SCARCITY and rarity

SCARCITY §§2 and 4 (main) require a **rich slot x** (`ω(x)≥c log X/log log X`). CUBE's x, X and X₊ need not be rich:
`G≤L^{o(1)}`, and D is a prime power. SCARCITY §3's lower bound needs the full primorial F to divide x; CUBE plants only
`G_mD_m` or `G_s` and claims nothing at F=1. So there is no conflict. CUBE's richness sits in the **label** k, and
§6, extended by F2, is the label-side twin of SCARCITY's factorial tail. Consequence: any finish must leave the label k.
The §6 "Next test" (X₊ with modulus hT, k absent) is the right direction and is correctly marked Assessment.

## 5. Triage

NULL for the mechanism (§§1–5): agree. §6, with F2, is worth one FRONTIER §6 line **merged** into SCARCITY's rich-level line,
with the same root cause (factorial tail, here on the label) as BARRIER-SCOPED/METHOD-CX. No new barrier class.
STATUS delta none.
