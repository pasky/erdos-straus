# Hostile cross-lab review B of z136 UNBIND (`4d71b5b98:notes/z136/UNBIND.md`)

Reviewer: Opus (Claude), side-agent `z136-runbindb`. Author: Astra (GPT). Read at `4d71b5b98`; the diff `fe0055107..4d71b5b98`
has no UNBIND scripts or data (the only replay artefact is the inline §6 Python). Imports read at `21d84f90d` (CONE),
`a02d66486` (PORCH §§0,1,4) and `4d71b5b98` (ALLOY §§1–4, OFFSET §§1–4).

**Verdict: ACCEPT-WITH-FIXES.** No flaw found in the main deductions. Nothing here claims ES, and nothing should be
read as claiming it. Triage **BARRIER-SCOPED** is right; STATUS delta none is right. The required fixes are about form,
scope and how the imports are stated. None changes a theorem.

## 1. Hand-checks, line by line

**§1 set-up.** The Y, X and S identities `4/p=1/(first)+R/Z·…` are checked with the stated first denominators
`pN, Z/p, Z`. Integrality uses `(N,R)=1` on Y. On a disjoint pair, the outputs `r/s` (for `r≡−s`) and `rs/M` (for
`r≡s`) are `≡−1`. The arms `r²/M, s²/M` satisfy `B|Z²`.

(1): `4N²/R²=(p+1/R)²/4` and `(U+V)²/(4UV)=1/(1−j²)`, which gives the identity. The inequality `D>p²j²` follows. I
also verified the identity in exact rational arithmetic on 301 Y doubled words at p=17, 41, 409 (see §3 below).

The consequences check out:
* `j≤√D/p≤√(2H)/p<√2/K²` at every minimizer;
* the D-increase factor is `>K²/2`;
* the overlap remark holds: `log(output)=(log arm₁ ± log arm₂)/2`, and j is `tanh(|log|/2)`.

The §1 soluble-prime illustration also checks out:
* `p≡−1 (11)`, `p≡1 (8)` gives `R=(p+12)/11≡3 (4)` and `N=V(p+11)/4`;
* `w=V=R−1` pays, and the pair `r=V/2, s=1/2, M=(p+11)/4` costs exactly N.

So the input set really contains ES-soluble primes in every hard class. The result is a method obstruction, not an
ES statement. Good.

**§2 (orientation), fully checked.**
* `ED≡1 (4)` makes y even and x odd. The coprime halves give `CF=ED`.
* `C=1` contradicts minimality.
* `C=De`: the Jacobi product gives `(e/f)(f/e)=(−1/E)=−1`, using `D≡−p² (E)`. This contradicts reciprocity when
  `ef≡3 (4)`, including the edge cases e=1 and f=1.
* `C=e, F=Df`: `−D≡p²` modulo the primes of e makes f a residue there, so the cut condition forces `C=E, F=D`.
* `Eu²−Dv²=1` mod 4 gives u even and v odd.
* `(pa)²≡1 (D)`. For odd `q|a`, `(−D/q)=(q/D)` because `D≡3 (4)`. The case `2|a` would force `D≡7 (8)`. So
  `(pa/D)=−1`, i.e. `pa≡−1 (D)`.
* `RD=4Ea+p` is integral and `R≡3 (4)`.
* `4Ev²=DR²−2pR−1` (expanded by hand), so `v<R`, `EUV=N²` and `(U,V)=1`.

The use of `D≡11 (16)` is exactly `D≡3 (8)` together with `E≡3 (4)` (given `p²≡1 (16)`).

*Small-label deletion.* E prime gives `{U,V}={a²,Ec²}` and `N=Eac`. Then:
* `Ec(4a−pc)=pa²+1`;
* `16(pa²+1)≡p³c²+16 (mod 4a−pc)`;
* `R≍P²c²`;
* the count is `∑_{c≪P^{3/2}}τ(p³c²+16)=P^{3/2+o(1)}`, which is negligible against `H/L²`.

