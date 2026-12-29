# Cross-lab hostile review C: z126 MIX §§3–10 after the repairs (`notes/z126/MIX.md` at `8402ebb45`)

Reviewer: Claude Opus (side agent z126-rmixc). Author: Astra. I read the note with `git show 8402ebb45:notes/z126/MIX.md`
and the diffs `3e886e40e..1f11db4f0` (A-F1/B-G1 repair) and `1f11db4f0..8402ebb45` (B-G2 repair). The diff
`c284767f2..8402ebb45` touches only the note: there are no scripts or data. I also read reviews A (`b83f83e56`) and B
(`65b33c8c4`) for context. My scratch was `mktemp -d /tmp/mixrevc.XXXXXX`, with `uv` + sympy, `ulimit -v 2 GB`, one
process per script, each run under 90 s. The scripts are not committed; the replays are described in §3.

**Verdict: ACCEPT-WITH-FIXES. The HOLD on assertions 3 and 5 can be lifted.** Both repairs are correct. The dependency
chain for assertions 3 and 5 closes with no remaining gap that I could find. The required fixes are wording, labels and
one small nit in §6. None of them is a proof gap. There is no CLAIMED proof or disproof of ES. Triage BARRIER-SCOPED /
METHOD-CX with STATUS delta none is right.

## 1. Coverage

**Line by line by hand (✓ means correct as written):**
* **§4 (assertion 1).**
  * `χ(s)=(−k/s)=(s/k)=−(r/k)`, and `(r/k)=+1`, including the case s≡3 (4). ✓
  * `B(p)=r`. ✓
  * The forcing `s_i|H` by `χ(H)=−1`, the endpoints ≡k,c mod 4s, the uniqueness of the split, `(α,β)=(r,s)`. ✓
  * Every other lift raises H by at least sk. ✓
* **§5 (sampled).**
  * The large-label lemma for (12). ✓
  * Both bullets at `k+4hs` and `c+4hs`: `h=r` is forced, `N|(k+1)²⇒N|(h−r)²`, and the h=0 exclusion is needed. ✓
  * Mixed edges at k,c: `E≡r^i` ⇒ `E=1, i=0`, the `F|(n−1)²` step and `4∤S`. The symbol forcing gives a=b=1. ✓
  * Not checked: the static-mix completion paragraph, and the product-measure union bound beyond the counts.
* **§6.**
  * The square-label endpoint argument. ✓
  * `(fd−p)q=p²+pd+f+1` and `e=O_H(1)`. ✓
  * The three slot tests at q: (13), and the quadratic/constant comparison (`j²=1` for S; `1−4De²=j²` for Y). ✓
  * The nit N1 below.
* **§7 (now with written error terms).**
  * The identity `∏(1−n/(l−1)) = V/∏(1−1/l)`, which gives (14) with the factor η. ✓
  * The Cauchy–Schwarz plus Bombieri–Vinogradov bookkeeping. With `E(q)≪P log P/q`, the divisor moment is
    `log^{O_n(1)}`. ✓
  * The band upper sieve has relative cost ≍b, with sieve ratio `1/(3θ)`. ✓
  * (15): the shortfall in sieve range costs `(log z/log z′)^{n+1}=O_{n,η,δ}(1)`. ✓
  * (16): grouping by exponent leaves `|u|≤2` with `A>1` and `AB≤P^{2/3}`. ✓ (For `|u|=2` the class count is
    `2^{ω(j)+1}`, which changes only the constant.)
  * The central discard costs O(δ/η) of the main term, which is consistent with `O_{n,η}(δ)`. The extra XY contact has
    `≤P^{1−2δ}`. ✓
  * The order of constants is n(J,L) → θ → b → η → δ → (r for assertion 4) → B_* → K → U → T₀, M → P. ✓
* **§8.**
  * The static bullet up to `v=N, v′=B`. ✓
  * The corrected (18). ✓
  * The (19) exceptional count `P^{2/3+o(1)}` for **fixed** (A,B,N), and the norm/spacing count. ✓
* **§9.** Everything below, with the details in §2:
  * (20), both table rows, (21) and `p∤l`;
  * (22) and its cost; (23);
  * §9.1 (all regimes, both rows), §9.2 (row one: all five cases and the four relations (24); row two: all six table
    entries and the zero exclusions);
  * §9.3 (II and I, both ranges), §9.4 (all branches, including the G2 repair).
* **§10.** (25), `f≡j (4d)`, `e≫l/v`, `Σ1/e≪(v+log P)/l`, `w≡4uvd`, `c′≪v`, `w≫l/v`, and the final
  `P^{1−η/4+o(1)}`. ✓

