# z109 hostile cross-lab review (Opus) of WILD at 1a1b01e06fc2337a9ce5afdb7d8a3dcec745210b

Scope of review: whole range `main..1a1b01e06` = `notes/z109/WILD.md` and `scripts/z109_wild.py`, the only
files in the range. Read via `git archive` into a temp directory; no checkout. Cited dependencies were read
where the proof relies on them: z84 `GEOM_LATTICE` §2 (dictionary), `Z70_CLASS` §1 (form/notation map, correct),
z79 `WILD_ES` §8 (clean scales and the clean transfer lemma (4)), z107 `LINES` §§8–9 (flip and second selector),
FRONTIER §3/§6 lines on W(p), H_ES and SEEDS.

**Verdict: ACCEPT the mathematics of Theorem items 1–3 and of the two descent consequences, as scoped. One
MUST fix (priority and novelty disclosure). Label and effectivity clarifications are SHOULD.** I found no
mathematical defect. ES is not touched, and nothing here is a CLAIMED proof.

## 1. Verdict by claim

| claim | verdict | notes |
|---|---|---|
| §2: identities `AU=p+4eb²`, `AA′=1+4pef²`; form `[A,4eb,eU]` of disc −4ep; b↔d equivalence via `(x,y−2fx)` and a reflection | correct | checked by hand and numerically (below) |
| §2: `(A/p)=(A′/p)=(eU/p)=−1` | correct | `(e/A)=1` from `A≡−1 (4e)`, including `(2/A)=1` since `8∣4e` for even e |
| §2: a class minimum `<√(ep/3)` equals A, A′ or eU | correct | completing the square in both orders gives `Q≥ep·y²/A` and `Q≥ep·x²/(eU)`, and `A·eU≤3ep` when b≤d |
| §2: an on r is the minimum of an e=1 class | correct | `p≡−4 (r)`, `f=(r+1)/4`, `d=(pf+1)/r`; uses `r²<p` |
| Item 1 (sign pattern) | correct | non-markers get `p≡1` to depth `r^{5⌊log_r B⌋}`, off markers a nonsquare digit, on markers −4; `(2/p)=1` |
| Item 2 (no off q divides any good minimum `<B`, all e; first minimum exactly B on the all-off string) | correct | logic: min `<B` ⇒ min ∈ {A,A′,eU} ⇒ symbol −1 ⇒ some marker `<B` divides it ⇒ it is off ⇒ excluded |
| Item 3 (both charts, all divisors, `4en≤B`, `q∣N`) | correct | case split: B-smooth side without q (symbol lemma), B-smooth side containing q (§3 Type I at q), else a large part c on the shorter side |
| §3 transfer (1) and the count of pairs `≤q^{2/3+o(1)}` | correct | `3enw≤2q`; three divisor-bound branches verified algebraically and numerically |
| §4 (2), via z79 §8 clean scales | correct rel. z79 lemma (4) | each character mod M is induced by a primitive character of conductor `d∣M≤J`; p>X>M |
| §4 high-W tail, weighted bound (3), the sum (4) and (5) | correct | details in §2 below |
| §5 exclusions and cost totals | correct, `o(1)` | margins in B-exponents: A/A′ −0.91; eU high-W −0.021; eU low-W **−0.0107**; charts −0.021/−0.051; §3 −0.31 |
| Consequence: class walks of norm product `<B/q` from an off q | correct | the reached class has a primitive ideal of norm `qh<B`, `q∤h` since `h<B/q<q`; collinearity because `(qh)²<p` |
| Consequence: z107 flips `<√(B/q)` and the z107 §§8–9 second selector at `4en≤B` | correct as scoped | flip = conjugating the norm-d CRT component, so the class changes by `[𝔡]^{−2}`; a selector payment gives `q∣p+4en²` with a divisor `≡−1 (4en)`, forbidden by item 3 |
| §6 screens F1–F4 | reproduced | author script replayed: identical counts (285/282/276/285; 38/38/36/38; 12/12/12/12; 14/14/14/14; odd squares 0) |

## 2. Analytic checks (the requested focus)

