> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

# Cross-lab review: z120 `SYNTHETIC.md` §§10–16 (R2 capped packet, literal-budget circuit test)

**Reviewer:** Opus, independent and hostile. I only inspected; nothing was edited.
**Pin:** `4e3cc6b047020fe0d9c099e9e07c006f458b6d96` (worktree HEAD verified equal).
**Scope:** `notes/z120/SYNTHETIC.md` §0 (the R2 lines and the STATUS delta) and §§10–16. From the first half I used only the §7.2–7.3 selector and hidden-subgroup lemma, as an interface, plus the §8 rows. Sources read: `notes/z85/CAP.md` in full (Lemma S, §4 shortening, B), `H4_NOT_POLYLOG.md` (G0)/(G1), `notes/z81/CAP_ZERO.md` (P, its counterpart, §41/§59 barriers), the PC/FC definitions in `notes/z84/SUMPROD_EXPAND.md`, the STATUS §1B rows (lines 28, 89), FRONTIER line 1261, `scripts/z120_synthetic.py`.

## Verdicts

| Item | Verdict | Severity of findings |
|---|---|---|
| **Theorem P** (§§10–13), proposed RECORD | **ACCEPT-WITH-FIXES**, relative to the inherited interfaces | local and cosmetic only; no gap found |
| §13 optional two-prime variant | ACCEPT (sketch level) | cosmetic |
| §14 projected gain, statements 1–2 (finite) | ACCEPT | — |
| §14 pre-projection price `≥Q/(2H)` (literal budget `>Q/2`) | ACCEPT, relative to the §7.3 lemma (first-half interface) | cosmetic |
| §0 STATUS delta | **ACCEPT-WITH-FIXES** | local wording/scope; consistency duty |
| **Theorem L** (§15, circuit rounding) | **ACCEPT** | cosmetic scope sentence |
| §15 certificates table, §13 carrier replay | CERTIFIED replay confirmed independently | — |
| §16 theorem (long hits from triples) | ACCEPT-WITH-FIXES | cosmetic |

I found nothing fatal.

## 1. Theorem P: derivation checked line by line

**Packet algebra (§10).** With `x=K`, `y=pK(1+s^H)/m` and `z=y/s^H`:

`1/K + m/(pK(1+s^H))·(1+s^H) = (p+m)/(pK) = 4/p`.

For every prime `v|s`: `v∤p`, `v∤m` (since `m|s^H+1`) and `v∤1+s^H`. Hence `v_v(y)=v_v(K)=1`, the reduced denominator of z is exactly `s^{H−1}=r²`, and `rad r=s|y`. This holds with `(s,K/s)=1` and `H` odd, as stated. ✓

**Quadratic consistency (§13).** I recomputed it from scratch:
- `(s/m₀) = (s/t)·∏(s/d) = (−1)·(−1)^k = −1`, using `t≡3 (4)`, `s≡−1 (t)` and k even.
- Jacobi reciprocity with `m₀≡3 (4)` gives `(−m₀/s)=−1`.
- On the event `S≡a (Q)`, `(−m₀/Q)=(p/Q)=−1`. Therefore `η_B(−m₀)=+1`, i.e. `η_B(S)=η_B(t)`.
- The target `−p/t mod B` has `η_B = (p/B)η_B(t) = η_B(t)` because `(B/p)=+1` and `p≡1 (4)`.

So the B-quadratic constraint is automatically consistent. The three-way B selection (`b₁`, `b₂` or `b₁b₂`, with t fixed accordingly) is exactly what makes `(B/p)=+1` available without any estimate for characters at p. This is also the only place where `(Q/p)=−1` is used. The argument would not work symmetrically for `(Q/p)=+1`, which is consistent with the hypothesis.

**Reciprocity cut.** For `d≡3 (4)` and `B≡1 (4)`: `(s/d)=(−1/Q)·η_Q(d)·η_B(d)`. So `η_B=±η_Q` on `T_i′`, and on the support `η_B(S)=η_Q(S)` (k even).

**Main term in (19).** Write the Fourier expansion over `ψ_Q⊗ψ_B`. The `ψ_B=1` terms sum exactly to `φ(Q)Pr(S≡a)`. The `ψ_B=η_B` terms reduce, by the identity above, to `η_Q(a)η_B(target)φ(Q)Pr(S≡a) = φ(Q)Pr(S≡a)`. So the main term is `2Pr(S≡a)/φ(B)` with **no estimate on pure-Q characters**. That is the point of the construction, and it is correct.