**Not checked:**
* §§1–2, by assignment.
* The first auxiliary bullet of §4 (the avoidance of the `s_j` across indices).
* The full measure-theoretic union bound of §5.
* The fundamental lemma and B–V themselves; their use is standard.

## 2. The dependency chain for assertions 3 and 5

Assertion 3 is assertion 5 applied to the four cofactors (7). Each of these is `3R`, `2T′`, `2R′` or `3T` with a
z-rough tail, so it contains a private prime (§7, many private primes). Its same-side least launch is j itself, which
misses by assertion 2. Assertion 5 at the opposite launch l requires all three slots at l, and the coverage is complete:

| row | `S_l` | m-side | other side |
|---|---|---|---|
| one (`m\|X_j`, `Y_l=mZ`) | §9.1 | §9.2 row one (Y) | §9.3 (X, II and I) |
| two (`m\|Y_j`, `X_l=mh`) | §9.1 | §9.2 row two (X, II and I) | §9.4 (Y) |

The inputs, all verified:
* (20), the table and `p∤l`.
* **(21)**, `u∤mn²`. This follows from assertion 2 at j, i.e. from §5 together with §7's partial-tail bound (16), via
  `d=p²um` on X and `d=um` on Y. A corollary: u=1 never occurs.
* **(22)**, imposed mod j in §5.
* **(23)**, by the width-2δ discard.
* The bounded-n fact `n<z ⇒ n | m₀S_j`. This holds because the tails are z-rough, every prime of M is excluded from R
  and T, and D is exactly 3 or 2 at k or c (§4).
* §8 (19) with fixed coefficients. This is used only for bounded n, whose list is finite once s is fixed.

**Repair 1 (A-F1/B-G1), §9.1 row one. Correct.**
* *Bounded n.* In the identity regime, `B|N(l+1)` times A gives `B|N(Bp+N+A)`, so `u|N(N+A)`. Since `N≡n (u)` and
  `A=jn`, this gives `u|n²(j+1)`. The congruence `up≡−n (j)` is necessary, from `4mn=p+j` and `4um=jl−1`. The p-class
  `−n/u mod j` is therefore one of the classes excluded by the second test of (22). The exclusion lives **mod j**, so
  B's concern about pinned primes of N (the r=7 coincidence, the 2-adic issue and the primes ≤B_*) does not arise. p
  mod k is free apart from being a unit square. At c, the B_*-rough part `c₀≫c` absorbs the exclusions.
* *Cost.* Per n there are at most τ(n²(j+1)) values of u. The total is `j^{o(1)}` classes, as the note says.
* *Growing n.* `N|u(4um+j+1)` puts m in at most `gcd(N,4u²)` classes mod N≍n. Summing `O(P/n²+1)` over
  `z≤n≪P^{.01}` gives `P/z+P^{.01}`. ✓
* *v=0 and v′=0.* Here `4u|N` forces `u|n`, which (21) forbids, and `4N|u` is impossible. ✓
* B's toy instance `k=83, s=10093, p=71534379649, u=7, l=597743` satisfies `up≡−s (83)` and `7|s²·84`, so the repaired
  (22) excludes it.

**Repair 2 (B-G2), §9.4 large d. Correct.**
* `4da(uve−na)=R(v)` follows from (19) with `A=n, B=u, N=h`.
* Reducing `ue²R(v)` using `uev≡na (w)` gives `w|Q=n(na²−hea+ue²)`.
* `Q=0` would make `e/a` a root, so `R(v)=(v−e/a)w/e`, and then `p=−e/a`, which is impossible.
* `4dae≤2p+2/l` follows from `a≤b`. So for `d>P^{.5+δ/4}` and `n≪P^{.5−δ/2}`, enumerating (n,a,e) costs
  `P^{1−3δ/4+o(1)}`. Then w (`P^{o(1)}` choices) determines v, d and p. No uniformity in (17) is used.
* The remaining-d branch costs `P^{1−δ/4+γ}`, times `O(log P)` for the ideal/unit count. The negative-W and W=0 cases
  hold, and `γ≤δ/8` keeps the saving.

**The §9.3 equality case.** It uses an exact equality, not (18). `N(4da²+1)=(jn+u)l` and `(N,l)=1` (since
`(N,l)|up` and `(u,l)=1`) give `N|jn+u`, hence `N|u(j²−1)` and `N|n²(j²−1)`. This is excluded by the first test of
(22). ✓

The other §9 cases all hold. Notes on them:
* §9.2 row one has four cases: `c′≥z`; then `b<z`; then `b≥z` with `e≥P^γ`; then `d≥P^γ`. When none applies,
  `n≪P^{3γ}<z`, and the quadratic factors as `(v−j)(uv−n)`.