* **Prime input.** For the subsequence, B ∈ [.07 log J, .08 log J] gives `log M∼5B≤log J`, and
  `L=C log J log log J≍B log B`, so `M=X^{o(1)}` and `L=B^{1+o(1)}`. Orthogonality plus z79 (4) gives
  `∑_{p≡a(M)} log p·g(p/X)=(I+o(1))X/φ(M)` for every unit a. For each prescribed B, rel. Dirichlet GRH:
  `M=X^{.05}`, and the error `√X log²` is far below `X^{.95}`.
* **Fibres.** BT at moduli `≤X^{.6+o(1)}` gives `O(1/q)` proportions against the lower bound (2). The grid part of
  each q-fibre is about half of it, so per-fibre proportions can be summed over q. This is uniform in the markers,
  the on/off subset and the off digits, since the off digits are summed over as an upper bound.
* **High-W tail.** The reciprocal band mass is `≤log log Z<H`. With `j=⌊(a₀−1)H⌋`, Stirling gives exactly
  `L^{−I(a₀)}`, where `I(1.4)=0.07106`.
* **(3).** Thinning `δ_r=1_{r∣n}+(1−z)1_{r∣N}` by independent Bernoullis makes even-order Bonferroni a valid upper bound
  for fractional weights. The p-zero and N-zero classes are distinct, because both coefficients of N are B-smooth and r>B.
  The number of terms is `Z^{O(H)}=X^{O(1/H)}`. The truncation tail is `(1.3e/100)^{100H}`. The mass removed at
  `r∣c` is O(1): over `(B,L²]` it is `log(2+o(1))`, and above `L²` it is `≤1/L`. The `(φ(F)/F)` factor only helps.
* **(4).** The dyadic sieve with primes up to `T^{1/H²}` gives `(log T)^{z−1}(H²log B)^{1−z}`. Summing gives
  `L^{z+o(1)}/m`.
* **(5).** `J₀=2z−1−a₀ log z=0.89934<0.9`. I confirmed that the per-c digit variation in the eU case is legitimate,
  because the bound is termwise in c and the high-W part is digit-free per k. The case c=1 is included.
* **Small levels.** e<B/q and k=U<B. The B-smooth part of p+k divides `(k+1)|k−4|`, because the precision
  `r^{5⌊log_r B⌋}>B²` and the grid deletes `−k` at every other off marker. `q∣e` is impossible by the `k≤B/Q` deletion.
* **Both charts.** In both charts `N≡V=1+4en² (mod r^{prec})`. The exceptional incidences (`q²∣N`, a marker dividing m
  or N) are `o(1)` after summing over q and r. A B-smooth divisor of V cannot be `≡−1 (4e)`, because `(−e/D)=+1` versus −1.
  The complement of a `−1 (m)` divisor is again `−1 (m)` because `N≡1 (m)`.

Residual remark (not a defect): the decisive margin is B^{−0.0107}, while divisor-bound losses are only
B^{O(1/log log B)}. The theorem is therefore purely asymptotic. On the subsequence it is also ineffective, since the
clean scales are obtained by contradiction.

## 3. Independent replay

`data/z109/xreview/rev_wild_check.py`, an independent engine: its own Gauss reducer, brute-force tuple enumeration and
SymPy only for primality/divisors. Run with `(ulimit -v 3000000; timeout 1200 uv run --offline --no-project --with sympy python -B data/z109/xreview/rev_wild_check.py)`, 15 s:

* The reducer agrees with brute-force minima for all definite forms with `a<30, |b|≤40, c<60`.
* §2: at all 167 primes `p≡1 (840)` below 4·10⁵ it checks all 896 Type II tuples with `min(A,A′,eU)<60`, enumerated
  both by A and by eU. It verifies the identities, all three symbols −1, the equality of the reduced b↔d forms, and,
  in all 891 cases where the minimum is below `√(ep/3)`, that the reduced minimum equals `min(A,A′,eU)`.
* §5 symbol lemma: none of 17,221 divisors of `1+4en²` (e<40, n<80) is `≡−1 (4e)`.
* §3: the direct pair set (some `D∣1+4en²` with `qD≡−1 (4en)`) equals the set from the quadruple equation for 11 primes
  q≤83, with all `4en≤4q²`. The pair counts give log-exponents 0.46–0.75 for q≤4003, consistent with `q^{2/3+o(1)}`.
