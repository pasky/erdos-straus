# Hostile cross-lab review C of z131 WILD (Opus) — `notes/z131/WILD.md` at `41333c8d9`

Reviewer: Claude Opus (Pi side agent z131-rwildc), independent of the author (Astra). Pin: `41333c8d9`; diff
`a0563abc2..41333c8d9` touches only `notes/z131/WILD.md` (+125 lines). The commit has no lane scripts or data.
No external priority check, as instructed.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are editorial and scope-related. I found no mathematical gap in the new
argument (§1 pooled estimate (1)–(2), §2 large-k (7)–(8)) or in its use of the inherited inputs. The headline
`λ(p) ≤ (36/π²+o(1)) log q log log q` without GRH, uniformly in p≡1 (4) and odd prime nonresidues q, follows from
§§1–4 relative to the cited inputs. Triage **RECORD (repository q-coefficient only)** is confirmed. It is not a
CLAIMED ES proof: it says nothing about length ≤3 or ES.

## 1. Coverage

* **Line by line:** §0, §1 (CRT factorization, the Cauchy split, diagonal and off-diagonal terms, (2) with every
  local case), §2 large k (Poisson normalization (7), zero mode, truncations, axes, the pooling z=hl, the derivation of
  (8) from (1), all exponents), §2 finish (inclusion–exclusion, T-sum, Markov), §3 (the reduction to p>2qU², the (19)
  analogue, slope uniqueness, reciprocity, the D construction, the u count), §4 (signs, multiplicity, integrality, the
  final coefficient).
* **Checked for adaptation only, not re-derived:** the §2 small-k lattice count (GLUE §9.1 (16) small-k, with k₀=Uq^{−τ}
  and threshold q^{1+ξ}), the mixed-prefix transfer (GLUE §§9.3,10; z86 WILD §2), the lower linear sieve paragraph
  (taken from GLUE §10 with the same |t|≤q^{1.01} and range q^{1.2…1.3}), and ABH/Barkan–Hickerson. I checked that the
  quantities fed into them match what was reviewed there. I did not re-audit those proofs.
* **Not checked:** the upstream notes' own proofs beyond the above, effective constants or onset, and priority.

## 2. Substance: the new mechanism

**(1) and its proof.** Correct.
* The CRT step `S(a,b;RM)=S(aM̄²,b;R)·S(aR̄²,b;M)` matches "multiply A by the inverse square of the complementary
  factor". It was replayed with 0 mismatches.
* Cauchy over (a mod R, z) puts α_z in the first factor, so the z-sum in the second factor runs over the full interval
  and can be completed. This is the crux, and it is legitimate.
* First factor: `≤ X^{o(1)} R Z`. It uses `|K_R(x,a)|≤2^{ω(R)}(x,a,R)^{1/2}≤2^{ω(R)}(z,R)^{1/2}`, including the a≡0
  case (Ramanujan) and x≡a≡0 (`φ(R)/√R≤√R`). Then `∑(z,R)≤Zτ(R)`.
* Second factor, diagonal: `X^{o(1)}JZ`. Off-diagonal: j−j′=Rn with (Rn,M)=(n,M), and `∑_{|n|≤2J/R}(n,M)^{1/2}≤(2J/R)τ(M)`.
  Together these give `X^{o(1)}(J²/R)(1+Z/M)√M`.
* Taking square roots and using `(1+Z/M)^{1/2}≤1+(Z/M)^{1/2}` gives exactly the three terms of (1). The note leaves
  this last step implicit.

**(2), checked by hand at each prime r|M.** After summing over z, the completed correlation is
`∑_{t,t+v units} e_r(j/t−j′/(t+v))` with v=−hc̄. The cases:
* v≠0 and r∤(j−j′): at least one of j, j′ is nonzero mod r, so there is a simple pole and Weil gives O(√r).
* v=0: the phase is `(j−j′)/t`. This is a Ramanujan sum: −1 if r∤(j−j′), and r−1 otherwise.
* v≠0 and r|j, r|j′: the sum is trivially ≤r, and this case lies inside r|(j−j′).

Multiplying the cases over r gives `√M(j−j′,M)^{1/2}`. Interval completion costs `(1+Z/M)log M`. I replayed
150 random (c,j,j′,h) for each of six primes. The worst normalized value was 2.05·√r when r∤(j−j′) (Weil allows about
2√r plus O(1)) and ≤0.957·r when r|(j−j′).

**(7).** I re-derived it with `f̂(h/X)=K F(h/H)`, `ŵ(j/X)=U G(jU/X)` and `S(hgl,j;X)` with t=ȳ. The prefactor
`KU/X^{3/2}` and `A=g`, `z=hl` are right. The zero mode is `(KU/X^{3/2})·φ(X)/√X = ρKU/X`. The floor errors are
`O(ρU/(Td²))`.

