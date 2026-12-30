# Hostile cross-lab review: z133 SOLID (Opus, of Astra work)

Target: `notes/z133/SOLID.md` at `9be5d09a5`. The diff `64dabdfcc..9be5d09a5` contains **no SOLID scripts or data**; the
lane consists of the note alone. Inputs re-read: TENSOR §§1,7–9 at `f0cc18dc8` (the pin cited) and the diff to the
integrated reviewed TENSOR (`79f073293`); DIRECT §§6–7 at `daa9aac62`; KIT §§0–1 at `64dabdfcc`; reviews TENSOR B and
DIRECT C.

## Verdict: **ACCEPT-WITH-FIXES**. Triage **NULL** (agreed). STATUS delta: none (agreed)

There is no CLAIMED proof or disproof of ES, and I found no major flaw, so I sent no alert. Relative to the stated inputs,
the main mechanism is correct. Every live cross incidence lands in the exceptional set E₀ when there is no hit. E₀ is
tiny by the absolute bound (2). Cauchy–Schwarz on E₀ then saturates, which forces the factorial second moments of
**every** cell, including the subcritical low–low list, onto E₀. The quantitative chain closes with large slack except
in the exponent comparisons listed in §3 below, and those hold only asymptotically. All required fixes concern form,
quantifiers and pins.

## 1. Line-by-line checks of the main deductions

**§1 parameters and labels.**
* `M=P₀sr∈(YU,4YU]`, because `QR=(Y/P₀)U`.
* `M≡−1 mod D`, because `P₀aa′=−1`.
* `a′≡−a mod 4`, because `P₀≡1 mod 8` (J₀ even, all factors are 3 mod 8). This is checked.
* `4g₀J | M+1`, so `J|H` and `A=H/j∈ℤ`.
* `A≥YU/(4J)>8Y`, because `log J=O(w log w)=o(w^1.14)`.

**Transfer algebra (hand-checked and replayed).**
* Level 0: `t x₀=p(t+1)/4+A²`, so `(A,x₀)=1` follows from `(A,(t+1)/4)=1` and `A<p`. Since p≡1 mod 8 (all six
  classes mod 840 are 1 mod 8) and t≡3 mod 8, `k₀≡3+4A² mod 8`, which is 3 mod 4.
* Level 1: `16H²≡1 mod M` gives `4g₀(p+4H²B²/g₀)≡F(B)≡0 mod M`. Then `Mx₁=H(p+HB²/g₀)`, `x₁=HV` and `(V,B)|p`. This gives
  `d=(H/g₀)(B,V)=H/g₀`, credit `Gd=H` and debt B.
* Level 2: B|C because B is odd and `m≡−1 mod B`.
* The lock rule "previous debt divides the next credit" matches KIT's `(H,b)→(bs,c)`. A|H holds with `j|J`.
* Minimality is inherited from CHARGE §3 and was **not** re-proved here.

**§2 (2).** I redid the TENSOR §8 absolute count at SOLID's own P₀. Here `J₀=w^1.18` replaces `10⁵w^1.1`, and
`log(P₀/(D₀ρ))=O(w^1.18 log w)=o(log n)`. Each component then sits inside `W Z^{−.115}`:
* small conductors: `W Z^{−1/6+o(1)}`;
* a large active prime: `Y n^{−1/2+o(1)}=W n^{−1/2+o(1)}`;
* smooth conductors: Rankin;
* nonsquarefree B.

The special-bank version reads `Y n^{−1+o(1)}=W n^{−1+o(1)}`. It is absolute, as TENSOR §9 plus DIRECT §7 claim: §7 needs
no ℰ deletion, and the coverage modulo `d_*` holds for every Z-rough `d≤n^55` (with only ψ=1 classes when `f|d`, which is
all that is required).

**§3 activation.**
* t | p+4A² holds iff `M≡−1±2j√−p mod t`.
* The 2τ(J) residues are distinct when 2J<t (replayed).
* Moduli: `Dhtt′≤X^{.016+o(1)}`.
* The splitting twist is ramified at p, which gives the O(L⁶) per-index error (log p = L) and a relative error X^{−.3} at
  R=X^{1+o(1)}.
* Mean `≫τ(J)/(l log Z)=exp((10 log 2−1)w−O(log w))≥exp(5w)`. Events at the same t are disjoint, and pairs at distinct
  t factor, so Var ≤ mean + O(X^{−.3})mean².
