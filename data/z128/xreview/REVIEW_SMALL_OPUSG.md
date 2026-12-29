# Hostile cross-lab review of z128 SMALL (Opus, reviewer G)

Target: `notes/z128/SMALL.md` at `a6e9df6f2` (183 lines). The diff `78d9b4014..a6e9df6f2`, restricted to the lane note,
scripts and data, touches only the note: §0 Extension/STATUS delta and the new §§8–9. The lane has no scripts or data.
Author: Astra. Reviewer: Claude Opus, the other lab. I made no changes to the work.

**Verdict: ACCEPT-WITH-FIXES.** Substance: I found no mathematical gap in the main deductions of §§2–6 and §§8–9. Most
fixes are about form, scope and propagation (§4 below). Triage RECORD is confirmed for `e*(n)` with unrestricted root
(internal record z85 A). This counts as the one other-lab hostile review that AGENTS §3 requires. The prior record is
internal, not published, so a second review is optional; I recommend one for §5 only (§5 below).

## 1. What the strongest theorem says, and why the common power can be this small

The strongest assertion is §9. For every integer n>1 with `R=rad n→∞`, `log(1+e*(n)) ≪ log U·log₂U` at `U=⌈log R⌉`. This
holds unconditionally, with no GRH and no Siegel input. It follows from §8: at a prime `p≡1 (8)` whose least nonresidue
`ℓ` is large, one packet has `log(1+cap) ≪ Z=log U log₂U` and `log(4x−p) ≪ U^51`. For comparison, z85 A had
`(log U)^C`, C unspecified, with root 1 or a prime power.

Why the common power `h` can be that small. Here `log h = log H + O(Z)`, and H comes from §2. That section builds a
Prachar/Adleman–Pomerance–Rumely-type pool. The moduli d are products of `a≍log U` primes in `(z/2,z]` with `z≍Z`, which
gives `≥U^200` products with `log d=O(Z)`. Then a Linnik-range lower bound for primes `t≡1 (d)`, `t≡3 (4)` at
`X₀=D₀^B` holds once the single Landau–Page conductor is kept out of every `4d` by omitting one prime from the pool. A
pigeonhole on `b₀=(t−1)/(2d)` then gives `N=U^55` primes with `(t−1)/2 | H` and `log H≪Z`.

* I checked the counts by hand: `binom(≈5000 log U, 200 log U) ≥ U^200`, `log D₀,log X₀=O(Z)`, and the yield
  `U^200/Z² ≥ U^55`.
* The size is consistent with the divisor bound: `τ(H)≤exp((log2+o(1))log H/log₂H)` allows `U^{O(1)}` primes at
  `log H≍Z`.
* This exactly attains the full-support synchronized barrier `log L ≫ log U log₂U` recorded at FRONTIER 1264/1518 and
  in z81 CAP_ZERO's "scope of this certificate". So the rate is optimal *for this method class*, though it is not a
  lower bound on e*. Nothing here contradicts a recorded barrier.

The earlier obstruction was that z80, z81 I and z85 needed `>Y^{1/2}` synchronized primes for a large sieve over all
characters of the full modulus. SMALL circumvents it with sequential exposure: the correction primes `v_i` are revealed one
at a time, and every character is tested on a single fibre modulo all older primes (§5). That is the genuinely new step,
and I checked it line by line (§2.3).

## 2. Line-by-line checks of the main chain

### 2.1 §3 (switch b)
* **Second moment.** Over integer pairs it is `≤ N B₁² + N² X⁴`. The off-diagonal term is a product of two incomplete
  sums of the nonprincipal Jacobi symbol mod `tt′≤X²`.
* **Exceptional pairs.** Their number is `≤4B₁²/N+4X⁴ = o((B₁/log B₁)²)`, because `B₁=X^5` and `log B₁=O(Z)≪U^{27}`.
* **Sign at `q≡3 (4)`.** The target `(b/q)=+1=−(−1/q)` is met by two primes of the majority q-sign. This is
  unconditional.
* **Sign at `q≡1 (4)`.** Here both signs are needed in `(B₁,2B₁]`, which lies far below q. That needs GRH, as stated.
* **`(p/b)=1`.** It holds because `2X^5<q`.

### 2.2 §4 (correction pool, (2), (3), coverage)
* **(2).** This is a fundamental-lemma sieve at sifting range `U^11` and level `V^{.2}`. The density
  `∏(1−1/(l−1))≍1/log U` is correct.
* **(3) Bonferroni bookkeeping.** At depth `j≈log U` the tail is
  `(V/log V)(log₂U+O(1))^{j+1}/(j+1)! = o(|P|)`, since `|P|≫V/(U³log U)` and `log V=U³`.
