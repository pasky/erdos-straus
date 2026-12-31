# Hostile cross-lab review: z136 NETWORK (Astra) — reviewer Claude Opus

Object: `notes/z136/NETWORK.md` at commit `63db67798` (the only commit touching it; `fe0055107..63db67798` adds no
NETWORK scripts or data). **Pinned: §0 and §§1–6 as of `63db67798`.** There are **no later supplements** to this note
in the history visible from this worktree, so none were reviewed.

**Verdict: ACCEPT-WITH-FIXES.** Triage BARRIER-SCOPED is right. STATUS delta none is right. No CLAIMED proof of ES.
I found no mathematical error in the fixed-p theorem (§§2–4), the I1 collision argument, the removal of (4) for most
targets, the §5 deliberate construction or §6. The required fixes concern scope wording in §0, label separation, and
the onset.

## 1. What was checked, by hand or by replay

Replays used a mktemp scratch directory, a single process, `ulimit -v 2000000` and runs under 45 s each, with uv and
sympy.
* **Identities (replay, 1060 ET tuples at the first 40 primes p≡1 (8)):** every ET Type I/II tuple with a,b<60
  satisfies all the "necessary data" of the §1 table: II: `ef=p+4a²d`, `bf=pc+a`, `f | pc+a, p+4a²d, 4c²dp+1`,
  `ad | p+e`, `e | p+4a²d`. I: `ef=4da²+1`, `bf=pa+c`, `f(4bcd−p)=p²+4c²d`, `ac,cd | p+f`, `f | ap+c, p²+4c²d`,
  `4ad | p+f, pe+1`. The triples were rechecked as actual solutions.
* **§1 transports (replay, 5148 cases):**
  * X p-letter → I2 with `a=u, c=v, f=R`, `b=(pu+v)/R`. Here `v | u+b` follows from `v | p(u+b)` and `v<p`.
  * Test (1) → II1/I4 triples.
  * §6, Y: `a=v, b=Gu, d=A, e=R`.
  * §6, X: `a=v, c=Gu, d=A, f=R`, with `e` integral.
* **(9) (replay, 8319 solution pairs at the first 200 primes p≡1 (8)):** for fixed (B,d), every pair of I1
  solutions has `T | Δf, Δe` and `B | i+p²j`.
* **(10) (symbolic):** `(2αβr+e₀α+f₀β)² − 4αβ(e₀+βr)(f₀+αr) = (e₀α−f₀β)²`. Hence (10) holds with
  `ef=4dB²v²+1`. The right side is positive for αβ<0 because `e₀f₀≥2`.
* **§5 (replay, 3257 cases):** if p≡1 (8), ℓ is an odd nonresidue, R≡3 (4) and ℓ divides the row, then
  `(−ℓ/R)=1`. Also `1−D_.95(x)` is .145 at `x=4/log 5` and .131 at x=2.5, so ">.13" holds on the stated window,
  narrowly at 2.5.
* **Hand-checked line by line:**
  * §1: (2), including the opposite-face identities `pN′_X−N_Y=p′N_X−N′_Y=(pp′−1)/4`, and the LENS r/s, rs/M
    payments.
  * §2: the probability model. The union is over the *deterministic* set of hit periods at the fixed p, so adaptivity
    and recombination after sampling are genuinely covered. That claim is correct and is the crux.
  * §3, exposure: one root per primitive form per prime power; GRH ≫P/(W_iL) primes for `W_i≤P^(1/2−η)`; the 1/J
    subset factor; the allocation count J^Ω; `b(n)=J^(5Ω)=n^o(1)`, via `log b ≤ 5L^(−.01) log n`.
  * §3, large allocations: P^20 via the sorted-triple bounds; the exponents of ET Prop. 1.7, checked against
    `sources/lit2026/audit-elsholtz-tao-1107.1010.txt` (3/5 and 2/5); the three no-cutoff cases, and that the cutoff
    implies the small-allocation hypothesis.
  * §3, the divisor observation.
  * §3, II1/I4: the smaller of e,c is ≤√(a+b), and the four divisibilities u | p+e, pe+1, pc+b, pb+c are derived
    correctly.
  * §3, II2: the two smallest of a,c,d have product ≤(acd)^(2/3).
  * §3, II3/I2/I3: the largest fresh part divides a nonzero integer fixed by the other two, in every orientation.
* **§4, I1 in full:**
  * `ad≪p²`, via `acd≤2p/3` and `bcd≤px+x²`.
  * (7), including the need for `D≥A^.01` or s prime, which keeps b(s) harmless.
  * The t=1 prime case, giving A^(−.05).
  * The construction of the split of s.
  * The D≥V reductions.
  * The short coordinate: uniqueness below T/2; the subtraction bound for z>4V², using `|v−v′|(v+v′)<4V²` and
    `gcd(z,4dB²)=1`; 2^ω roots.
  * The two long coordinates:
    * the derivation of (9);
    * the difference count `O(V²/d)`;
    * `i+p²j≠0` for `U≥V^(3/2)`;
    * the l_u(l_u−1) / Cauchy step, whose −1/4 comes from U=V^(3/2).
  * The lattice step:
    * determinant B, rescaled `Δ≍dB/V²`;
    * Minkowski `λ≪√Δ`;
    * line spacing `Δ/λ`;
    * `#lines ≪ 1+1/√Δ ≤ √V`, using `B≥U≥V`, `d≥1`.
  * Pell/ideal counting: bounded units in the imaginary case; in the real case a fundamental unit ≥ golden ratio, and
    both conjugates poly-bounded above, hence below, because the norm K≥1. This gives O(log V) generators per ideal,
    τ(K)² ideals, and poly(V) sizes in the regime U<V^(3/2), D<V, H≤V^.0001.
  * The final tally: the bottleneck is Y^(−.05), giving H^(1+o(1))·Y^(−.05) ⊂ O(Y^(−.04)).