* The gcd-failure union `O(τ(J)l/Z)` is an over-count but a valid one: a pair is non-live only if no occurrence exists or
  some occurrence is bad.
* The claimed `O(exp(−.4w))` has huge slack (the proof gives `O(exp(−5w))`).

**§4 (3).**
* The normalized Fourier coefficient of the CRT roots is ∏|cos| over z|P₀ (replayed exactly to 1e−12).
* The average of cos² over units mod z is <1/2 (replayed for z<2000).
* Independence across z holds because `(M/z)^{-1}` is uniform in r modulo P₀′ by CRT. ET with frequency T and Markov work
  with a union over exp(w^1.16) values of d.
* Bad pairs at the trivial bound cost `T^{−.4}(1+M/Y)/ρ`, which needs `.4w^1.17 > 4w^1.14+…` in the high–high case
  (M≈YU⁴). Accumulated discrepancy: `exp(w^1.16−.4w^1.17)=o(ρε^{10}U^{−4})`.
* The Bonferroni truncation at k=w^.06 is `o(ρε^{10})`.
* The diagonal costs X^{−1+o(1)}.
* High–high (3) **is needed**, for S_j at high cells. I checked that it is covered.

**§5 saturation.**
* `S_i≤∑_{Ω}X_i(X_i−1)+√(|E₀|S_i)` is correct.
* `√(|E₀|/W)/λ_i ≤ Z^{−.0575}e^{O(w log w)}φ(h) = o(ε^{10})`.
* Solving the quadratic gives `S_i≤(1+O(ε^{10}))Wλ_i²` (toy-checked).
* Cauchy plus (4) give the matching lower bound, and `∑(L_i−L_j)²=O(ε^{10}W)` follows. The triangle inequality reaches
  same-pool cells via any high cell.
* The diagonal on E₀ is `o(ε^{10}Wλ²)`, so the factorial mass off E₀ is O(ε^{10}).
* Markov with weight `N(N−1)≤λ²L²` gives O(ε⁸) per cell. With `exp(2w^.02)` cells the total is O(ε^7).
* The cutoff costs `4Z^{.1}|E₀|≤4WZ^{−.015}` (special bank: `W n^{−.04+o(1)}`).
* Progressions:
  * The member counts are uniform at Bonferroni order w^.025 (rounding `Z^{w^.025}=o(ρU²)`).
  * Weights vary by a factor of at most 4, so Markov yields O(√ε)/O(√ε).
  * Every rough member is automatically a triple point.

**Equal-log pools.** `λ_low/λ_high=log R/log Q=1+O(w^1.14/e^w)`, so `N′=(1+o(1))N` is justified.

## 2. Challenges and debate

1. **Orientation quantifier (real form defect).** §0 and the §1 bullets say "simultaneously … for each choice of root
   orientation". The proof gives this only for an orientation fixed **before** drawing (as §1 later says): the O(ε) event
   depends on the orientation. "Simultaneously for all 2^{#primes} orientations" is false, since one can take an
   orientation adapted to B. The bullets should read "for each fixed orientation, outside an O(ε) event depending on it,
   simultaneously for all h and classes".
2. **Is the alternative vacuous or contradictory?** Neither.
   * E₀≠∅ is forced, because the live cross mass is positive.
   * The conclusion is heuristically absurd. In a Poisson model with mean λ≍1/(φ(D)l), the second factorial moment
     cannot concentrate on a set of density Z^{−.115}.
   * Even so, no moment ≤2 contradicts it. A third-moment upper bound would: on E₀, `X≈λZ^{.0575}` forces a third
     factorial moment `≈Wλ³Z^{.0575}≫Wλ³`. That count needs roots modulo `P₀ss′s″≈Y^{3/2}`, beyond the interval, where
     the margin T^c is only Y^{o(1)}.
   * I also tried the arithmetic large sieve on the low–low list (moduli ≍Y/U²). It gives `√Y`-type losses, so it is far
     too weak to prevent concentration.
   * §6's gap statement is therefore accurate and honest, and the "useful sufficient test" it names is genuinely hard.