* **(3) moduli and characters.** Each d satisfies `d≤exp(O(log²U))`, and `q>U^11` makes d coprime to q. The twisted
  character mod `4dq` has q-part `v↦χ(v²)`. At `q≡3 (4)` the group of squares has odd order, so this q-part has odd order
  >1 and is nonreal. It stays primitive at q, so the inducing primitive character is nonreal too.
* **(3) PNT input.** No exceptional zero can occur, and the classical `x·exp(−c√log x)` bound applies, since the
  conductor has `log=O(U)≪√log V=U^{3/2}`.
* **(3) summing over d.** The total is `exp(O(log²U))·V exp(−c′U^{3/2})`, which is negligible. So (3) is uniform and
  GRH-free at `q≡3 (4)`.
* **Coverage.** `E|(1+χ(v²))/2|² = (1+Re Eχ(v²))/2 ≤ .51`, and `q·.51^{10U} ≤ e^{U(1−6.7)}→0`. Fourier inversion is
  correct.

### 2.3 §5 (the new lemma, (4))
* **Collision estimate.**
  * The class family satisfies `|F| ≥ binom(U^8,U^5)/φ(m₀D_{i−1}) ≥ exp(3U^5 log U − O(U^4)) > V²`.
  * Every nonzero difference has at most `U^5·O(Z)/U³` prime factors above V, so `Σ_{v∈P}C_v ≪ U²Z`.
  * Hence the bad fraction is `≪ U²Z·U³log U/U^9 = o(U^{-3})`.
  * Markov over the `U^42` blocks and a union over `n=O(U)` steps give probability `1−o(1)`.
  * The proof uses only the conditional law of the fresh `v_i`; it needs no independence across blocks. This is correct.
* **High-order case.**
  * Write `v_i−1=2m` with m being `U^11`-rough. Then any component of order >2 has `ord(ξ_{v_i}²) > U^11`.
  * Squaring kills all later components, which have order ≤2. The older components and the `m₀` part are constant on
    F because F is a single class.
  * The arc argument: residues mapped into an arc of length `4U^{-12}` number at most
    `(v−1)(4U^{-12}+1/ord) < V/U^9`. That contradicts the `≥1/C_v ≥ V/U^9` images.
  * So every good block has some t with `‖ξ(t)‖>U^{-17}`. Half the blocks are good, so
    `Σ ≥ (U^42/2)U^{-34} = U^8/2`. This is correct.
  * The note's `2/U^11` is a harmless overestimate of `1/ord`.
* **Quadratic case.**
  * For donors and v both `≡3 (4)`, the old components fix one sign `(t/v_i)` at each of the 100U test primes, and
    reciprocity turns each sign into half the classes mod t.
  * The CRT count is `≤ 2V·2^{-100U}`, because `∏t=exp(O(UZ))≪V`.
  * There are `φ(m₀)2^{i−1}` prescriptions. The union bound over prescriptions, blocks and steps is `o(1)`.
  * The §8 variant has `φ(m₀)≤e^{4U}`. The corrected test length `100(n+U)` still leaves the total exponentially
    small, as stated.
* **Ordering.** The ordering is consistent in both versions:
  * §6: donors → b → T → v's → a → t′ → A.
  * §8: donors → b → T → a → q → v's → A.

  The marginal of A mod `m₀` does not depend on the v's.

### 2.4 §6 (offset, signs, two budgets)
* **(5).** It follows from `|Eξ(A)|=∏|cos πθ_t| ≤ exp(−2Σ‖θ_t‖²) ≤ exp(−U^8)`, using `log cos x ≤ −x²/2`, against a main
  term `≥ 1/(2φ(m₀)φ(D)) = exp(−O(U^4))`.
* **Parity bookkeeping.** All t are `≡3 (4)`, so `A≡(−1)^{|A|} (4)`. The class a therefore fixes the parity.
* **Helper t′.** Its classes are reduced. A 2-adic lift with representative `>X` makes `t′>X`, hence distinct from the
  donors, and Linnik gives `t′<q`.
* **Signs checked by hand.**
  * `qa ≡ 1 (4)`, hence `t′≡3 (4)`.
  * `(t′/b) = (−1/b)(p/b)(q/b)(a/b) = 1·1·(−(−1/q))·(−1)^{|A|} = −1`.
  * `b ∥ x` via `4x≡b (b²)`.
  * `D|x`, and `x` is odd since `k≡3 (8)`, `p≡1 (8)`.
  * (6) follows from `4x≡p` at the primes of k.
* **Funded budget.** It uses exponent ranges `{−1,1}` or `{0,2}`, which lie inside the signed box. The q-residues cover
  the `(−1/q)` coset.