Fields are distinct because ED is a product of two primes with `D=o(E)`. The "no nondual pair" clause is just PORCH §4
(`R≤4p²(p+1)/B(M)<p⁵`); it is correct but trivial.

**§3 (twist).** The trace expansion of `(T*T)³` gives the closed-path equation `p₁²−p₂²+p₃²−p₄²+p₅²−p₆²=0`. The tuple
counts are:
* `P^{4+o(1)}` in total, via the two-square divisor bound;
* `P^{3+o(1)}` with a repetition (cancel an opposite pair, or a same-side repeat).

For six distinct primes, CRT gives a single translate of the primitive quadratic character mod `m≍P⁶` (squarefree).
Burgess with r=4 gives `(P²)^{3/4}m^{5/64}=P^{2−1/32}`; it is nontrivial since `P²>m^{1/4}=P^{1.5}`. Hence (2),
`P^{1−1/192}`.

For (3), Cauchy–Schwarz with `‖f‖₂≈P√L` and `‖g‖₂≈√(HL)` gives `P^{2−1/192}√H`. This is at most `PH·P^{−.004}` iff
`H≥P^{1.9976}`. That holds in both regimes: in the power version `H=P^{1.9999}`. The margin is thin, so K cannot be
much larger than `P^{1/40000}` (it is fixed, so this is fine).

**§4 (circle method).** The checks are:
* Dirichlet with `q≤H/Q` puts every minor-arc α at `q>Q` with error `≤1/q²`. Vaughan's three terms are each
  `≤H/√Q` when `Q≤H^{2/5}`.
* Disjointness of the arcs needs `Q³≪H`; this holds.
* `‖W‖₄⁴≤∑τ(n)²`.
* Hölder (4,2,4) with `‖G1_m‖₄≤sup^{1/2}‖G‖₂^{1/2}` gives exactly `P^{3/2}H^{3/4}Q^{−1/4}=PH(K⁴/Q)^{1/4}`. This needs
  `J>4b+4(A+C)` in the log version, and gives `P^{−.0025}` in the power version.

Major arcs:
* For `q=q₀, 2q₀`, `S_F=μ(q₀)/(2φ(q₀))` (Ramanujan sum at a unit). `4|q` gives a nonzero `S_F` but is killed by
  `μ(q)=0` in `S_G` ("only squarefree q contribute" is correct for that reason).
* `c_q(p²)=μ(q)` because `p>Q`.
* The constant is `c=∏(1−1/(l−1)²)`.
* The β-integral is H/4 (δ-function in `4t−s−p²`), with a tail of `O(H/Q)`.

I cross-checked the main term `cH/4` against a Hardy–Littlewood heuristic: D in the class 11 mod 16 (density 1/16,
Λ-mean 2), E in the class 3 mod 4 (Λ-mean 2), times the odd singular series. It agrees.

Error bookkeeping:
* GRH errors are `QPL²·QK⁴≈P^{1.0201}`, within the stated `P^{1.022}`.
* After the measure `Q³/H` and sizes `P²L`, the GRH error is `≈P^{1.05}=o(H)`.
* In the Siegel–Walfisz case one needs `B>4b+3J+1`; "choose B after J,b" covers this.
* Markov, the `p|D` terms and the prime-power terms are as stated.

**§5 (part 2).** Payments:
* X/S with p: `j>1/3`.
* S without p: `U+V≤(R+1)/4+1<R`.
* X without p: `(U,Δ,G)` with `τ(2U+Δ)` choices of R, total `PL²/K`.
* Y: `GUd<2N/R≤p` and `R|GΔ²+1`. I verified this from `4GUV≡1` and `V≡−U`, `Δ≡−2U`. The divisor mean uses a
  dividend `≤W³`, at most three primes above W, Landreau-type grouping, and at most `2·2^{ω(m)}` roots of the linear
  or quadratic congruence. OK.

