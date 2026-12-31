# REVIEW — z135 MESHES (Opus B, hostile cross-lab)

Reviewed: `notes/z135/MESHES.md` at `64ecc5467` (diff `f5a0ead89..64ecc5467`, note only; that range has no scripts or data).
Reviewer: Claude Opus (Opus B). Remit: all of B (§§4–6), plus a second check of A (§§0–3) at the interfaces: the largest
smooth-period claim, the context against BYPASS, the gate, and the main loopholes. Opus A has the full §§0–3 audit.

**Verdict: ACCEPT-WITH-FIXES** for B (§§4–6) and for the A interfaces I checked. I found no mathematical error in §§4–6.
The fixes concern scope wording, the gate, and one input range that is not stated. **No CLAIMED proof or disproof of ES**,
and nothing in the note claims one.

**Triage.** B: BARRIER-SCOPED. Merge it as a single line with the B4 / FRONTIER §4 item 17 root cause ("transparent part
plus one opaque block"), stating that it is new. A: I do **not** support a separate STATUS row. At most a ≤1-line clause in
the existing §1D seven-chart row, after Opus A's review, marked "cross-review owed" until then. See G1–G2.

## 1. Coverage

**Checked by hand, line by line.**
* §4: the statement of Theorem B, facts 1–3, the parameter feasibility, and the reduction from (7) to VEER §6.
* §5: every table row against the z78 §6 chart table, and the F<H / H≤F<Z split. The probe envelope sum, including the
  pin factor r.
* S face.
* §6: identity (8) and its inequalities, the gcd normalisation, and the three-case split. The switch to the small arm,
  the root count for (9), the Rankin/Euler bound (10), and the final box count.
* The A interfaces that B consumes:
  * the §2 step-5 probe slot and the §3 (5) deletion/majorant mechanism, at the level of what is claimed;
  * the definition of `P_ET`, and the reason (1) follows from small conditions, probes and large periods;
  * the (6) large-period count, the Comparison paragraph, and the STATUS delta.

**Interface-only (statements read, not re-audited).** SCARCITY §§1–2 (the function w(x) and its second moment from z80
EXTREME §1) and LONGSHOT_PIGEONHOLE Thm 2.2, for comparison. I read the z78 §6 table and §6.2 moments; I did not re-derive
the moments. Read only as far as the interface: VEER §§1,6 and BYPASS §0/§§6–8.

**Not checked.**
* §2 fibre estimates (items 1–5) in detail, and the BYPASS §6 local lemma / ordered-square majorant constants.
* The z79 clean-scale transfer: the coefficient ℓ^∞ → prime-count step with very many probes. I flag it as the main A-side
  input I did not verify; Opus A has it.
* The ★ / J / A_min deductions in §2, BLIND/STEER/FREE, and priority or literature.
* No asymptotic-scale numerics are possible.

## 2. Replays

All replays ran in a mktemp scratch directory under `uv`, with `ulimit -v 1e6` and one process, each under 2 minutes. The
scripts are summarised in the appendix and are not committed.

* **R1, X face.** Every prime `p≡1 (8)` with `p<1400`, every `R≡3 (4)` with `R<p`, every `F|N` (not only smooth F),
  every `u,v` with `uv|F`, and every `j,h∈{−1,0,1}`. There are **23,782** hits of (7). After the §5 normalisation, each
  hit falls in its stated row with the stated R-divisibility and satisfies the z78 chart condition at the stated period,
  including the coprimality requirements:

  | row | II1 | I1 | I2 | II3 | I3 |
  |---|---|---|---|---|---|
  | hits | 2,008 | 3,706 | 6,920 | 6,420 | 4,728 |

  In every hit `m≤4FR` and `B(w)|pN`.
* **R2.** For p<700 there are 8,404 X hits. The VEER §6 X output rule gives an ES triple in every case, with direct
  denominator **exactly N**. This is the premise of fact 2 ("a hit … completes it" with x=N).
* **R3, Y face.** 40 primes, `R<120`, **10,332** hits. All of the following hold:
  * `4abd=pR+1`, `a+b=cR`, (8) and `k≡3 (4)`;
  * `p/4<x≤p/2+1/(2R)`, and `acd,bcd,pabd` solves 4/p;
  * I1 holds at both arms, and I4 holds at `4ab`;
  * `b≤pa`, `c≤2b`, the identity `kb=4cda²−ka+c`, and `(cd,k)=1`.
* **R4, S face.** 674 hits. Each has `R=4Auv−1` and `R|p+4Au²`, which is II2 at period R.
* **R5, root count (9).** 1,745 random admissible `(k,q,c,d)`. The exact root count modulo kq is always
  `≤2^{ω(kq)}√gcd(q,Δ)`, and the maximum ratio is 1.0, so the bound is attained.

These replays check algebra and bookkeeping only. They do not test the asymptotic counts.

## 3. B, line by line (§§4–6)

**(7) and its interpretation.** For every `(j,h)`, every ratio in (7) has `B(w)|pN` on X and `B(w)|N` on Y (R1). So a hit
of (7) is a VEER §6 payment with b=1. The converse is also correct: at `R≤y`, with F the whole y-smooth part, any payment
whose rough part carries a single digit is of the form (7). That gives the "two rough occurrences with different digits"
corollary.

**Fact 1** (Y-smooth ET periods up to `XZ^5`). The per-atom cost is `≤1+X/m ≪ Z^5X/m`. Rankin at W=X gives
`exp(−L^{1−a})`, and after Cauchy the saving is `exp(−L^{1−a}/2)`. Since `1−a>.8`, this absorbs `Z^5=exp(5L^{.8})`. The
argument is correct, but one input range is not stated (**F5**).

**Fact 2.** S is the set of `x≤2X` with a Y-smooth divisor ≥Z. Rankin gives `|S|≪XL^{O(1)}exp(−L^{.8−a})`. Cauchy with
SCARCITY's `Σw²≪XL^B` gives at most `XL^{O(1)}exp(−L^{.8−a}/2)` primes. This is negligible since `.8−a>.6>s₁`. SCARCITY
§§1–2 is stated for all positive triples of both types, x≤Cp, p∤x, so the use is in scope. R2 confirms that on X every
hit has denominator N. Correct.

**§5 table.** All five derivations were checked by hand and in R1:
* (1,0): `R|Du+v` follows from `4N≡p mod R`;
* (1,1): the I3 square-root condition must be split into reduced classes, which the note does;
* inversion covers the remaining four `(h,j)`.

The case split is also correct:
* **F<H.** All periods are `≤4yF^{B+1}<f`, so the small conditions already exclude them.
* **H≤F<Z** (F<Z by fact 2). The probes sit at `m=4FR≤M`, because `(B+1)·.8<ρ` once ρ is chosen above .8. Their total
  envelope is `≪L^{O(1)}exp(−L^{(a−κ)/2}/2)=o(1)`:
  * Rankin applies to the F factor because `log H/log Y′=L^{(a−κ)/2}/2`;
  * the R factor costs polylogarithmically;
  * the pin factor r is absorbed, since `m=rn`, `τ(m)≤4τ(n)` and F is coprime to the pins.
* **Multiplicity** is `≤τ(m)^{O(1)}`. The quadratic in row (1,1) has ≤2 roots at each odd prime power, because the root is
  a unit square.
* **y-smooth R.** The periods are `≤4FR≤8XZ` and Y-smooth, so fact 1 covers them.
* **S face.** It is II2 at period R (R4), and fact 1 covers it.

**§6.** All identities hold (R3), and the gcd normalisation keeps the "two smooth" property.
* **(a,d) smooth.** The I1 period is `4ad<4Z²`, and fact 1 covers it.
* **(a,b) smooth.** The I4 period is `4ab≤8XZ²`, and fact 1 covers it. The note correctly uses only `a<Z`: b does not
  divide x.
* **(b,d) smooth.** If `4bd>XZ^5`, then
  * `R≥b/c≥abd/(2X)≫aZ^5`, so `k≪a/Z^4` and `kq≤A`;
  * the root count in (9) holds, including the unique simple root at `l|2d`;
  * `(c,q)=1` and `(cd,k)=1`, the latter because p is prime and cd<p.
* **(10).** Rankin gives `L^{.8}/(2L^κ)`. Off Δ the Euler factors are `1+O(1/l)`. On Δ there are O(L) primes, contributing
  `exp(O(√L))`. This needs `.8−κ>1/2` and `.8−κ>3κ+ε`, so **κ<1/5 is exactly where the scheme's constraints bind**.
* **"Any R" on Y.** This is genuinely unbounded, and the §6 proof never uses an upper bound on R. Correct.

**Parameter feasibility.** I checked κ=0.19 with a=.192, c=.194, d=.196, ρ=.85: s₁=.582, ρ−a=.658, .8−a=.608, 1−a=.808,
.8−κ=.61. Every strict margin holds. The 1/5 ceiling comes from the scheme, with Z=exp(L^ζ), ζ=.8:
* fact 1 needs ζ<1−a;
* fact 2 and (10) need ζ−a>3κ;
* together these force κ<1/5 as a→κ.

The note does not claim 1/5 is sharp. It should say that it is an artefact of the scheme (**F7**).

## 4. A at the interfaces

* **Largest smooth-period claim.**
  * **Logic of (1).** `P_ET=f` needs two things: the II2 test at the prime f succeeds, and no unit hit with `m≤p`,
    `P⁺(m)<f` survives. The three ranges cover the second: small (m≤T, which includes every m<f because T>f), probes
    (T<m≤M), and large ((6): M<m≤C′X, which needs ρ−a>s₁).
  * **Extension.** Fact 1 extends the large range to XZ^5, consistent with "any fixed multiple of p".
  * **Probes.** The probes and the (5) deletion are linear in the probes, so there is no log(#probes) loss. That is the
    property B relies on when it adds `exp(L^{O(.8)})` extra probes. The mean bound `E[1_C V_C]≤1.01δx_C` uses
    independence on free primes only, which is correct.
  * **Not verified by me:** that the z79 transfer stays valid with only an ℓ^∞ bound on the coefficients when the number
    of distinct probe moduli is this large. The note claims each conductor is ≤U, which is the relevant point. This is
    Opus A's remit; I flag it.
* **Context against BYPASS.** The Comparison paragraph is accurate:
  * the exponents are the same, and the sign range is shorter (`(log p)^s` against `c log p`);
  * the only new item is the `P_ET=f` exclusion, which is an honest characterisation.

  The point I would add: given the BYPASS machinery the new exclusion is cheap. The Haar mass of smooth periods in (T,p]
  is `exp(−L^{c−a})` (Rankin). The only real work is making the exclusion relative to δ, via the §3 deletion and the probe
  range up to M. Related prior in-repo results on the rarity of smooth actual periods or divisors, which the note does not
  cite:
  * z81 GEOM_COMB §7 (smooth gaps);
  * SCARCITY §2 (planted alphabets).

  They should be cited (**F4**).
* **The 1/4 method ceiling.** The remark that excluding all `P⁺(m)≤T` includes II2 through T is correct, and it is
  correctly labelled a method ceiling.

## 5. Gate and loopholes

* **G1 (A, STATUS).**
  * Under AGENTS §3, A is not an improvement of a listed record, and P_ET is a new invariant defined in this note.
  * STATUS test: a number theorist reading only STATUS would miss nothing important without it.
  * The proposed 3-line delta would also push the §1D seven-chart item (5 lines now) past the 6-line cap.
  * **Fix:** replace it with at most one clause in the existing BYPASS joint row. For example: "…even with every
    seven-chart hit `m≤p` divisible by a prime `≥f` (z135 MESHES §§0–3, signs only through `(log p)^{max(3κ,2λ)}`)".
    Mark it cross-review owed. Alternatively, put it in WAVES and FRONTIER only.
* **G2 (B, FRONTIER).**
  * **Root cause.** The root cause is FRONTIER §4 item 17 / B4: "factors below the modulus plus one opaque cofactor"
    (LONGSHOT_PIGEONHOLE Thm 2.2).
  * **Relation to Thm 2.2.** B and Thm 2.2 cannot be compared directly:
    * B is stronger in that it excludes a **single hit**, not a coset cover. On Y it covers every R, which a coset
      result does not.
    * B is weaker in that it holds only on a thin selected set (`X exp(−L^{3κ+ε})`) and only for **y-smooth** letters.
      Thm 2.2 holds on positive density with all primes below R.
    * For `R>y`, the primes in `(y,R)` are transparent in the B4 sense but are not tags in B.
  * **Fix:** merge B into that line or its FRONTIER §6 companion, and state this comparison in the note's Comparison or
    Exit paragraph.
* **Loopholes (honestly scoped in the note, but worth stating plainly).**
  * **Split cofactor.** The y-rough part of N typically has about `(1−κ)log L` prime factors, so the generic payment
    splits it. B says nothing there unless F≥Z on X.
  * **Remote shifts.** On X, a non-smooth `R>yF^B` with `j+h≠0` can pay. The note's `R|p+1` example is correct: it is
    the classical `x=(p+R)/4`, `t=(p+1)/R` identity.
  * **Large tags.** B does not cover tags with prime factors above y, such as one forced prime of size `p^{.01}`.
  * **No prescribed-p content.** B has no content at any prescribed p. The note says so in "Gap at prescribed p".

## 6. Required fixes (by location)

* **F1** (§0 "Exit tested": "B obstructs even **one** targeted hit after adapting F and R"). This overstates B. Add "with
  F y-smooth, the remaining cofactor as one block, and on X with `R≤yF^B` or R y-smooth (any R on Y), at the selected
  primes only". Forcing a prime tag above y is not covered.
* **F2** (§0 Result B). It lists only Y and X with `R≤yF^B`. Add the other exclusions the theorem proves:
  * X at y-smooth R;
  * X with `j+h=0` at every R;
  * S at y-smooth R;
  * the any-split X exclusion for `F≥exp((log p)^{.8})`.

  Also, "Result A: At the same soluble primes…" has no antecedent. Write "At selected soluble primes".
* **F3** (§0 STATUS delta and Triage). Apply G1. For B, apply G2 by adding "merge with B4 / FRONTIER §4 item 17
  (LONGSHOT_PIGEONHOLE Thm 2.2)" to the Triage line.
* **F4** (§1 Comparison). Cite z81 GEOM_COMB §7 and SCARCITY §2 as prior rarity results for smooth periods or divisors.
  Say explicitly that the new ingredient is the relative-to-δ deletion and the probes up to M, not the smooth-number count.
* **F5** (§4 fact 1, also §3 (6)). The ET second harmonic moment is cited from z78 §6.2, where it is stated for `m≤T`.
  Fact 1 uses it for `m≤XZ^5` (and (6) for `m≤C′X`). State that the z78 high-moment bounds hold uniformly for m up to a
  fixed power of X. The proofs there (divisor moments, ET Thm 7.1, Landreau blocks) look range-free to me. Without this
  sentence, the input is unstated.
* **F6** (§6, proof of (10)). For primes l below about `4e²`, the bound `l^{θ−1/2}≤e/√l` is not below 1. The Euler factor
  there is still `O(1)` because θ→0, but the text should say so: "finitely many small l contribute a bounded factor".
* **F7** (§4). Add one sentence: κ<1/5 comes from the scheme (ζ<1−a and ζ−a>3κ with Z=exp(L^ζ)), not from the arithmetic.
* **F8** (form, §§2–6). Several letters are overloaded:
  * Y is both a smoothness bound and a face;
  * Z is both `exp(L^{.8})` and the VEER budget;
  * D is both a minorant level (§3) and a cofactor (§§4–6);
  * B is both an exponent and the ratio cost `B(w)`;
  * f, a, c, d are both endpoint or exponent names and ET variables.

  The note acknowledges some of these. Rename at least the smoothness bounds in §§4–6, for example to `Y_f` and `Z_0`.

None of F1–F8 changes a proof. F1–F3 change what may be quoted from the note.

## Appendix: replay script summary (scratch only, not committed)

R1/R2 enumerate `(p,R,F,u,v,j,h)` with exact `Fraction` arithmetic. For each hit they normalise, then assert:
* the row's R-divisibility;
* the z78 chart condition (II1, I1, I2, II3, I3, with gcd conditions);
* `m≤4FR` and `B(w)|pN`;
* the VEER §6 X triple sums to 4/p, with `tr[0]=N`.

R3 asserts every identity and inequality of §6 (8) and the case analysis for each Y hit. R4 asserts the S-face II2 mapping.
R5 counts roots of `4cda²−ka+c` modulo kq by brute force against `2^{ω(kq)}√gcd(q,k²−16dc²)`.