* **Capped budget.**
  * h is odd, and `h/((t−1)/2)` is odd. So `w ≡ −1 mod k` by Euler's criterion and CRT.
  * At every prime of w, `v_l(y)=v_l(x)`. The denominator exponent `h e_W − v_l(x)` is even because
    `e_W≡v_l(x) (2)`.
  * The cap is `≤ 3h/2`, rad r divides y, and `(r,2p)=1`.
* **The packet identity** `1/x+k/(px(1+w))+kw/(px(1+w)) = 4/p` is correct.
* **Size.** `log k ≤ U + U^50·O(Z) ≪ U^51`.

### 2.5 §8 (pivot change, all ℓ, unconditional)
* **Choice of q.** q is chosen by Linnik after a. It is `≡3 (4)`, `>ℓ`, `≠p` (two representatives), and coprime to M.
* **Valuations of x.** `bℓ ∥ x` and `(x,M)=1` follow from (8). `log m₀ ≤ 3U+O(Z) ≤ 4U`.
* **Reciprocity.** `(l/k) = (k/l)(−1/l) = (−k/l) = (p/l)` for `l|x`, valid since `(k−1)/2` is odd.
* **Signs at q.**
  * `(ℓ/k)=−1` and `(b/k)=+1`.
  * `(ℓ/t)` is constant and `(b/t)=−1` on T, and `|S|` is even. Hence `(ℓ/q)=−1` and `(b/q)=+1`.
* **Removals.** Removing ℓ (if needed) fixes the q-sign and makes the t-signs uniform. Removing b (if needed) flips all
  t-signs and leaves q unchanged. Both factors are exact in x, so the parity condition holds on the used primes.
* **Inputs.** (3) needs only `q≡3 (4)`, so §8 is GRH-free for every class of ℓ. (7) puts the donors, r and s below ℓ,
  so they are all residues.

### 2.6 §9 (scaling)
* **Mordell case.** For `p≢1 (8)` Mordell gives cap 0.
* **Scaling.** Scaling by `n/p` keeps `den z = r²` and `rad r | y`, because the root is coprime to n.
* **Large ℓ.** Case (7) has root support in x, which is coprime to R via `M=R`.
* **Small ℓ.** In the small-ℓ case, z81 Cor. P gives cap `≤13(q−1)/4`, `q≪ℓ^L`, and offset `≤qF_a≪ℓ^{L+12}`. Both
  are `exp(O(Z))`. The bounded-p fallback has cap `O(q₀)`, which is bounded.
* **GRH branch.** It uses only LLS (`ℓ≤(log p)²`), §8 with `M=1` at scale `log ℓ = O(log₂R)`, and `k=exp(O((log₂p)^51))<p`,
  so x<p. That gives coprimality.
* **Conclusion.** The case split covers all n with R large, including bounded p.

**Hidden dependencies.** None found. The unconditional chain uses:
* Gallagher (G) with Landau–Page, used exactly as in BANK §3 with the exceptional conductor avoided rather than
  sign-handled;
* Linnik, BV, the fundamental-lemma sieve, Mertens, the classical zero-free region, reciprocity, Dirichlet;
* CRTWIND L4 (elementary; first version only) and z81 Cor. P (twice reviewed; §9 only).

It uses no Siegel, no GRH, no z85 Lemma S and no unreviewed internal transfer. GRH enters only:
1. through the `q=ℓ≡1 (4)` variant (§3 switch and real χ in (3));
2. through LLS in the `U=log₂R` scale.

## 3. Independent replay

These are hand checks of all the asymptotic inequalities listed above. There is also a toy exact replay of the §6 and §8
*algebra*:
* scratch: `mktemp -d` → `/tmp/tmp.9RH95cTnZw/toy.py`, 111 lines, sha256 `971303a0…454ff`;
* engine: Python with sympy via `uv`, `ulimit -v 2000000`, single process, under 90 s.

**§6 toy.** The script draws random `p≡1 (8)` in `[10^5,3·10^6)` with least `3 mod 4` nonresidue `q≥11`. It picks b, a
subset A and t′ by the exact congruences `qat′≡3 (8)` and `qat′≡−p+b (b²)`. It asserts:
* `t′≡3 (4)` and `(t′/b)=(b/t′)=−1`;
* x odd and `b∥x`;
* the signs (6) of G.

Toy instances with `(p/t′)≠1` were skipped (60), because the real proof has `t′<q`. On 40 instances where the primes of x
happened to cover −1 mod q, the script also asserts:
* `w≡−1 mod k`, via `pow`;
* W is supported on x;
* even denominator exponents;
* `cap ≤ 3h/2`.

**§8 toy.** The script uses random p in `[10^5,10^6)` with `ℓ≥7`. The donors are residue primes `3 mod 4` with
constant `(ℓ/t)`, and an even subset is drawn. q comes from the exact (8) progression. It asserts on 25 instances:
* `bℓ∥x`;
* `(l/k)=(p/l)` for every `l|x`;
* `(ℓ/q)=−1` and `(b/q)=+1`;
* the removal rule yields (6).