**Error term in (19).** Take `ψ_B∉{1,η_B}`. Then `ψ` and `ψη_Qη_B` both have a nonprincipal `b_l` component, so (17) applies to both. The relative mean on `T_i′` is at most `PX^{−ρ}/(.4P)≤3X^{−ρ}`, and `|T_i′|≥P/2−PX^{−ρ}/2`.
- Cycle-expansion bound: each term is at most `(3X^{−ρ})^{n−u}N^{−u/2}`, with at most `n^u` terms. Here `n/√N≈U·X^{−1/4−γ}≪X^{−ρ}`, which gives `≤X^{−ρn/2}`. ✓
- Overall: `X^{−ρk/2} ≤ Q^{−ρJD/140} ≤ V^{−7}` (using `J>1000/ρ`). The main term is `≫2^{−k−J}Q^{−J}/V² = V^{−2−o(1)}`, using `D>1000(J+E+1)/γ` and `k≪U/log X`. ✓

**Fibre lemma (14).**
- The starting density is `≥1/(Q−1)`.
- Each restriction multiplies the density by at least `R^{−w}(P/j)^w ≥ X^{.3w}`, and the density stays `≤1` relative to `binom(P,k−w)`. So the total number of deletions is at most `U/(.3 log X)`, which is less than `j/2` for `D>240`. ✓
- The bound is measured against the original P. This is what makes `binom(|T_i′|,k_i)≤binom(P,k_i)` legitimate in (18). ✓

**Survival (15).**
- `E Z² ≤ 2^{−2k_i}·E_{F,F′}2^{|F∩F′|} = 2^{−2k_i}·E_F Σ_{W⊆F}Pr(W⊆F′) ≤ 2^{−2k_i}(1+1/R)^{k_i}`. ✓
- Chebyshev gives an exceptional fraction `O(U/X^{1/8})=o(1/U)` because A is large. ✓
- The moduli are at most `(2X)^{2j}=V^{1/15}`. The relative progression error is `O(M₀V^{1/15}/V)`, and `M₀≤4Q^{2E}` is negligible against `V=Q^D`. ✓
- Transfer to primes needs a prime proportion `≫1/log V` in the class (16), which (G) supplies. ✓
- Survival is applied per block with a union bound, not as a second moment on the product. This is correctly flagged in the note.

**Bad characters (§12).**
- l-fold large sieve: `≪Y²(lX^{2ρ}/P)^l ≤ Y^{1−4γ+4ρ+o(1)}·X^{O(1)} ≪ Y^{1−γ}`, because `X^{O(1)}=Y^{o(1)}`. ✓
- Probability of a hit with one b: `(QV)^{1−γ}M₀ log V/V → 0`. With both b's: `(QV²)^{1−γ}(M₀ log V/V)² → 0`. ✓
- Conductors are at most `2QV` and `8QV²`. The donors are below Q, so there are no imprimitive corrections. ✓

**Lift (§13).**
- `F_l≡1−s (s²)` gives `m_i≡m₀(1−is)`, so exactly one `i mod v` fails at each `v|s`. With `v>3`, at most three primes and four options, some i survives. ✓
- `F_l≡1 (4)` in both parities of s (`l≡1 (4)`). ✓
- The `F_l` are pairwise coprime: a common prime forces `s≡−1` there, hence `π|5,13` and so on. ✓
- `t∤F_l` because `F_l(−1)=l`. ✓
- `p∤F_l`: a nonresidue at `p≡1 (8)` has `v₂(ord)≥3`, but `v₂(2l)=1`. ✓
- `(m,p)=1`: p is excluded as donor, t and b. ✓
- Sizes: `log m ≤ (E + JD/30 + 35(2D+1))U`. ✓

**Uniformity in p.** I checked every place where p enters: the exclusions, the class `ta≡−p (Q)`, and the uncontrolled signs `(b_i/p)`. No estimate depends on p. The claim "uniform in p, no `Q<p`" is correct.

**Consistency with barriers.**
- The z81 P counterpart's lower bound `cap ≥ c log log s` is for one-carrier certificates `d=Ks^h` at a prescribed s. P uses `s=QB` with B free, and its cap `exp((log log Q)^C)` exceeds that bound anyway.
- The z81 §41 counting barrier (`log h ≫ log U log₂U`) is respected: P needs `τ(H) ≥ k ≫ U/log U`.

**Inherited, not re-verified (reliance only):**
- z85 Lemma S together with its Proposition D dispersion (Heath-Brown identity, rational-function Weil). These are internally reviewed in z85 only.
- (G0)/(G1) with their parameter and provenance qualifications, and the exceptional-conductor bookkeeping as an interface.
- Linnik's theorem, the primitive multiplicative large sieve, PNT.

## 2. §14

