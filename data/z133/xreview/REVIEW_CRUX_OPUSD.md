# Hostile review: `notes/z133/CRUX.md` §§0, 6–7 at 7a0882802 (Opus, cross-lab; author Astra)

Target: `git show 7a0882802:notes/z133/CRUX.md`, diff `5260b7709..7a0882802`. The diff touches only the note: no
scripts and no data. The new material is the second §0 block, the STATUS delta, §6 (signed: no three-vertex stars,
at most two per inverse label) and §7 (sharing proportion statistics). §§1–5 were reviewed earlier at 52017bc0f
(`REVIEW_CRUX_OPUS.md`, `REVIEW_CRUX_OPUSB.md`); I did not re-review them, except where §7 uses them.

## Verdict

**ACCEPT-WITH-FIXES (mathematics). REJECT the RECORD triage; propose NULL, with STATUS delta none.**
There is no CLAIMED proof, nothing implies ES at any prescribed prime, and I found no major flaw. Every step of §6 and
§7 checks out by hand. The required fixes are about triage, form, attribution and stated inputs.

## 1. §6 (signed Type II), checked by hand line by line

* `0<x≤p/2`: `x=p/(4−1/A−1/B)` with `|1/A+1/B|≤2`, so in fact `x∈[p/6,p/2)`. ✓
* (1)–(2) for signed values: `(x,k)=(x,p)=1`, `kAB=x(A+B)`, so `F=AB/x=(A+B)/k∈ℤ`, `E=Ak−x=nx−pA=A²/F`,
  `nk=p+4E`, `nm=1+4pF`. I re-derived each identity. `p∤n`: if `p|n` then `p∤A`, and the valuations of
  `n/(pA)=1/x+1/(pB)` contradict. The signed Type I p-slot has `p|4A−1` by the same valuation argument. Signed
  "Type III" (`4=1/A+1/B+1/C`) is impossible, and some denominator is always divisible by p. ✓
* At least one slot is centered: `k≡3 (4)`, so `4x≤p−1` or `4x≥p+3`, and the gaps are `4/(p−1)` and `12/(p+3)`,
  both `>4/(p+1)`. ✓
* At most one noncentered partner: `pF=nB−A`, and `|F|>|A|` reduces to `(p+1)(2|A|−1)/2>0`. So `|E|<|A|`, and since
  `E` lies in an interval of `2|A|−1<|n|` integers, `E` is fixed mod `n`. ✓
* Two shared slots: `|f|<C` follows because `|E−e|<2C<|n|`. The identities `M|16ef−1`, `Q=(C²−ef)/M>0`,
  `ef=(4d−σ)Q+d²` (expanded), `e,f|Q` and `Q<C/2` (from `2C²−2C+1<C(4C−1)`) all hold. For `d≥1`, `|f|≥4d−1>2d`. For
  `d<0`, `|f|>2h−1`, hence `Q≥|f|≥2h`, hence `|f|≥3.5h−1>2h`. So `C/f` lies within `<1/2` of `4ℤ`, and by symmetry so
  does `B/F`, with the same `F=(A+B)/k`. Then `k` would lie within `<1` of `4ℤ`, which contradicts `k≡3 (4)`. ✓
* The self-pair `A=B=−(p−1)/2`, `x=(p−1)/4` (it exists at every p, e.g. `(4,−8,−8)` at 17) is handled correctly: its
  `|F|=p−1>C` forces `E=e`, so the "other" triple is the same triple. The note's "including a possible self-pair"
  covers it, but tersely.
* Label bound: there are at most two centered values per label, and the "joining triple" case analysis is correct. ✓
* The p=17 example `(4,−20,−5)`, `(4,−3,12)` with label `{4,13}` is correct.
* **Priority.** The step "at most one noncentered partner" is the centered-representative argument of
  SIGNED_REFACTOR §5 (its fibre ≤2 bound), in other coordinates. The new parts are the absence of stars and the bound
  per **label**, which is stronger than the bound per fibre. Cite SIGNED_REFACTOR §5 at that step (fix F3).