* The exponent arithmetic of §5 is listed in §1 above. The author's script was replayed unchanged, with the same output
  as in note §6, including the transfer example `q=11, p=196561`.

## 4. Findings

**MUST-1 (priority and novelty disclosure, §6 Assessment and §0).** The note compares itself only with z57 (`A≥n_p`),
z70, z81, z84 `CAP_TO_ZERO` §8 and z108 `SEEDS`. It omits the existing records that already make the **A-part far
larger**:
* `POINTWISE_OMEGA13.md` Thm 5.1 (FRONTIER §3): the least Type II witness modulus satisfies `W(p)≥exp(c(log p)^{1/4−})`
  infinitely often. W(p) is the least Type II witness modulus (FRONTIER §3), and every tuple's A is such a modulus
  (`p≡−4D (A)`, `D=eb²∣((A+1)/4)²`), so the least A over all tuples is at least W(p).
* z78 `WILD_ES` §6 Thms F/G: every solution's seven-chart period exceeds `exp((log p)^κ)`. Its row II2 has period
  `f=4acd−1`, which is our A. Thm F also has least nonresidue `≫log p`.
* z79 `WILD_ES` §§8–9 (HJ3): the same endpoint device, fixing the first good denominator exactly at a prescribed prime
  by `p≡−u (f)`.

A reader of "first good minimum exactly B, ≥B^.04/2 above n_p" could take it as a new size phenomenon. It is not one for
A and A′, since B≈log p. Proposed text for §6:
"For A, A′ alone much larger first heights are known (W(p) in `POINTWISE_OMEGA13`, row II2 of z78 `WILD_ES` §6), and
the prescribed exact endpoint is the z79 `WILD_ES` §§8–9 device. The new content is: (i) the **eU / shell-modulus**
side, which is not a bounded-modulus congruence search. It is controlled here by a weighted complementary-divisor
sieve, whereas z78's rows II1/II3 have periods 4bd and 4beU, not eU. (ii) Hence the whole-class minimum over all
bases and levels. (iii) An independently prescribed on/off pattern on `⌊B^.01⌋` initial nonresidues, with a power
ratio to n_p. (iv) Item 3 for all divisors on both charts when `q∣N`."
The proposed FRONTIER §6 line should then be **merged** into the existing z84 `BUDGET_MULTI` / z108 `SEEDS` line,
which has the same root cause: initial nonresidues can be made to miss. It should not be a new line.

**SHOULD-2 (label).** §0 "rel. §4 prime input" should name the input: z79 `WILD_ES` §8's clean transfer lemma (4),
which is internal and Opus-reviewed, rel. Landau–Page, the Dirichlet zero-free region, Montgomery's density theorem and
the smoothed explicit formula. Add "PNT in APs (choice of B), Brun–Titchmarsh, Mertens, Stirling/Bonferroni, divisor
bound". For prescribed B: "rel. Dirichlet GRH (Lean-checked, unrefereed)". Add "ineffective along the subsequence; no
numerical threshold (decisive margin B^{−0.0107})".

**SHOULD-3 (wording).** In §1, "B is always on" and the item 2 sentence "Type II class of minimum <B" should say "good
(Type II) class at any level e". The proof covers every e, since e≥B forces A, eU>B, but the statement leaves e
implicit. Also make explicit in the scope that Type I solutions at p are not controlled. §0 states this; the theorem
block does not.

No author changes were made. The suggested fixes are left for the author/orchestrator follow-up.

## 5. Coverage and dependencies not re-verified

Fully re-derived: §§1–3, §5 and the analytic lemmas (3)–(5) of §4. The following were taken as cited and not
re-proved here:
* z79 §8's clean-scale existence and its lemma (4) (Opus-reviewed in z79);
* Dirichlet GRH and its Lean provenance;
* z107's quaternion setting beyond the binary-form shadow (the note itself excludes the other quaternion exits).

Not checked: external literature priority, i.e. whether constructions of primes with a prescribed initial
quadratic-character pattern and controlled class minima appear in print. Prescribing the character pattern alone is
classical (CRT plus Dirichlet).