* **Removal of (4) (hand-checked):** ET Thm 1.1 gives f(p)>P^.5 on a relative P^(−η+o(1)) of the targets. Large q
  uses the class cost `LJ²P^(−1/2−η/2)`. Small q uses `p≡−f mod q` with `q∤f`, a mean ≤Y^(−.99), and Markov. The bad
  set does not depend on the sampling scheme, so "every scheme" is legitimate.
* **§5 construction (hand-checked):**
  * the GRH least-prime choice of R;
  * the reciprocity link;
  * binary expansion over g^(2^j), j≤⌈log₂R⌉, covering all of (Z/R)^×, with 1+⌈log L⌉ copies against deletions;
  * `T=P^o(1)`, `WFT≤P^(1/2−η/3)`, one class, and the exact-exponent correction `L/q+LWFT/P`;
  * F survives in r/s because r and s use disjoint primes.
* **§6 (hand-checked):** the period is 4Av independently of G and R. One new occurrence is forced into (4) when it
  lies in a, and is excluded by (7) when it lies in d.

**Not checked:**
* LENS §§2–4 internals and the validity of the trial-band change. Only the D_.95 arithmetic was checked; the first
  paragraph of §5 inherits LENS's pending-review status.
* The explicit GRH error terms beyond the standard π(x;W,a) form.
* That z78 WILD_ES §6 lists exactly these seven rows. The table matches the rows' moduli and conditions, but I did not
  audit WILD_ES itself.
* The MESHES §§5–6 correspondence and the WILD3/BRIDGE contrast sentences.
* The external GRH and Lean claim, which is taken per the z84 convention.

## 2. Challenges and debate

1. **§0 over-states "no payment on any Y".** The theorem covers only test (1) on X/Y and the X p-letter with charged
   R. §6 itself exhibits Y payments of I1 type, `Gu/v≡−1 (R)` with period 4Av, in which a purchased block u is used
   at **zero** new price (Av old) or with one new prime under (4). As written, the §0 Result sentence is false for
   "payment" in the broad sense. **Fix:** "no p-free test (1) on X or Y, and no X p-letter test with 4uvR of form
   (3), …".
2. **"Only I1 can survive"** means only that I1 is not excluded by the argument; (4) is never shown to occur. Reword
   as "only I1 escapes this bound, and only via (4)".
3. **Onset and vacuity.** With `H=Y^.0001=exp(10^−4 L^.02)`, every row whose period is divisible by 4 (all except
   II2) has no admissible h<4 until H≥4. That needs log p ≳ 10^207, and further "eventually" thresholds are stacked
   on top. The note says "no effective onset". It should add one sentence saying that the theorem is purely
   asymptotic and has no content at any computable scale.
4. **Primes in (H,Y] are silently excluded from both h and n.** Any payment whose period uses a target prime in
   (H,Y], such as a LENS-sized label R~L^2·polylog once H<R, or old primes above Y, is outside (3). This is covered
   only by the gap's phrase "large old … supplements". State it next to (3).
5. **The draw budget is where pooling breaks.** The J^Ω allocation cost with J=exp(L^.01) is what fails if one
   pools ≫J donors; with ~P/L donors every moderate n is exposed (cf. §5). The gap mentions "all smaller inputs
   pooled together", but one quantitative clause would help the reader see that this is the real boundary rather
   than a technicality.
6. **Label structure.** "PROVED rel. Dirichlet GRH" follows the z84 convention and is acceptable. But the
   LENS-dependent first paragraph of §5 should carry its own label, "CONDITIONAL on LENS §§2–4 at `9718ff758`
   (unreviewed) with the modified band", instead of a clause inside the PROVED line.
7. **Minor form issues.**
   * §4: "fraction ≪V^(−1/4+o(1)) with denominator UV even when u is restricted to primes". State that it is an
     absolute count bound, `#adm ≤ V^(−1/4+o(1))·UV`; it is lossy by log U for prime u but still valid.
   * §3, exposure: write the per-draw constant as `O(LJ)·J^Ω` explicitly, including the 1/J subset loss. It is
     already implicit.
   * The "f(p)" notation clash is acknowledged in the note; renaming it to F_ES(p) would be cleaner.
   * There is no replay script. The identities above could be added as a ~60-line `scripts/` check, but that is
     optional.

**Falsifiers and screens.** F1–F4 are properly disclaimed. No support or positivity claim is made, and the result is
an upper bound for transfers at fixed p. The Gap (Assessment) is honest: the theorem says nothing about least
failures, where the exclusions are automatic.

## 3. Required fixes by location

* **§0 Result:** scope it to test (1) and the charged X p-letter (item 1), and use the "escapes the bound" wording
  (item 2).
* **§0 Label:** split off the conditional label of §5 ¶1 (item 6).
* **§0 Scope or §2:** add the asymptotic-only and vacuity sentence (item 3) and the (H,Y]/old-prime exclusion
  (item 4).
* **§6 Gap:** add the quantitative draw-budget clause (item 5).
* **Optional:** item 7.

**Triage: BARRIER-SCOPED, STATUS delta none.** It is suitable for one FRONTIER §6 line, merged with any existing
"donor-network / transfer" dead end: "random adaptive donor sampling at fixed p cannot fund any ET period beyond one
I1 prime; deliberate selection can expose anything".