Small labels:
* the five-letter grouping with `|l|≤2`;
* `4N/p=1+R/p≡1`;
* `v≠1` because `v≡−1`, R≥3;
* a clearing denominator `≫K` forces a large active letter;
* `O(1+W/K)` choices, and the volume `≤PT` per R gives `PT²L^CK^{−1/20}`.

Zero cases:
* X, both orientations: the arms are `(4A₀/p)/V², 4A₀/p<2/V≤1/2` and `4A₀p²/V², 4A₀≥4`. I recomputed these from
  ALLOY's letters, with `V≥4` because `V=2⇒p≡5 (8)`.
* Y: arms `V²/(4A₀)` and `1/(4A₀)`. I recomputed these from OFFSET's normal form `c=1, d=2vfb`. Then
  `p=j₀k₀R−j₀−k₀`; balance forces `k₀≈j₀²R≫R>T`; the interval length is `O(P/(Kj₀R))`; the rounding cost is
  `≤k₀/T`. Total `PL²/T`.

The equal-root and `rs=M` cases reduce to a paying arm, since `r≡s` is impossible when `rs=M`. S is diagonal by ALLOY §1.

*Import audit (the key soft spot).* The note relies on the proofs of ALLOY §4 and OFFSET §§2–4, not on their
statements, so I searched both proofs for every use of the excluded configuration (respectively "(4)" and "escape"):
* ALLOY §4: the only uses are the vanishing of `4a²d⁴e²h+σc²`, in the `M=pe/f` bullet and the `r=pa/b` bullet. All
  other displayed multiples of R are visibly nonzero.
* OFFSET: the only uses are the `a,e` row of the §2 table and `J=0` in §4. The latter reduces to the same normal form
  via `d²=4hf²b²c⁴`. All other table entries are positive or `ad−σbc≠0`.

So the per-tuple reading ("all distinct-root tuples other than the zero eliminations") is justified. The symmetries
used (swapping the roots, inverting both roots and M) preserve the pair of arm j-values. Summing OFFSET (2) over dyads
`T≤Q≪P²` is a geometric series. OK.

**§6 (finite).** By hand:
* `(l/R)=(l/p)` for every prime of N (including 2 via `R≡7 (8)`), hence `(UV/p)=(UV/R)=−1`;
* `p∤d`;
* `D≡3 (4)` with `(D/p)=−1`;
* `z=(DR−p)/(2E)=2R−2pN/E` satisfies `Ez²−Dv²=1`, so `x=2Ez²−1` gives a norm-one unit;
* `R≤p⁵ ⇒ |z|≤86p³ ⇒ x<p⁹`.

The paid-row reductions (X: `a/t` or `pa/t`; S only through S-II; Y→X-I map `k=(4GU²+1)/R`, `kV=pU+t`, `0<k<p`) were
checked by hand in both directions. `(4Ga²+1)/k` is always integral and is always a genuinely paid Y row.

## 2. Independent replays (all in `mktemp -d` scratch, uv, `ulimit -v ≤3 GB`, each <45 s)

1. **§2 construction at the F4 triples** `(409,331), (2521,1867), (3361,331)`. For each I checked the prime clause and
   computed the Pell fundamental unit with my own continued-fraction code. In each case the split is `C=E, F=D`, with u
   even, v odd and `pa≡−1 (D)`. The resulting `R≡3 (4)` satisfies `U+V=R` and `EUV=N²`, and `D=4E−p²`. R has 733,
   15096 and 13891 bits respectively, so it is `>p⁵`.
2. **§6 Pell bound.** For `p=200929` I checked that p, D=43 and E=10093115771 are prime and that `D≡11 (16)`. Among
   `D≡3 (4)` with D≤43, 43 is the only one with `(D/p)=−1`. With my own CF loop, all 83 convergents with numerator
   `≤p⁹` have norm ≠1. The `|z|` bound is `85.99…p³`, and `2Ez²−1<p⁹`. I did not compute the full fundamental unit of
   `ℚ(√(43E))`; it is too long for the time budget.