- **Statement 1** (map to G): the hit is `(H,H,H)−0`, since `s^H≡−1 (m)`. ✓
- **Statement 2** (literal box): `−s≡1 (t)` and `(−s)^H=1`, so `−s∈N`. Also `−1∉N`, so Z is preserved and G/N surjects onto `(ℤ/t)^×`. ✓
- **Price lower bound.** A (9)-test at composite m pushes forward to the prime `t≡3 (4)`. Digit orders divide upstairs, `|π_tL₀|≤|L₀|`, legality is preserved, and Z injects. At t every hit obeys `(−1)^{e_b}Q^{e_Q−e_b}=−1`. If `ord_tQ>4H`, this forces `e_Q=e_b` odd. Then the order is at least `ord_tQ/|e_Q|>Q/H`, and (11) gives `≥Q/(2H)` (`>Q/2` at unit budget). ✓
- **Hypothesis.** `4H<Q` holds because `log H≪(log log Q)^C=o(log Q)`. The text states `Q>4H` "eventually" but does not say why. Cosmetic.

## 3. Theorem L (§15)

**Algebra.** `ζ_i=i^{b_i+2y_i}` turns (20) into `v·y≡(b·v)/2 (2)`. A minimal bad dependence is a mod-2 circuit by the complement argument. `u=½Σε_v v` is integral, `Φ(u)²=1`, and `b·u≡Σ(b·v)/2` is odd for every signing. So `Φ(u)=−1` needs **q prime** (unique element of order 2) and **`q≡3 (4)`**. ✓

**Rounding.**
- Requests `k_i=d_i/2−1` per row with the graphic-matroid Rado condition `d≤2m+2a−2` on connected unions. ✓
- Proper-subset case: the restriction-rank argument gives at least `m−a` outside occurrences, so `d≤2m+a`, enough for `a≥2` and, by evenness, for `a=1`. ✓
- Full-circuit case: `d≤m+2+2a`, enough for `m≥4` and, by evenness, `m=3`. `m=2`, `a=1`, `d=6` is the double-`3e_i` pair, handled directly and impossible inside a larger circuit. `m=1` is trivial. ✓
- The rerouting step keeps the forest and strictly reduces the excess: the edge chosen has its far end outside w's branch, so `x≠w` and no parallel edge can arise. ✓

**Independent control (my own code, `/tmp` scratch).** I brute-forced all `2^k` signings on random mod-2 circuits of columns with `‖v‖₁≤3`:
- N=5: 1,358 circuits with k≤6;
- N=4: 37,471 grown circuits with k=2..5 (about 9–10k each).

There was no failure to reach `‖u‖∞≤1`.

**Scope.** As stated, L is correct. The theorem sentence should carry "q prime, `q≡3 (4)`, `(q,px)=1`". The last condition is automatic for `q=4x−p`, and it is what turns u into a §1 completion. Rows 2–3 of the table use columns of norm 5 and 4. They illustrate the extended rounding with supplied pairs, not L itself; the note already says this.

**§15 table and the nonnecessity example.** I recomputed independently:
- every column has value 1;
- the listed pairs cancel;
- the u's are `(1,0,1)`, `(0,1,−1,−1)`, `(1,1,0,1)`, each with `Φ(u)≡−1`;
- the x values are `50, 636, 16640`.

For `2521, q=31`: `29≡−2`, `ord 2=5`, and no nonzero relation of norm ≤3 exists. ✓

## 4. §16

**Triangle chain.**
- Each vertex has 3 letters and the vertex columns sum to 0 mod 2 (n even). The right-hand sum is 3. ✓
- The signing (+A, −B, balanced C) leaves one internal edge per triangle; balanced C-signs give `binom(n,n/2)` distinct words. ✓
- Parametrization: `ab=(z−ℓ_{i−1}−ℓ_i)/2` is valid since h is odd. ✓
- The dependent-w argument (rational vertex weights, a missed triangle has zero weights, integrality propagates along the connected graph) is correct.

**Independent control.** On a model with `q=10⁹+7`, n=2 and 3 seeds, I enumerated all `3⁹` words:
- vertex products are all 1;
- the minimum hit support is exactly n=2 (6 words);
- every hit uses an internal edge in each triangle;
- the vertex-column rank is 3n for n=2,4,6,10.

**Analytic part.**
- `p≡4RT (q)` gives (22) with `w=v+c·1` and `‖w‖∞≤2`.
- The `c=1` tail is `ab²` with `ab|T`.
- The large-pair count is `≪X log X(q^{−.1}+log X/q)`, and `2·3^l=q^{.0045}` still leaves `o(X/log P)`.
- (G) at modulus `840Rq≤Z₀`, with exceptional primes avoided, gives `≫P/(R log P)` primes.
- `|S|≤2^{l+1}q^{.01}` gives `|S|²<q−1`, so FC and PC both fail by their definitions. ✓

