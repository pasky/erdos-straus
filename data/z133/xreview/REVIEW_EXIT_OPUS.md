# Hostile cross-lab review: z133 EXIT at `e87f2450f` (Opus)

Reviewed: `git show e87f2450f:notes/z133/EXIT.md` (177 lines). The EXIT commit adds only this note: no scripts or
data for EXIT in `64dabdfcc..e87f2450f`. Dependencies were read only at their interfaces: FALL §8 at `8e5b3c8a8` (and
its diff to `main`), BLIND §1 Theorem A, z99 ENDPOINT/LIT_UPDATE §1 (status of GRH/abc inputs).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–6. There is one substantive framing defect
(F1): the abc "coupling" adds no payment criterion. There are also small form and scope fixes. The note does not claim
ES, and I make no CLAIMED-proof alert.
**Triage:** I agree with the note: NULL for STATUS (§§1–5), and §6 METHOD-CX, which takes one FRONTIER §6 line
merged with the z84 WORD_SIGN/BUDGET_MULTI bank-sublist line if the root cause matches. STATUS delta: none.

## 1. What I checked, line by line

**§1, payment identities.** These hold. Type II: with `a|x` and `a≡−1 (k)`, we get
`1/(pxj)+1/(pGj)=(1+a)/(pxj)=k/(px)`. Type I: with `pa≡−1 (k)`, we get `1/(pxj)+1/(Gj)=(1+pa)/(pxj)`. For the complement
map, `d≡−Z (k)` gives `a=Z/d≡−1`. The step "miss ⇒ U_i ⊄ stab" is right because `1∈S` gives `H⊆S`. The class
`−Z_i∈U_i` follows from `Z_i≡−1 (t_i)` and `(−Z_i/q)=(−1/q)(Z_i/q)=+1` for `q≡3 (4)`. Directness holds: `t_i q≡3 (4)`
and `k_i≪L^2.9<p`.

**§2, bounded packets.** All of the following check:
* Compactness along a subsequence with limit digits P and b frozen.
* e≥11, since p is a square mod 3, 5 and 7.
* The common t-class mod `lcm(4b,e)`: avoiding −P and being a nonsquare at e is always possible.
* The σ-refinement dichotomy, which is needed because the signs `(P/r)` of a profinite point are arbitrary.
* `(e_i/t_i)=η_i`, so `c_i=−P/(4e_i)` is a square mod t_i, so `r_i s_i` with both symbols −σ can hit it.
* `(−P/t_i | r)=(P/r)(t_i/r)=σ·(−σ)=−1`, giving (3) at r and `(r/q)=(q/r)=−1`.
* `(e/q)=(−q/e)` for `q≡3 (4)`, both cases e mod 4, and `(P/t | e)=(−1)(−1)=+1`.
* Hence `(D_i/q)=1`, `Z_i≡−1 (t_i)` and `(Z_i/q)=(p/q)=−1`.
* (3) at the primes of 4b and e, from avoiding −P.
* v≡3 (4), and v is a unit mod M.

The construction is ineffective, as the note says.

**§3, supply.** The level budget is right: `Σ_{d≤L^.4}√Q·L = L^2.85`, against a main term `L^2.9/log L`. Every
`χ·(·/p)` is nonprincipal and has conductor ≤ `Mdp`. The smooth explicit formula gives `O(√Q log cond)`. The remark
that the unsmoothed `√Q log²` fails is correct: `L^3.45 > L^2.9`. The lower linear sieve applies since
`s=.40/.17>2`. The condition `(q−1)/2` odd holds, and (3) covers r|M. The count `≫L^2.9/(log L)²` follows.

**§3, cost of a miss.**
* Projection: if `π_q(H)⊇` squares, then raising to `φ(t)` gives `U_i⊆H`, because `((q−1)/2,φ(t))=1` (t is bounded
  and `P⁻>L^.17`). A subgroup of the cyclic group of order 2h, h odd, contains the squares iff its index divides 2.
  Otherwise the index has an odd prime factor `≥P⁻(h)>L^.17`.