3. **§6 rows and words.** Written independently: sympy `factorint`, direct scans `R<p` on X and S, and the X-I map on Y.
   * The rows and words are `X (48,471), Y (37,336), S (23,43)`, exactly the author's counts.
   * The Y map agrees with a direct Y enumeration for every `R<60000` (26 rows).
   * The minimum j over all doubled words on all paid rows is **0.006637**, at X `R=143, U=594838, V=602787`. This is
     greater than `1/160=0.00625` (a margin of about 6%) and far above `√43/p≈3.3·10⁻⁵`.
4. **Author's inline script, run verbatim:** it passes and prints the same three pairs.
5. **Sign rules and (1)** at p=17, 41, 409 for every Y doubled word with `R<6000, 4000, 1500`: 70, 98 and 133 words, all
   with `D≡3 (4)`, `(D/p)=−1`, `p∤d`, `D>p²j²`, and the exact identity (1).

## 3. Required fixes (by location)

1. **§0 Review.** Update it from "none" to the actual reviews.
2. **§1 Theorem part 1, "launch".** The word is undefined in this note. CONE (1) defines it with reserve and root
   structure. State it once, e.g. "a launch at D means any Y doubled word with that value of (1), at any R".
   * Make explicit that "every launch at the same D" therefore ranges over all R. This is automatic because `Ed²=E` is
     prime.
3. **§5 "Large labels".** Promote the proof-internal import to an explicit lemma that names the only exclusion uses:
   * ALLOY §4: the vanishing binomial in bullets 2–3;
   * OFFSET: the §2 `a,e` row and §4 `J=0`.

   Also add to the §0 Label that these are reliances on *proofs* that each had one internal hostile review, with no
   numerical replay of OFFSET and no check of ALLOY §4's constants. As written, citing "§§1–4" hides this.
4. **§5 / §1, quantitative honesty.** State the effective exponents. The binding term is OFFSET's `T^{−.0002}` with
   `T=K^{1/100}`, so `c₀≈2·10⁻⁶`, `b₀(A)≈5·10⁵(A+C)` and `η≈5·10⁻¹¹`.
   * Also note that (3) needs `H≥P^{1.9976}`, which is what caps K in the power version.
   * "Arbitrary log powers" is correct but astronomically weak; say so in one clause.
5. **§1 last paragraph.** "one low arm and one expensive arm at a different label" is unclear, since both arms of a
   pair live at one label. Rephrase, e.g. "an overlapping paying pair with one arm as balanced as a minimizer (at the
   pair's own label) and the other unbalanced".
6. **§5 small labels.** "total absolute degree at most 20" deserves one more clause: each side has degree ≤10, plus
   `4^{|l|}≤16`. The bound is harmless but currently opaque.
7. **§6.** Record the attained minimum `j=0.006637` (X, R=143) so readers see that the `1/160` margin is only about 6%.

## 4. Coverage, and what was not checked
* **Covered by hand:** §§1, 2, 5 and 6 in full; the §§3–4 exponent and Hölder bookkeeping, the major-arc local factors
  and the constant; the interface of the imported proofs.
* **Covered by replay:** items 1–5 above.
* **Not checked:**
  * the full correctness of the ALLOY §4 and OFFSET §§2–4 counting arguments beyond locating their exclusion uses
    (I relied on their prior reviews);
  * the precise statements of Burgess (cube-free, r=4), Vaughan and GRH-PNT, taken as standard;
  * the explicit log exponents C;
  * any numerical test of the asymptotic theorem (infeasible);
  * the full fundamental unit at 200929;
  * PORCH §1 existence, CONE beyond §1;
  * priority and literature.

## 5. Assessment
This is a correct, well-scoped method barrier: a descent in the Y discriminant D bottoms out at super-balanced words,
while every payment and every disjoint-pair arm is unbalanced. The statement is careful to say it does not touch descent
in R, other heights, overlapping pairs in general, or ES. **Triage: BARRIER-SCOPED (one FRONTIER §6 line).** STATUS
delta: none.