**Replay (CERTIFIED finite, Python exact):** I enumerated all signed Type II triples via `(kA−x)(kB−x)=x²` over signed
divisors, asserting each identity with `Fraction`. Range: every prime `p≡1 (4)` below 4000 (269 primes), plus
`5900<p<6200`. Results: 0 triples without a private p-slot, maximum fibre 2, maximum label class 2.

## 2. §7 (sharing statistics), checked by hand line by line

* **Definition.** By §2 (components are points or edges, and A≠B), `2J` is exactly the number of sharing triples,
  so `U≤1`. ✓
* **Upper mean.** By §§3–4, `J` = #unordered (10) hits + `N`. Here R is the **ordered** count of FRONTIER §2.1 (R is
  even), and `4a`, `k` have opposite parity, so the number of hits is `≤R/2`. `E N≪1` on `(P,2P]` follows from §4 by
  nonnegativity. Direct proof of `E R≪L²`:
  * t largest: Brun–Titchmarsh modulo `4uv≪P^{2/3}`, plus `Σ1/φ(uv)≤(Σ1/φ)²`.
  * v or u largest: the modulus is `4ut−1`. The bound `Σ_{box} j/φ(j)=O(UW)` via `Σ_{d|j}μ²/φ(d)` with
    `O(1+W/d)` per d is correct. There are `O(L²)` boxes. ✓
* **Lower count.** `n=16ab−1≡−1 (840)` is a unit, and `n≤16P^{0.11}`. The value `k=(p+4a)/n` is automatically
  positive. Distinct rows that hit at one p give distinct slots, by the elementary reason
  `p≡−4a≡−4a′ (n)` ⇒ `a=a′`. So `W≤J`. ✓ `μ=Σ1/(16ab−1)≍(1/840)(L/200)²`. ✓
* **(14).** `φ(lcm)=φ(n_i)φ(n_j)/φ(d)`, and compatibility means `a_i≡a_j (d)`. ✓
* **Conditional-mean identity.** I re-derived the conditional law `φ(h)1[p≡−4a (h)]/n` (CRT fibres are uniform). The
  pair product reproduces (14) with `d` replaced by `(d,M)`. ✓
* **Constancy in p mod M.** The action `(α,β)↦(tα,t⁻¹β)` preserves h, and the harmonic mass is uniform mod M because
  `(840,M)=1`. Hence `E[cond²]=(1+o(1))μ²`. ✓
* **Exactness at `d≤Y`.** Every d is coprime to 210. ✓
* **Upper bound.** Modified total plus the original terms at `d>Y` is a valid upper bound, since all terms are
  nonnegative. ✓
* **Large d.**
  * For `i≠j`, `b_i≡b_j (d)` follows, so `d≤H^{1.1}`.
  * There are at most d residue pairs; the count is `dΠ(Z/d)`, so each term is `O(1/d²)` per box.
  * The tail `H<d≤H^{1.1}` costs `H^{0.4}/d²→H^{−0.6}`.
  * There are `O(L⁴)` boxes, so the total is `O(L⁴/Y)+o(L⁴)`.
  * Letting `P→∞` and then `Y→∞` gives `Var=o(μ²)`. ✓
