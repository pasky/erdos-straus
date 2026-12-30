# Hostile review: z133 CONTRARY (Opus 5.5, cross-lab)

Target: `notes/z133/CONTRARY.md` at `4a892d72c`. The diff `64dabdfcc..4a892d72c` touches only the note: no scripts, no data.
Author lane: Astra. Reviewer: Opus 5.5, independent. I made no changes to the work.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error. Every deduction in §§1–4 checks line by line on paper.
The algebra is replayed on real data: 628 P hits, 295 Q hits, and the §1 trial minimum at eight primes. The required
fixes concern labels, scope and context, plus one consequence that the note leaves out (§2's `{1,2}` case reaches the
STATUS §2.5 target primes).

Proposed triage: **BARRIER-SCOPED** for §1, as the author says. Merge its FRONTIER §6 line with the z126 WILD line, since both
have the same root cause (the prefix minimiser of MIRROR's determinant at `q=2ℓ`). I also recommend that the orchestrator
consider a FRONTIER §7.9 pointer, or a STATUS §2.5 sentence, for §2's unconditional all-depth P exclusion at the endpoint
2 (fix 4). STATUS delta: none until that decision.

## 1. Line-by-line checks of the substance

### §1 Motivation identities (not load-bearing)
* The identity `4uS=p+r, 4uR=ps+1 ⇒ A=(rs−1)/(4u)=sS−R` checks.
* So does `4/p = 1/(uS)+1/(puR)+A/(uSR)`: it reduces to `S+pA=rR`, which holds after multiplying by `4u`.
* `A|uS² ⟺ A|uSR` holds because `R≡sS (A)` and `gcd(s,A)=1`, as `4uA=rs−1`.
* Debt one holds because `1+4uA=rs`.
* "D=1 pays" is the tautology `(sr−1)(p+r)/q−r=p`. This is fine, since it only cites DEDEKIND_ES §4.

### §1 Determinant lemma — VERIFIED
At π (1/2 at ℓ, 1 elsewhere), take `q=ℓ^j h`. Then `r≡−1, s≡−1 (h)`, `r≡−1/2, s≡−2 (Z)`.

1. `Z | 2r+s+3 = h(2a+b)` and `(h,ℓ)=1`, so `q ≤ 2r+s+3`.
2. The function `f=(rs−1)/(2r+s+3)` has partial derivatives with numerators `s²+3s+2>0` and `2r²+3r+1>0`.
3. `f((Z−1)/2, Z−2) = [Z(Z−3)/2]/(2Z) = (Z−3)/4`.
4. Equality forces `2a+b=Z`, hence `2Z/h=Z` and `h=2`. This needs `(Z+1)/2` even, i.e. `Z≡3 (4)`.
5. At `ℓ≡3 (8)` the residues `(ℓ−1)/2` and `ℓ−2` are odd, and `D=(ℓ−3)/4` is an integer.

"Negative" here agrees with MIRROR §18's `(q/p)=−1`. At `p≡1 (840)`, with `p≡1` modulo every prime `≠ℓ` up to T, one has
`(q/p)=(2/ℓ)^{v_ℓ(q)}=(−1)^j`.

Consistency with MIRROR §18's gcd reduction: at the minimiser `D` is even and `v=(p+r)/(2ℓ)` is odd, because
`p+(ℓ−1)/2≡2 (4)`. Odd primes `g|D` have `2ℓv≡2 (g)`. Hence `(D,v)=1`, as MIRROR requires of a minimum.

**Replay (exact Python):** for `ℓ∈{11,19,43,59,67,83,107,131}`, over all negative `q≤20000` (this includes `j=3` at 11 and
19), the unique minimum is `q=2ℓ, (r,s)=((ℓ−1)/2,ℓ−2), D=(ℓ−3)/4` at every ℓ.

### §1 Ordinary realization — VERIFIED
* CRT is compatible because `f>T`.
* p is 1 mod 840 and `p>T`, since `p≡−1 (f)` gives `p≥2f−1`.
* The least nonresidue is ℓ by reciprocity and the supplements.
* The ★ identity holds: `4BC=B(f+1)=p+1+B`, and the three reciprocals sum to `4BC/(pBC)`.
* Linnik plus `lcm(1..T)=e^{T(1+o(1))}` gives `log p≪T`.
* "No ET period ≤T hits p" follows from `M|lcm(1..T)`. **It is conditional on π being sterile**, which §4 supplies only
  relative to abc and only at non-exceptional ℓ (see fix 1).

### §2 P exclusion — VERIFIED (the "linear threshold" (2), and the `{1,2}` all-depth case)
* **`e|K`:** modulo e, `b≡−a` and `ma²≡−ℓB²`, and `ℓBH≡Da`. So `ℓB²(ℓmH²+D²)≡0`, and `ℓ∤e`.
* **(3) at the start:** `ℓmHβaB = mβa(βa+αb) = mβ²a²+u(ℓB²+e)`. Checks.
* **Initial marker:** `β(βa+αb)−(β−α)βa = u(a+b) = uce`. Checks.
* **X preserves C under the swap:** `ℓαHR+D(ℓHR−x) = ℓβHR−Dx`. Checks.
* **Y-transform:** I expanded `(αKx−α²C)/u` and obtained `αℓmH²x/u−αℓHR+Dx = ℓα H R' + D x`. Checks.
* **Integrality:** `T'R' = mH(Tx)−u(TR)` and `T'C' = αK(Tx)−α²(TC)`. Hence `e|T'C'` without dividing by u. Checks.
* **No double test:** both tests together give `4u>ℓmH²≥4ℓ`. Each test is self-cancelling. So the moves alternate.
* **YX decay:** `R_old > (ℓmH²/(2u)−1)R_new ≥ (ℓ/u)R_new`.
  * With `u^{−i} ≤ R ≤ B(u/ℓ)^i` and `ℓ/u² ≥ ℓ^{1/2}`, one gets `i ≤ 2(L−1)` and `T ≤ u^{2L−1}`.
* **Stop:** `s+t ≤ 1/2+2st ≤ 3/4` gives `ue ≥ ℓmHxR/4`.
* **Identity:** `D²C+DxK = ℓH(DmHx+D²βR)`. Checks.
  * For `D<0`, the bracket is nonzero because `|D|β<αβ` and `mHx≥2uR`.
  * Its size is at most `|D|(1+|D|/2)mHx`.
* **gcd step:** `gcd(e,ℓH) = gcd(e,H) | gcd(K,H) | D²`. Then `e/g` is coprime to `ℓH/g`, which gives
  `e ≤ |D|³(1+|D|/2)TmHx`. With `TR≥1`: `ℓ ≤ 4u(|D|³+|D|⁴/2)T² ≤ 6u|D|⁴T² ≤ 6|D|⁴u^{4L−1}`. Checks.
* **`{1,2}`:** `u|m` and e is odd (`ℓB²` is odd), so `T=1`. The refined product is `≤1/(2ℓ)`, so `(ℓ−2)R ≤ 3u = 6` and
  `ℓ≤8`. Checks.

**Replays.** C enumerator of all P data `4abd=N+e`, `e|a+b`, `ℓ∤abcde`. It reproduces the known count 64 = 2·32 at 17³.

* **`{1,2}` (both orders):**
  * zero P hits for every prime `11≤ℓ≤101` at `K=1,3`, for `11≤ℓ≤31` at `K=5`, and for `ℓ=11,13` at `K=7`;
  * hits do appear at `ℓ=3,5`, consistent with `ℓ≤8`.
* **General weights ≤6 at `L=1`:** zero hits at any eligible `ℓ≥max(8,u⁴)` for primes up to 12000. This is a weak test,
  because level-1 P data are scarce.
* **Walk invariants:** exact Fraction walk on all 628 P hits with weights ≤12 at ℓ≤31, `K≤5`.
  * (3), integrality of `Tx,TR,TC` and `e|TC` hold at every step.
  * Every walk stops.
  * `e ≤ |D|³(1+|D|/2)TmHx` holds in 628/628.
  * The exact stop identity `ue = ℓmHxR(1−s−t)` holds in 628/628.
  * Where `ℓmH²≥8u`, the final `ℓ ≤ 6u|D|⁴T²` holds in 350/350.
  * No hit with `ℓ≥u⁴` exists, so the `T≤u^{2L−1}` count is vacuous on data.

### §3 Q sparsity — VERIFIED
* **Q system (4):** both identities follow from `FHce = h(mab−1)` and the expansion.
* **`max(a,b) ≤ 2N²`:** `f ≤ F+2 ⇒ ma ≤ 2F+2`, and `e ≤ ma²+1` gives `b ≤ Fa+(F+1)/(ma)`. Checks.
* **Weighted walk:** with `X=√βa, Y=√αb`, the reflection is smaller iff `X > (V/2√u)Y`. The moves alternate.
  * Stop: `h ≥ Vab/4 ⇒ ab ≤ 2/d ⇒ d ≤ 2u^{2n}`. The gap `u^{2n}(4dab−1)` is a positive integer, and the second identity
    in (4) survives the reflections. Hence `h ≤ 16Wu^{4n}`. Checks.
  * Long walk: `L_{j+1} = S_j < (2√u/V)L_j` for `j<n`. This needs move `n+1`, which "not stopped by step n" provides.
    Checks.
* **Exponents:** `(1+12n)/10⁹ ≈ 0.0012` and `3/10⁹+(1204+…)/n ≈ 0.01204`. Both are `≤0.013`.
* **Counting:**
  * `(2βa−Vb)²−(V²−4u)b² = −4βh` checks.
  * Ideals of norm n number at most `τ(n)`.
  * Conjugates are polynomially bounded above, and bounded below via the integral norm.
  * `ε ≥ golden ratio` gives `O(log NW)` units.
  * Pooling weights and `(d,h)` gives `X^{.026+o(1)}`, which is `≤ X^{.05}`.

**Replays.** C enumerator of all Q data with `a≤b` and any F (not only prime powers). It reproduces M17's
`D_Q(17³)=73` and `D_Q(17⁵)=245`.

* **Distinct Q moduli `F≤20000`**, weights `{1,2}`: 20 (15 up to 3000). The other pairs ≤5 give 0–58. They are sparse, as
  §3 says.
* **Walk dichotomy:** exact Fraction checks on all 295 hits with `F≤20000`.
  * The Pell form identity holds in 295/295.
  * Of these, 123 are trivial (`dh≤2W`).
  * The other 172 walks stop within 5 moves. Alternation, `h ≥ Vab/4`, `ab ≤ 2/d`, the gap, `d ≤ 2u^{2n}` and
    `h ≤ 16Wu^{4n}` hold in 172/172. So does the long-walk decay prefix.

### §4 — VERIFIED relative to ENDPOINT (2)
* The ENDPOINT notation matches: `N=UB=ℓ^{2L−1}`, `U=ℓ^L`, weights `p,q↔α,β`, and the hypotheses `r∤abcde` and
  `r∤pq`.
* The bound `(20000·X·W²·K)^600 ≤ X^602` holds for large X, so `L≤601`.
* The P bound is `6W^{8L+2}`; the note's `6W^{4+8L}` is a valid upper bound and is `o(X)`. The hypothesis `ℓ≥u⁴` holds
  trivially.
* Q: each exceptional ℓ owns a distinct prime-power `F≤X^602`, so there are at most `X^{.05}` per dyad. For fixed weights
  `N=X^602` gives `exp(O(√log X))`.
* The unconditional fallback "through `X^602`" is correct: §§2–3 never use abc.

### Inherited and not re-verified
* The seven-families → P/Q box reduction on the one-prime line: SE §3.1, M17 Lemmas 1.1, 1.3, 5.1, 5.2, and
  in-cellness `ℓ∤abcde`. I checked only that the note's P/Q menu matches ENDPOINT §1 and z77 R17_F3 §2. It does, and it is a
  superset (all k, all L).
* ENDPOINT §§1–3's proof of (2).
* The external abc Lean check.
* Linnik and quadratic ideal theory (standard).
* The motivating citations to z122 WILD2 §6 and z80 ES_JUGULAR §11.

## 2. Required fixes (by location)

1. **§0 Label, and the §1 "Ordinary realization" last paragraph.** "Label: PROVED" with "§1 elementary … Linnik" reads as
   if §1's simultaneous ET miss were unconditional. Split the label:
   * **PROVED:**
     * the determinant lemma;
     * the realization with `D ≥ (ℓ−3)/4` on every prefix;
     * §2, (2) and the `{1,2}` all-depth P exclusion;
     * the §3 counts.
   * **PROVED rel. integer abc (ENDPOINT (1)):** §4's all-depth sterility, hence "no ET period ≤T hits p" for *arbitrary* T,
     which is the title claim.
   * **Unconditional fallback, to be stated explicitly:** at non-exceptional ℓ (fixed weights: all but
     `exp(O(√log X))` primes per dyad), the all-seven miss holds for every T whose ℓ-part of `lcm(1..T)` is `≤X^602`, i.e.
     roughly `T<ℓ^{601}`.

   The label should read "PROVED (rel. …)", per AGENTS §3.
2. **§0 Result and §4: quantify "almost every" and give the exceptional set as a control.** State "all but `O(X^{0.05})`
   primes in each `(X,2X]`, uniformly over heights" in §0.
   * The exceptional set is **nonempty** for 1/2 at `ℓ≡3 (8)`. The reviewer's scan finds genuine level-1 Q hits with
     `ℓ∤abcde` at `ℓ=11` (4,9,1,1,13), `43` (4,35,3,1,13), `59` (9,41,2,1,25), `139` (25,57,2,1,41) and `211`
     (59,498,1,1,557).
   * At these ℓ, §1's realization cannot be paired with an ET miss.
   * No explicit ℓ is proved non-exceptional at all depths.
3. **§1 (or the §0 Triage line): state the relation to z126 WILD.** z126 already gives `q=2ℓ` as the unique prefix minimiser
   of MIRROR's determinant on arbitrarily long prefixes, with all seven ET searches missing, unconditionally, at value 2.
   CONTRARY's increment is the value `(ℓ−3)/4` (linear in ℓ) at a *rational* point, and it pays for all-depth sterility with
   abc. Say so, so that "compare" is not read as independence.
4. **Scope: an omitted consequence of §2 (`{1,2}`).**
   * The `{1,2}` P exclusion is unconditional and all-depth at every prime `ℓ≥11`.
   * That includes the STATUS §2.5 target primes where 2 is a nonsquare: 19, 29, 37, 43, 53, 59, 61, 67.
   * At 43 and 59, Q already hits at level 1.
   * At **19, 29, 37, 53, 61, 67**, sterility of the point 2 (equivalently 1/2) on the single-r line therefore reduces to
     **Q alone**. The reviewer's scan (EVIDENCE) finds no Q hit for `{1,2}` at levels `k=1,3,5` for 19 and 29, nor at
     `k=1,3` for 37, 53, 61 and 67.
   * The Scope's "It does not settle ℓ=17" should add one sentence: it does not settle these primes either, but it removes
     P there unconditionally.
   * This is a target-relevant reduction for the orchestrator, not a sterility claim.
5. **Notation (minor).** Several symbols are reused across sections:
   * K (the abc constant in §4 vs `D²+ℓmH²` in §2);
   * B, C (★ in §1 vs §2);
   * T (prefix vs scale);
   * D (determinant vs `β−α`);
   * X (`(p+k)/4` vs the dyad).

   Rename at least the §2 K.
6. **§3 wording (minor).** "Both coordinates in the original unweighted variables are ≤2u^n" means the *current* rational a,b
   in unweighted form. Say "current a,b".

## 3. Labels, scope and falsifiers
* The F1–F4 screens are adequate: no odd-square, numerator-8, composite or restricted-prime assertion.
* The Scope's "soluble primes, method CX, prefix not global minimum, designated points not cylinders" is accurate.
* §1's ★ makes every constructed p soluble, so nothing here bears on ES failures.
* There is no CLAIMED proof or disproof of ES or of any relaxation.

## 4. Coverage pin
**Paper.** All of §§1–4, including every displayed identity and inequality and the exponent arithmetic.

**Computation.** C and exact-Fraction Python, one process, under 1 GB, each run under 45 s, scratch in `mktemp -d`:
* P enumeration as in §1 above;
* Q enumeration up to `F≤20000`, all F, weights ≤5;
* targeted single-F Q checks at `19^{3,5}`, `29^{3,5}`, `37³`, `53³`, `61³`, `67³`;
* the determinant scan.

`19^7` timed out (not run). **Not checked:** the inherited items listed in §1 above; P at depth `K≥7` beyond `ℓ=11,13`; and
any ℓ large enough for §4's onset (none exists in reach).