3. **Novelty versus TENSOR (integrated §8, "open sufficient inputs").**
   * TENSOR already notes that `∑I²/∑I≤Z^{1/6−ε}` suffices. SOLID is the saturated converse for its own cross law.
   * What is new is the transfer to a **different, unlaunched** list (low–low), plus class, orientation and progression
     rigidity. This is a modest structural gain.
   * NULL is right. It is not a BARRIER, because it rules out no proof class.
4. **Scope versus DIRECT.**
   * SOLID's earlier supply (launch t∈(L⁸,2L⁸], τ(J) choices of A) is new and is not μ₀ or μ₈. The note says so ("new
     launch rule, not a bound for the old I(B)").
   * The special-bank variant uses only DIRECT §7's absolute exceptional count, not its incidence statement. This is
     consistent.
5. **"Unrestricted minima".** These rest entirely on CHARGE §3 (2) via the size conditions. I did not re-derive them.

## 3. Numerical onsets (replayed; for the record, no effective claim is made)

The thresholds below are the first log w at which each inequality holds:

| inequality | holds from |
|---|---|
| ET Markov: `.35w^1.18>.8w^1.17+w^1.16` | log w≈117 |
| accumulated discrepancy versus U⁴ | log w≈122 |
| Bonferroni at w^.06 | log w≈124 |
| `log P₀=o(log n)` in §2 (`40w^1.18 log w<.5w^1.2`) | log w≈**534** |

The note is numerically vacuous at astronomically large p, consistent with KIT/TENSOR. This is worth one clause.

## 4. Required fixes (by location)

* **§0 Result, §1 bullet 2:** fix the orientation quantifier (Challenge 1).
* **§0 Result:** rewrite "off-diagonal second moment of a much smaller prime-divisor count" as "…of the count of
  low-pool prime divisors (primes `≍√(Y/P₀)/U`)". As written it is ambiguous.
* **§0 Label / pins:** TENSOR is pinned at pre-audit `f0cc18dc8`. Re-pin to the integrated reviewed TENSOR
  (`79f073293`) and recheck.
  * §2 copies the old nonsquarefree cost `O(D₀Y/(P₀Z)+√(YP₀))`. The audited TENSOR adds the per-class rounding term
    `D₀√(Y/P₀)`. That term is harmless here, at `W·√(P₀/Y)/ρ`, but it should be stated.
  * DIRECT §7 cites TENSOR at `4fa180a40`. State the pin used for §9.
* **§0 Label:** add reciprocity (the splitting conditions as characters ramified at p), Chebyshev/Markov and
  Cauchy–Schwarz (elementary). Also note that the GRH input at conductor ≍p is the one with the O(L⁶) error.
* **§3:** optionally state that the proof gives O(exp(−5w)). The O(exp(−.4w)) is correct but loose.
* **§4:** say explicitly that the high–high case of (3) is what bounds S_j for high cells in §5.
* **Scope:** add "numerically vacuous; e.g. §2 needs log w≳530".
* **Review line:** cite this review.

## 5. Coverage pin

Checked:
* SOLID §§0–6 in full, line by line, at `9be5d09a5`.
* TENSOR §§1,7–8 re-read as inputs, including the (7) proof structure and the §8 absolute count. I re-derived the latter
  at SOLID's P₀.
* The TENSOR §9 statement and the DIRECT §§6.1–7 statements and interface, for the special bank.
* The KIT §1 bank statement and lock pattern.

Replays: one process, `ulimit -v 2000000`, each <45 s, scratch `mktemp -d` (`/tmp/tmp.2h0yDpE4UZ`, scripts `t.py`,
`f.py`, sympy via uv):
* level-0 and level-1 lift identities, gcds and credit/debt on 1561 and 1953 toy instances, all passing (40 primes p in the
  hard classes);
* launch residue equivalence and distinctness (320 cases, 0 failures);
* the ∏cos formula for CRT roots, exact;
* mean cos² over units <1/2;
* the saturation quadratic;
* the onset table above.

Not checked:
* CHARGE §3 minimality;
* the CUT §1 / KIT §2 GRH estimates and the Hecke explicit-formula input of TENSOR §3;
* (7) and TENSOR §9 / DIRECT §7 proofs beyond their statements and prior reviews;
* the Hughes machinery and the existence of the banks outcome;
* external GRH/ERH Lean reports;
* any numerical test of (3) or of the concentration itself (infeasible at these scales);
* priority.