* **Prime transfer.**
  * Moduli: `840z`, `z≤P^{0.24}`, inside the BV range.
  * Multiplicities: `m_z` is correct (rows with `n=d` number at most `τ(d+1)`).
  * Error: by Cauchy, `Σm_zE≤(PΣm_z²/z)^{1/2}(P L^{−A})^{1/2}`.
  * Divisor moment: `m_z²≤τ(z)Σ_{d|z}τ(d+1)²` (the note's weaker bound is also true). Submultiplicativity plus
    Cauchy give `L^C`.
  * Main term: `φ(840z)=φ(840)φ(z)`. ✓
* **Conclusion.**
  * Elsholtz–Tao Thm 1.1 states `Σ_{p≤N}f_II(p)≪N log²N`. I checked this in
    `sources/lit2026/audit-elsholtz-tao-1107.1010.txt` l.176–190; it is the corrected post-Jia version, and the note
    should say so. It gives `E T≪L³` on the AP after paying a factor 192.
  * R_BELOW_619 §4 (6) gives `f_II≥(1/(112ζ(3))−ε)L³` off `O(π(X)/L³)`. Relative to `π_c(P,2P]` this is still
    `O(L^{−3})`, and `T=f_II/2` (ordered `y,z`, with `A≠B`). This input is genuinely needed: the ET **lower** bound
    covers all primes and does not transfer to a fixed class.
  * Mean of ratios: good set plus `U≤1` gives `≪1/L`; Markov gives a positive-proportion lower bound. Conditioning on
    `T>0` costs a factor `1+O(L^{−3})`. The probability statements follow. ✓
* **Labels.** Ineffectivity (BV/Siegel) is correctly flagged. No conjectural input. Nonvacuous. The constants are
  absolute up to the class normalization.

**Replay (sanity only, not an asymptotic check):** exact positive Type II census at 11 primes in the six classes mod
840, namely 8521, 100129, 100801, 101089, 679249, 1000609, 1000969, 1001401, 1001569 and 2 neighbours.
* Every fibre is ≤2.
* `J` = #base (10) hits + N, with `N=0`, except `N=1` at 679249, which matches §5.
* `U` ranges over 0.03–0.25, against `1/L≈0.07–0.09`.
* `T/L³` is about 0.016–0.03, and `J/L²` about 0.005–0.04.

## 3. Required fixes by location

* **F1 (§0 Triage and STATUS delta).** Set Triage to **NULL** (one WAVES line) and STATUS delta to **none**.
  * §7 is a correct but internal statistic about how p-slots are shared among Type II solutions. It has no ES
    consequence and no listed relaxation, so it fails the AGENTS §3 test ("misled without it?" no).
  * The earlier reviews of this note already rejected RECORD for §§0–5; this revision re-proposes RECORD without
    answering that.
  * If a mention is nonetheless wanted, the delta must carry the inputs ("PROVED rel. BT, BV, PNT in APs, Elsholtz–Tao
    Thm 1.1 (post-Jia), R_BELOW_619 §4 (6); ineffective"), scope ("positive Type II, these p-multiples only, any class
    1 mod 4 mod 840"), and the pointer "§§2–4,7", not "§§0–4,7".
* **F2 (§0 form).** Merge the two Result/Label pairs into the single §0 template. Update the Review line at integration
  to cite `REVIEW_CRUX_OPUS.md`, `REVIEW_CRUX_OPUSB.md` (52017bc0f) and this file.
* **F3 (§6 ¶3).** Attribute the noncentered-partner uniqueness to SIGNED_REFACTOR §5. State explicitly that privacy
  holds against **all** signed solutions: Type I p-slots have `p|4A−1`, and there is no Type III. Name the self-pair
  `x=(p−1)/4`, `A=B=−(p−1)/2` and the one-line reason it is private.
* **F4 (§7, minor).**
  * (i) Replace "By §3 these hits give distinct shared slots" with the one-line `a≡a′ (n)`, `a,a′<n` argument.
  * (ii) Say that R is the ordered FRONTIER §2.1 count, so the hits number at most `R/2`.
  * (iii) Note that nothing in §7 is specific to the hard classes: it holds for every reduced class `≡1 (4)` mod 840.
  * (iv) Note that the lower-count rows (`840|a≤H^{1.1}`, `H=P^{1/20}`) are empty until `P≳10^{53}`. The construction
    is purely asymptotic, and sharing in any computable range comes from small a,b.
  * (v) Say why R_BELOW_619 is needed for `E T≫L³` on the AP: the ET lower bound covers all primes only.

## 4. Coverage

* **Checked:**
  * by hand, all of §6 and §7, together with the new §0/STATUS text;
  * the Elsholtz–Tao Thm 1.1 statement in the archived text;
  * the statement and scope of R_BELOW_619 §4 (6);
  * the definition of R in FRONTIER §2.1;
  * the scope of SIGNED_REFACTOR §5.
* **Replayed:** the two finite checks above. They were run in scratch `/tmp/tmp.a8wtZQxvax`, as one process with
  `ulimit -v ≤1.5 GB`, each run under 45 s.
* **Not checked:**
  * the internal proof of R_BELOW_619 §4 (6) (I relied on its review chain);
  * NONCRT_POINTWISE §8;
  * §4's limiting-mean proof, which §7 uses only through `E N≪1`;
  * the exact BV formulation (standard);
  * any asymptotic constant numerically.