* In the `t=R` sub-case of §9.2 row one, f serves only to recover T. The bound `dR≪P/M₁` follows from `|f|≥1`.
* In §9.3 I, both ranges of (23) save a power: the cost is `P/M₁+PM₁/W` and `P²/(WM₁)`, with `W≫P^{.5−γ/2}`.
* In §9.4, the large-e branch and the small-m branch (`P/M₁+P^{2γ}M₁²`) hold. On the exceptional root,
  `n(v−j)=uv(jv−1)` with `n>uj²`, and at c one gets `4ru=t`.

## 3. Replays

The scratch scripts used primes `p≡1 (8)` and small labels j. The construction pins are not imposed except where
stated.

1. **chk1**, the row-one static test: `p∈[10⁴,3·10⁵]`, 12 values of j, `n≤40`, three lifts each, 1,107,864 launches.
   * There were 19,761 `pS_l` hits, 3,199 of them of identity form (`v=N, v′=B`).
   * In all 3,199, `u|n²(j+1)` and `up≡−n (j)`, and the exact criterion `4u|N(l+1), 4N|u(l+1)` holds. **Zero
     exceptions.**
   * The old (18) `N|B(A+B)` fails in 3,149 of them, which confirms A and B.
2. **chk2**, the row-two Y slot: `p∈[10⁴,10⁵]`, 264,144 launches, 29,880 Y-slot hits (579 of them on the exceptional
   root).
   * Zero failures of `4dae=p+v`, `4daw=R(v)`, `Q≠0`, `w|Q` and `4dae≤2p+2`.
   * Zero failures of the congruence `m|4j²da(el−a)+1−j²`.
3. **chk3/3b**, the exceptional root, (24) and §10.
   * All 246 root hits satisfy `n(v−j)=uv(jv−1)`, `v>j`, `v−j|uj(j²−1)` and `n>uj²`.
   * On 2,411 row-one `Y_l` hits, with (21) imposed, the four relations (24) and both equality exclusions hold.
     Without (21) the equality exclusions fail, mostly at u=1, which shows that (21) is genuinely needed.
   * On 367,998 switches, `lf≡1 (4t)` and `f≡j (4d)` hold.
4. **chk4**, §9.2 row two and §9.3, with (21) imposed.
   * There were 655 II and 585 I hits on `X_l=mh`. All six table expressions are nonzero and divisible by l.
   * On 421 §9.3-II hits, the p identity holds and the mod-m expression is nonzero.
   * On 1,001 §9.3-I hits, all relations hold except 3 equality cases `ub=aN`. All 3 (p=13033, j=23) satisfy
     `N|u(j²−1)`, `N|n²(j²−1)` and `up≡−n (j)`, i.e. they lie exactly in the class that the first test of (22)
     excludes.

## 4. Required fixes (by location)

* **R1, §0 Label/Review.**
  * Replace "Rechecks owed on these repairs" with a pointer to this review: repairs verified, HOLD lifted.
  * Suggested label for the Theorem: "PROVED rel. fixed-AP PNT, B–V, fundamental lemma/upper-bound sieve, Mertens,
    divisor bound, quadratic ideals/units. Cross-lab reviews A, B, C. §5 union-bound measure and the sieve constants
    are at standard-citation level."
  * State that review B's "§7 at plausibility level" is superseded by the written error terms, which C checked.
* **R2, §6, nit N1.** "`e/(4H)=1+1/f=f+1`, impossible" is false as stated, since f=1 solves it. Add "since f≡3 (4)",
  or use the linear coefficient: f=1 forces `k+c=kc−1`.
* **R3, §8.** Say that the first half of the corrected (18), `N|B(A+Bp)`, is **not used** downstream. §9 uses only
  `N|B(l+1)` (the growing-n count) and `B|N(A+N)` (bounded n). This guards against reuse as a fixed-class pin.
* **R4, §9 (22).** Phrase it as an explicit exclusion list: "exclude `p≡−n/u (mod j)` for each `n|m₀S_j` and
  `u<Lj`, `(u,j)=1`, with `n+ju|n²(j²−1)` or `u|n²(j+1)`". Note that u=1 is already excluded by (21).

**Recommended (optional):**
* In (16), write `2^{ω(j)+1}` for `|u|=2`.
* In §9.1 row two, keep the remark that `4h|u` makes n bounded.

## 5. Label, scope, triage

* **Scope:** correct. This is a selection-rule obstruction over WILD edges at constructed hard primes, with a separate
  ★ at each p. It is not an ES claim, and assertion 6 is honestly limited to the raw multiplier.
* **Triage:** BARRIER-SCOPED / METHOD-CX is right; STATUS delta none.
* **Falsifier screens F1–F4:** they read correctly. The construction is explicitly a method counterexample.