**Truncations and axes.**
* `|j|>2q^{1+τ}` gives `jU/X≥2q^τ`, since X/U∈[q/2,q].
* `|h|>Hq^τ` is controlled by the rapid decay of F.
* The axes give `(KU/X²)H(Hq^τ+J)X^{o(1)} = (U/X)(Hq^τ+J)X^{o(1)} ≤ Uq^{−2.5+O(τ)}`.
* For h≠0 and |h|≤Hq^τ, l≤H we have `0<|hl|≤q^{2+3τ}<X`, so the bilinear range is genuinely z≠0.

**(8).** I re-derived it from (1): dividing by U uses K/X=1/H and Z=H²q^τ.
* The exponents were checked in exact rationals for δ∈{1/1000, 1/200, 1/101} with τ=δ/100. They are
  `3τ−δ/2`, `−1/2+13τ/4−3δ/4 (≤−.49)` and `7τ/4−δ/4`, matching the note's stated bounds.
* The third term does not depend on H, so the small-H cells (where (1) is worse than trivial) are harmless.
* The number of cells is O(log X/η).

**Sharpness within the method.** With H=J=q and R=q^r, term 1 needs X>q^{3}R and term 3 needs X>q^{4}/R. These balance
at r=1/2, giving X>q^{3.5}, i.e. b>5/2 and `6(1+2b)/π²→36/π²`. Term 2 never binds. So 36/π² is the exact limit of this
budget, reached only as δ↓0. The "fifth root of the list length" remark is right (R=U^{1/5}).

**Small k (adaptation).**
* The per-k error τ(X) summed over k≤k₀ gives `Uq^{−τ+o(1)}`.
* `J_k≤q^{τ/3}` costs `Uq^{−2τ/3+o(1)}`.
* For non-axis long lines I re-derived the box |c|≤2KU, |l|≤X/K. The area/determinant is 8U. Separation gives
  `J²≤2UX/q^{1+ξ}`, hence `J≪Uq^{−ξ/2}`.
* Each preimage has divisor multiplicity. This all goes through as in GLUE §9.1.

**Inclusion–exclusion, T-sum and Markov.** These match GLUE §9.1. The divided congruence keeps n integral for every d.
I also replayed the length facts in §4:
* `L ≤ 1+` the even-index regular digit sum: 0 violations in 18,093 random units (moduli ≤10⁷).
* Inversion invariance of L: no failures.

## 3. Substance: supply and joining

**The reduction to p>2qU².** For p≤2qU², the metrical bound at p gives `(6/π²+o(1))W(p) ≤ (6(1+2b)/π²+o(1))W(q)`,
which is exactly the target. Bounded-p subsequences are trivial, and q>p is covered. Uniformity follows from the
sequential contradiction.

**The (19) analogue.** U/s≥q^{1.2+δ}≥U^{.48}, so log(U/s)≫log U. The Cauchy argument goes through.

**Slope uniqueness modulo qz.**
* |c|,|l|≤Q for violations, so the cross determinant is ≤2Q²=2q^{2.02}. This is below qz because
  z≥q^{1.12−τ}>2q^{1.02}. The note says only "smaller than qz"; please give the number.
* q divides neither coordinate (otherwise q²≤|cl|).
* (t/q)=(p/q)=(q/p)=−1.
* For s|D: s|a′−pc′ would force (a′c′/s)=(p/s)=(s/p)=χ(s)=1, contradicting (t/s)=−1. Hence D|m. With |m|≤q^{.505}<q^{.51}<D
  this is impossible.
* Replay: 214 planted instances (p chosen in the residue class of a planted short pair, q∈(200,2000), z just above the
  2Q²/q threshold, both signs of c). Results: 0 multi-slope cases, 0 cases with (t/q)≠−1, and 0 primes s with χ(s)=1,
  (t/s)=−1, s|a′−pc′.

**The D and u counts.**
* Squarefreeness of D (needed for (1)) is enforced by the collision bound.
* z≤q^{1.14+τ} and D≤q^{1.3} give zD≤q^{2.45}, so w has ≥q^{.05+δ} room.
* The R-mass ≍4τ=δ/25 explains the `≫_δ`. Multiplicity is bounded (at most about 250 prime factors >q^{.01}).
* X=qzDw is squarefree, R|X and q^{.5−τ}≤R≤q^{.5+τ}. Since p>X, p is a unit.

**Joining.**
* Multiplicity of u↦−p/(qu) mod Y is ≤1+1/(2c), using q∤Y.
* The middle digit is >p/(XY)>2 and integral by CRT. XA≡Y and χ(A)=−1.
* Replay: 1,859 random joins with p>2XY (prime). In every case the word has digits ≥2, its continuant is p, XA≡Y
  (mod p), L(X/X′)=L(X/a), and the word length equals L(p/A). 0 failures.