* (4): `Y/m + √Y log²(qY) = L^.99+L^.58+o(1) = o(L)`. This is an upper bound over *all* primes ≤ Y in `π_q(H)`.
* (5), Kneser blocks: `Y²=L^2.32<q`, so the pair products are distinct mod k. The intersection average
  `Σ_h|hS∩S|=|S|²` gives some `|S∪hS|≥3|S|/2` while `|S|<N/2`, so a block takes `O(log|G|)` primes and there are
  `≫s/log|G|` blocks. Kneser with the stabilizer of the *full* divisor-class set of Z gives
  `|G|≥|H|+Σ(|A_jH|−|H|)`. With `|H|≤N/4`, each block gives `≥N/4`. With `|H|>N/4`, each outlier `{1,r}` gives `|H|`.
  Both cases give `s³≪|G|log|G|`, so `s log Y ≪ L^.97(log L)^{4/3}=o(L)`.
* (6) follows. I re-derived all of this by hand and found no gap.

**§4, the abc step.**
* Belyi-type f: the scaling and the `z^a(1−z)^{b−a}` steps keep the critical values in the tracked set and shrink it.
  `deg rad f(f−1) = 2n−(n−1) = n+1`.
* `gcd(A,C)` is bounded: `F(p,q)≡a_n p^n (q)`.
* `|A|≍p^n` because `q=p^{o(1)}`.
* `rad(AC(A−C)) ≪ q·p^{n+1−J}·∏rad(p+t_iq)`, from the homogenized factorization.
* abc at fixed ε then gives (2) via (6). The deduction is correct.

**§5.**
* At `p≡1 (5)`, `x_{5q}≡p/4≡−1 (5)`. At `p≡−1 (5)`, the target `−1/p` is `1 (5)` and a square mod q. In both cases
  the subgroup is `U`.
* `(5q/p)=−1`, and `φ(t)∈{1,4}` is coprime to the odd number `(q−1)/2`.
* Singleton spacing gives `s²≪(q+Y)log q`. Pairs with multiplicity `≤1+Y²/q` give `s³≪(q+Y²)log q`.
* `gcd(x_q,x_{5q})=1` and `x_q+q=x_{5q}`, so abc gives (7). Correct.

**§6.** The pieces check as follows.
* (8) is consistent: `CWV≡C·1·β/(4C)=β/4≡X`.
* `W≡1`, since the exponents ±j cancel.
* The positive-index subset sums cover `[0,N(N+1)/2]⊇[0,h)`, so every square is represented. `−X≡−β/4` is a square,
  so the II payment exists, with full credit, and `b|C|X`.
* The W primes are positive: `(p/w)=(−q/w)=(w/q)=+1` by reciprocity with `q≡3 (4)`. The note asserts this but does not
  derive it.
* (9), case s+t=0: target −1 occurs only at `S=1, s=0`, and −1 is a nonsquare mod q. The other targets are fixed
  negative rationals ≠ ±1. Their orders go to infinity. The generator-uniformity argument with
  `O(η)+O(τ(d)/φ(d))` works, followed by a union bound over the `O_C(1)` targets.
* (9), case s+t≠0: at most 2 values of β per (w, target). BLIND Theorem A leaves measure `≥1−2/D_q≥3/4` at q. Hence
  there is a nonsquare β avoiding `O_C(ηq)` classes.
* Lower sieve: one class per prime `r∤M`. With BV at level `P₀^{1/3}`, the good count is `≍U₀/δ`. The squarefree
  correction is `O(P₀^{1−δ}+√P₀)`.
* Upper sieve: subtracting Z's exponent removes Z from the congruence. The distinguished prime then lies in ≤2
  classes per w, so the harmonic sum is `O_δ((ηq+1)/q)` by Brun–Titchmarsh (with `q` fixed and `P₀→∞`). The
  dimension-2 sieve remainder `P₀^{δ/2+o(1)}` per u is below `U₀/u`, because `u≪P₀^{1−δ}`.
* Hence the bad set is `O_{δ,C}(η+1/q)U₀`, and η is chosen after δ and C.
* C is fixed independently of q, because q runs in a fixed progression with frozen U-digits.
* The construction has no small-divisor payment. That would give an II1 period `4a≤T`, against BLIND. This is
  consistent with (9) at `w=0`.

**Controls (EVIDENCE), replayed.** I used a scratch dir from `mktemp -d`, `ulimit -v 1e6`, `timeout 45`, uv, and
trial division. Both tuples hold:
* p is prime with class 1 resp. 169 mod 840, `(19/p)=−1`, and p mod 5 = 1 resp. 4, matching the orientation.
* `4x=p+95`, `Ga=x`, j is as stated, and the exact rational sum is `4/p`.
* `U` (9 classes) lies inside the divisor classes of x mod 95 (60 resp. 64 of the 72 units).
* 19 is **not** the least nonresidue (13 resp. 11). The note correctly says leastness is not checked.