All assertions passed. Output: `{'s6': 40, 's8': 0, 'nocover': 70, 'skip_tp': 60, 'fewdon': 5}`. The toy has no
correction primes, so coverage of −1 is expected to fail often. It is not a test of §4.

**Not checked.**
* The analytic estimates were checked by hand only. There was no numerical test of (3)–(5) or of the §5 lemma, since
  that is impossible at these scales.
* Gallagher/H4 Lemma 7b provenance: I took BANK §3's use as given and did not re-derive it.
* LLS Cor. 1.1 and the Lean GRH artefact.
* Effectivity and onset.
* Older sections were not re-reviewed except as cited.

## 4. Required fixes (by location)
1. **§0 Result, Extension and Label (form).** The headline is §§8–9, but §0 leads with the q-pivot and GRH-ℓ variant.
   Restate §0 Result as: §9 (all n, `U=log R`, unconditional; `U=log₂R` rel. GRH via LLS only) and §8 (`U=log ℓ`
   unconditional). Then say plainly that the `q=ℓ≡1 (4)` GRH alternative of §§1–7 is superseded in cap, offset and scale
   by §8. It keeps only the pivot being the nonresidue itself. Separately, the label should state that the unconditional
   chain uses no Siegel input.
2. **§7, "Here q=ℓ without GRH only when ℓ≡3 (4)".** Add a pointer that §8 removes the need for `q=ℓ`. Otherwise the
   sentence reads as a live limitation.
3. **§0 STATUS delta (AGENTS §3, replace rather than add).**
   * Rewrite the lead of STATUS §1B line 91 (z85 RECORD) so that the `e*(n)` rate reads `log(1+e*) ≪ log U·log₂U`
     (z128 SMALL §9). z85 A is retained only for root 1 or prime power.
   * Scope line 93's Chowla clauses (`each C>2`, `O_J((log U log₂U)²)`) explicitly to prime-power or root-1 packets. For
     unrestricted root they are now beaten unconditionally.
   * Update STATUS §2 item 6 ("polylog pointwise log-cap for some absolute exponent without Chowla").
4. **FRONTIER 1263–1264 and 1518 (consistency).** Record that the full-support synchronized barrier
   `log L ≫ log U·log₂U` is now **attained** (SMALL §§2,9), so it is sharp for that class. Note that the large-sieve
   `Y^{1/2}` supply requirement of z80, z81 I and z85 is bypassed by sequential exposure (§5).
5. **§9, small-ℓ branch.** The z81 P root is a power of `ℓ<p`, hence coprime to R. The condition `p>2exp(C₁Z)` and the
   `q₀` fallback are therefore not needed for coprimality; they are only needed if `x<p` is wanted. Either simplify, or
   say why they are there. This is harmless, not an error.
6. **§0 Review line.** Cite this file, mark the result "cross-review owed" until the export, and propagate on promotion.

**Recommended, not required.**
* §2: cite the classical antecedents of the synchronized pool, Prachar (1955) and Adleman–Pomerance–Rumely (1983,
  Thm 3), for provenance.
* §4: state in one line that `q>U^11` makes every d coprime to q, and that the primitive inducing character keeps the
  nonreal q-part.
* §5.1: the arc bound term should read `1/ord(ξ_{v_i}²)<U^{-11}`.

## 5. Falsifiers, labels and scope
* **Screens.** F1–F4 are applied correctly. `k≡3 (8)` means no numerator-8 claim. No integral triple, ★ or López line
  is asserted.
* **Scope statements.** They are accurate: no bounded cap, no root-support bound, and an offset that is not below p
  unconditionally in §6 or in §8 for large ℓ.
* **Labels.** "PROVED rel." is correct for §§1–6, 8 and 9 (first scale). The GRH items are correctly labelled relative to
  the Lean-checked GRH (unrefereed).
* **Possible falsifiers I tested and rejected.**
  * Real-character leakage in (3) at `q≡3 (4)`: none.
  * An exceptional conductor dividing 4d in §2: excluded before d is chosen.
  * Parity of the denominator exponents: correct.
  * The `(t′/b)` and `(ℓ/q)`, `(b/q)` sign identities: replayed.
  * The §5.2 union bound with the enlarged `m₀` of §8: holds.
  * Selection order versus independence: correct.
* **Second review.** Because §5's sequential-exposure lemma is new and carries the whole improvement, I recommend that a
  second reader re-derive §5.1–5.2 before the FRONTIER barrier text is rewritten.

**Triage:** RECORD (internal comparison only; no priority claim). STATUS delta as in fix 3.