* W(X)+W(Y) ≤ (1+2b+o(1))W(q).

**Falsification attempts that failed:**
* An adversarial-α test of (1) at small scale. I took α_z equal to the conjugate phase of the inner sum, which maximizes
  |S|, with (R,M,Z,J)∈{(11,1009,3000,40), (13,2003,8000,60), (5,4001,20000,30), (23,1009,5000,100)}. The ratio
  |S|/(ZJ[...]) was ≤0.173. This is weak evidence only, since X^{o(1)} is invisible at this scale.
* Structured choices with R|z and R|j concentrate the R-factor at √R, but they lose more in the pair count than they
  gain.
* Hand checks found no hidden coprimality assumption in (1) or (2). Neither needs (z,X)=1, (j,X)=1 or A_M z≢0.

## 4. Required fixes, by location

1. **§0 STATUS delta.** Give explicit replacement text. It should state that the GLUE (21) `165/(4π²)` clause and
   *both* z128 `39.954/π²` clauses (q≥(log p)^17 unconditional; arbitrary q under GRH) are superseded. The new clause
   needs no GRH, Pólya–Vinogradov or Katz–Deligne. Keep the z86 `≪log(2q)log₂(3q)` order clause. FRONTIER line 614
   quotes the same text and must follow at export.
2. **§0 Scope.** Add the p-only crossovers in the z128 style, so that "no improvement to p-only records" cannot be
   misread:
   * At q=p^{θ+o(1)}, the new bound beats GLUE (11) iff θ<21/(8√e·36)≈0.044226. In particular it is weaker for q a
     fixed power p^θ with θ>0.0443.
   * Under GRH, at q=(log p)^{θ+o(1)}, it beats GLUE (12) iff θ<7/12.
   * No comparison at equality.
3. **§0 Label.** Name the inputs exactly:
   * Weil's Kloosterman bound at squarefree moduli via CRT (Weil–Estermann), the Ramanujan-sum bound, Poisson summation
     and interval completion;
   * the repository inputs GLUE §§9.1 (small-k), 9.3 and 10 (prefix transfer, (19), sieve), z86 WILD §2 and Z68_SIGN
     Lemma 1;
   * the statement that PV and Katz–Deligne (GLUE §11) are not used.

   "Gluing, metrical, small-k lattice and sieve inputs below" is too vague for a PROVED-relative label.
4. **§1 proof.**
   * State the step `(1+Z/M)^{1/2}≤1+(Z/M)^{1/2}` that produces M^{−1/4}.
   * State the v=0 sub-case as a Ramanujan sum (−1, or r−1).
   * State that "otherwise use r" covers r|j and r|j′.
5. **Notation clashes.** These are confusing on a careful read:
   * τ=δ/100 vs τ(X) as the divisor function (the note flags it; better to rename it d(X));
   * J as the j-cutoff vs J as the line multiplicity vs J_k;
   * K as the cell scale vs K_X;
   * z=hl (§§1–2) vs z=Rz′ (§3);
   * a,c in §3's slope `a/c` and `t=ac` vs a=[−Y/g]_X and c in (3).
6. **§3.**
   * Give the cross-determinant bound `|c₁l₂−c₂l₁|≤2q^{2.02}<qz` explicitly.
   * State `z≤q^{1.14+τ}` where `zD≤q^{2.45}` is asserted.
7. **§2 statement of (4).** "Positive fraction" depends on ε, δ, ξ and the ρ lower bound. Say so, since the §4 count
   `≫_{δ,ε}U²` relies on it.

None of these changes the result, its label or the coefficient.

## 5. Labels, scope and screens

* **Label.** PROVED (relative) is appropriate after the item-3 fix. This is a repository record, not a published one,
  so under AGENTS §3 one other-lab hostile review suffices for promotion; this review is one such.
* **Scope.** The coefficient only. There is no change of order, no effective onset, and no ES or length-3
  consequence. The screens F1–F4 are appropriate and correctly negative.
* **Priority.** Not checked, as instructed.

## 6. Replay record

All replays ran in a fresh `mktemp -d` scratch, under `uv run --offline --no-project` with ulimit -v ≤3 GB, one process
each, and each finished in under 90 s. The scripts are not committed, because only this file was authorized; their
content is summarized above. They cover:
* T1: 200 random CRT factorizations of Kloosterman sums;
* T2: 900 completed correlations at six primes;
* T3: four adversarial instances of (1);
* T4: exact-rational exponents of (8) and the b=5/2 balance;
* T5/T5b: natural and 214 planted slope/reciprocity instances;
* T6: 1,859 joins;
* T7: 18,093 checks of the length/even-sum and inversion facts.