## 5. Required fixes

**F1 (local, STATUS delta; consistency duty).** Replace the delta with precise scope:
- "at primes `p≡1 (8)` (containing the six hard classes), for every sufficiently large prime Q with `(Q/p)=−1`, in particular the least nonresidue";
- "`log(4x−p)≪U` and `log s≪U`, root `s^{(H−1)/2}` with `s=Qb` or `Qbc`";
- "rel. z85 Lemma S *and its inputs* (Prop. D: Heath-Brown, rational-function Weil, primitive large sieve, (G)), (G), Linnik, primitive large sieve, PNT, reciprocity";
- "no effectivity or onset claimed".

z85 B's GRH clause "`4x−p≤q^{O(1)}`" (STATUS line 89, FRONTIER line 1261, WAVES z85 line) is now unconditional, so it should be retired as superseded. The delta's "keep … GRH refinement separate" should refer only to A's `U=log₂R` clause. The STATUS summary line 28 ("allowing a composite root") should become "≤3 root primes".

**F2 (cosmetic, §11).** "We decreased γ" should read: apply Lemma S with `γ_S` and set `γ=γ_S/3`. Note that `d≡3 (4)` comes from its class `τ∈{3,7} (8)`.

**F3 (local, §12).** Spell out the Linnik tag step:
- tag prime `ℓ∈(Q⁴,2Q⁴)`, `ℓ∤4Q`;
- Linnik modulo `4Qℓ` for each nonzero residue mod ℓ gives `≥ℓ−1` distinct primes `≤(8Q⁵)^{L_Lin}≤Q^E`;
- `t>Q³` follows by counting.

The same applies to §16's planted primes.

**F4 (cosmetic, §14).** Add "`H=Q^{o(1)}` since `log H≪(log log Q)^C`" where `ord_tQ>Q>4H` is used. Also say that the composite-m comparison is a functorial push to the prime `t≡3 (4)` and depends on the §7.3 lemma.

**F5 (cosmetic, §10).** Change "no estimate on any character of conductor Q" to "no estimate on characters whose only nonprincipal component is at Q". (17) does involve conductors divisible by Q.

**F6 (cosmetic, §11).** Either explain the `O(V^{−1/2})` term or drop it. State the progression error as relative `O(M₀(2X)^{2j}/V)`.

**F7 (cosmetic, §16).** In the `O(l/h)` step, say the probability is at most `gcd(c,h)/h≤|c|/h` (h may have small factors). In the dependent-w step, say the labels are exactly the parametrized ones.

**F8 (cosmetic, notation).** Several symbols are reused across sections:
- E: enlargement (§5), Linnik multiplier (§11), reduced subset (§7);
- D: constant, box and product;
- P: block size (§11) vs prime range (§16);
- H: the odd exponent vs `G²` (§1);
- M: the theorem's exponent vs `q−1` (§1);
- N: subgroup (§14) vs digit count (§2).

"R2" is undefined.

## 6. Residual uncertainty and skipped parts

- I did not independently re-derive z85 Lemma S, Proposition D, the (G0)/(G1) constants and qualifications, or Linnik. Theorem P is PROVED only relative to these. Lemma S and Proposition D are themselves internally reviewed only.
- Priority against the literature was not checked, as the RECORD gate requires.
- §7.3 (the hidden-subgroup lemma) and §§1–9 belong to the other reviewer. I used §7.3 as an interface.
- The manuscript claims were not consulted; R2 does not depend on them.
- The z84 PC/FC sharpness was taken from that note's statement.
- The script replays ran under `ulimit -v 1800000` in under 1 s: `scripts/z120_synthetic.py` ran entirely green, including `replay_carrier` (first legal adjustment at i=3, cap 12707) and `replay_circuits`.
- My independent carrier check used exact `Fraction` arithmetic on `s^{25415}` and confirmed:
  - p is in the both-nonresidue branch (`(b/p)=(c/p)=−1`, `B=bc`);
  - `ord₄₃5=42`;
  - non-exactness at 5, 17, 173 for i=0,1,2;
  - the identity holds and the denominator is exactly `s^{H−1}`.

My overall assessment is that Theorem P is a correct and clever unconditional improvement of z85 B's window, from `U²/log U` to `U` with ≤3 root primes, relative to the stated inputs. It is eligible for promotion after F1, as a scoped capped relaxation: not bounded cap and not ES.