## 2. Main critique (substance)

**F1. The abc "coupling" is logically idle as a payment criterion.** This applies to §0 Result, §1 ("Thus any fixed
positive saving…", "at most 1/δ+o(1) of the levels…"), the §4 heading and the Comparison paragraph ("couple their losses
at one p by an ordinary abc estimate").

(2) is exactly (6) combined with the abc radical bound `∏_i rad(x_i) ≥ p^{J−1−o(1)}`. That bound holds at **every** p
and does not depend on payments or misses. Two consequences follow:
* Under abc, ¬(2) with margin δ implies that some i has `rad(x_i)/R_Y(x_i) ≥ p^{δ/J−o(1)}`. That already forces a
  payment at that single level by (6) alone, which uses GRH but not abc and needs neither J≥2 nor the packet coupling.
  So the abc-free per-level criterion is strictly stronger (it has a weaker hypothesis). The J-packet plus abc yields
  no payment instance that (6) does not.
* The "≤1/δ levels with `R_Y≤p^{1−δ}`" statement is mostly abc. Under abc alone, at most `1/δ+o(1)` levels have
  `rad(x_i)≤p^{1−δ}`, at every p. The miss only converts rad into R_Y.

The note's own §7 concedes that (2) is generic. The text should not present the abc step as coupling "losses".
Required fix:
* Add a remark stating the decomposition (2) = (6) + an unconditional abc radical bound, and that the payment
  criterion is (6) per level.
* Retitle §4 (for example, "abc form of the miss constraint") and adjust the Result and Comparison sentences.

**F2. Label split.** (6), which is the actual content, depends only on Dirichlet GRH, the sieve, Kneser and the
short-product growth argument. abc enters only in the reformulations (2) and (7). Required fix: split the §§1–5 label
accordingly.

## 3. Minor fixes (form and scope)

* **§6, (9):** state that `s` is the V-exponent and `t` the p-exponent. As written, the roles are only recoverable by
  re-deriving `g^w ≡ −S⁻¹(4C)^s β^{−s−t}`.
* **§6:** "β negative" means nonresidue. Define this, or write "nonsquare".
* **§6:** add the one-line reciprocity derivation showing the W primes are positive (see §1 above).
* **§5:** "q≤L²" does not cover all least nonresidues `q=ℓ`, since Bach gives only `ℓ<2L²`. The pairs bound works up to
  `q≤L^{2.9}` (`s≪L^{.97+o(1)}`), so state the scope as, for example, `q≤L^{2.9}`, or as `q≤2L²` with the pairs
  branch. The singleton branch is redundant, but harmless.
* **Links:** `notes/z133/FALL.md` is **absent** from the tree of `e87f2450f`: `8e5b3c8a8` is not an ancestor of it.
  The relative links `[FALL](FALL.md)` dangle until the note is merged onto `main`. Merge onto a base that contains
  FALL. I checked that FALL §8's theorem statement at `main` (`a7d4abc1f`) is unchanged in substance, so the pin
  `8e5b3c8a8` remains valid.
* **Small controls:** these are EVIDENCE with no committed replay script or exact command. Add one (a ~40-line trial
  division script suffices), or cite this review's replay.

## 4. Coverage and what I did not check

* **Checked by hand:** every displayed identity and inequality in §§1–6, the exponent budgets
  (2.9 / 0.40 / 0.17 / 1.16 / 2.32 / 0.99), the reciprocity sign bookkeeping in §2 and §6, and the Kneser and growth
  steps.
* **Replayed:** the two §5 controls, including the U-coverage claim.
* **Not checked:**
  * the internals of the FALL §8 proof, in particular that its locks and minimality are finite-digit conditions, as
    EXIT §6 asserts;
  * the BLIND proof, which I used only via Theorem A's measure `1−2/D_q`;
  * CHARGE §1/§3;
  * the z84 WORD_SIGN, BUDGET_MULTI and SUMPROD_EXPAND criteria (the two-divisor criterion I accepted as standard);
  * explicit constants in GRH, BV and the fundamental lemma;
  * the external Lean status of GRH and abc;
  * the other z133 notes in the diff;
  * priority.
