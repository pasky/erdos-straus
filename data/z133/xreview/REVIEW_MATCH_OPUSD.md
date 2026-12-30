# REVIEW_MATCH_OPUSD — independent hostile review of `notes/z133/MATCH.md` at `0c47f3c7f`

Reviewer: Claude Opus (cross-lab reviewer of Astra work), side-agent `z133-rmatchd`.
Object: `git show 0c47f3c7f:notes/z133/MATCH.md`, together with `git diff 013465381..0c47f3c7f`. The diff touches only the
note: it adds §0's "Result (§§5–6)", rewrites the Scope line, and adds §§5–6. It adds no scripts and no data.
Inputs: `git diff --stat 64dabdfcc 0c47f3c7f` is empty on HUB, CHARGE, MESH, DUAL, CORREL, SMALL, COVER and ONETAG, so the
pinned `64dabdfcc` inputs are the ones in force.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are to form and scope only (§4 below). I found no error in the substance of
§§5–6. In particular, the companion **does** minimise at its own level. No CLAIMED proof of ES. No major flaw. No service
issue.

**Triage proposal for §§5–6:** NULL for STATUS. It needs one WAVES line. It does not go into FRONTIER §6 because it is not
a barrier. At most it gets a half-line in FRONTIER §7 next to the HUB two-drop count. STATUS delta: none.

## 1. What §§5–6 claim, in one paragraph

At a fixed large hard prime p, fix a prime g with `L^.04<g≤2L^.04`. Then there are at least `X L^−.20` distinct a in
`(X,2X)` for which two diamond-shaped paths of unrestricted per-level minima exist:
* `(1,H)→(H,2ga)→(as,c)`
* `(1,H)→(H,a)→(as,c)`

The two paths share their launch level and their final level. The two middle levels share the second slot pH and the full
credit H. There is also a "half-debt companion" `(as/e, c/2)` at the final label; its credit cannot cover a. This is a
fixed-p **existence count** of unpaid minima. It is not a payment, not an iteration and not an ES statement, and the
§0/Scope text says so.

## 2. Line-by-line checks

### §5: the companion identities and (8). Checked fully by hand and replayed
* **V is integral.** `e(p+4dy²) ≡ pe+y² ≡ 0 (mod n)`, using `4ed≡1` and `(e,n)=1`. ✓
* **(V,y)=1.** A common prime would divide p, and `y<p`. ✓
* **V is odd.** V is an odd number divided by an odd n. ✓
* **The two levels.** `n k₊ = p+4dy²(n+1) = p+16ed²y²` ✓. `4CV = (n+1)V = p+k₊` gives `x₊=CV` ✓. `4d(eV−y²) = p+V` gives
  `x₋ = d(eV−y²)` ✓.
* **Both levels are `3 mod 4`.** This follows from x being integral and `p≡1 mod 4`. ✓
* **Upper row.** `(2dy, dV) = d` and `(d,V)=1`. So the reduced root is 2dy with `D=d`, there is no l>1, and the unique
  minimiser is `(credit C, debt 2y)`. ✓
* **Lower row, minimum debt.** With `d=ft²`, `D = (ty, t²(eV−y²)) = t·(y,teV) = t a₀`. ✓
* **Lower row, characterisation of minimisers.** From CHARGE §3, every minimiser has `G=fl²` and `d''=D/l`. This forces
  `l|D` and `l|x/(fD)`, which gives MATCH's `l | (D, x/(fD))`. The converse, as stated in the note, is correct.
* **The gcd chain.** `(a₀,N/a₀) = (a₀²,N)/a₀` holds for `a₀|N`. Since `a₀|y`, we get `(a₀², eV−y²) = (a₀², eV) = (a₀², e)`,
  using `(a₀,V)=1`. Since e is squarefree this equals `(a₀,e) = (y,e) = b₀`. So the maximum credit is `f·(tb₀/a₀)·ta₀ = db₀`. ✓
* **"Entire credit iff e|y" and the two special cases** in the last sentence of §5 are correct.
* **CHARGE §3 (2) at the sizes used.** At k₋: `64x²R²W⁴/k² ≈ p^{.1+.3+.2} = p^{.6}`. At k₊ (`R≤p^{.2}`): `≈ p^{.7}`. Both
  are below `k = p^{.95}`, so the lock applies. The note's "`p^{.7+o(1)}`" is the k₊ value. ✓
* **Numerical replay** (`t5.py`, scratch dir from `mktemp -d`, about 10 s):
  * Setup: p are random primes `≡1 mod 4` in `[10¹⁸,10¹⁹]`. The pairs are 13 `(e,d)` with `t>1` square parts. The y are
    roots of `y² ≡ −pe (mod n)` and their lifts.
  * Method: I brute-forced the **unrestricted** minimum over both types, all `G|x`, all `d|x/G` and all `h≤W`.
  * Result: 162 cases satisfying CHARGE (2) and `W>1`. **0 mismatches** with (8) or with the upper row. All minimisers
    found were Type II.
  * The cases cover `a₀>1` with `b₀=1` (debt lowered by square factors in d, 37 cases), `b₀>1` (54 cases) and `t=1`.

### §6: the arithmetic of the diagram (9). Checked fully and replayed
* **The changed divisibility.** For `b=2ga`, `F_g(b) = 4g(p+ga²)` and `(m,4g)=1`. So `m | p+ga²` is exactly HUB's `m|F_g(b)`
  at `b≡0 mod 2g`. The top middle row is HUB's `k₁` at `b=2ga`: `16H²ga² = 4H²(2ga)²/g`. ✓
* **Why a new supply is needed.** HUB §1 cannot supply this progression directly, because `B=2g`, `Z=L^.47` gives
  `BZ≈L^.51>L^.472`. That is why §6.1 exists. This is correctly motivated.
* **Middle rows.** Take `C=H`, `e=g`, `y=ga`, `d=H/g`. Then `a₀ = (ga, tg) = g(a,t) = g` and `b₀=g`, because
  `(a,H)=1` and `t|H`. This gives `(H,a)` at k₋ and `(H,2ga)` at k₊. ✓
* **Last level.** Take `C=as`, `d=as/e` (integral since `e|a`), and use `n_s|pe+y²` (n_s is odd). The upper row gives
  `(as,2y)`. For the lower row, `(y,Has)=1` gives `a₀=b₀=1`, so the row is `(as/e, y)`. ✓
* **The companion cannot cover a.** The claim needs `e∤s`. Since `e≥exp(w^{3/2})` and `(log L)^{3/2} ≫ .37 log L`, we have
  `e>s`, and e is squarefree. ✓
* **Coverage.** `2g|s` gives `2ga | as` and `a | as`. ✓
* **Sizes.** We have `2ga ≤ 8XL^.04 < 8XL^.47 < H` and `c < 2XL^{−.005} < X < a`, so every arrow strictly decreases the
  debt. ✓
* **The labels are separated.** `t∈(L⁸,L¹⁶]`, `m∈(32XL^.47, 64XL^.47]`, `n_s∈(2XL^.37, 8XL^.37]`. ✓
* **The bound `H≤17XL^.47`** is safe. ✓
* **The k₊→k₋ direction is not a whole-debt move.** This is correct, since `(a,H)=1`.
* **Numerical replay** (`t6.py`, about 5 s):
  * Setup: 40 CRT-constructed toy instances. p is prime near 10¹⁵–10¹⁶, `g∈{3,5,7}`, `g|H`, `m|p+ga²`, `e|a` prime,
    `2g|s`, `n_s|pe+y²`, `(y,Has)=1`.
  * Method: I brute-forced the unrestricted minima at all four levels.
  * Result: 38 cases matched exactly: `(H,2ga)`, `(H,a)`, `(as,2y)` and `(as/e,y)`, including the maximum credits. The 2
    mismatches both have `y=1`. There the companion debt is 1, which means the companion pays, so CHARGE's `W>1` fails.
    That size is excluded in the asymptotic regime (`y≈XL^{−.005}`). These are not counterexamples.
* **Not replayed.** I did not replay the launch level `(1,H)`. It is HUB §2's level, inherited unchanged except for the
  size of g. The extra restriction `t≢−1 mod g` costs `1/g` and keeps the `≫w^{−4}` proportion.

### §6.1: supply and conversion. Interfaces and all constants checked; inherited proofs not re-derived
* **The ν lower bound (11).** It is HUB (1) at one g: `g^{−1}L^{−δ_H}` with `g^{−1} ≥ L^{−.04}/2`.
  * Changes from HUB: P avoids primes below `L^B`, which is an O(1) mass change in the first block of width `≈w^{.9}`, so
    O(1) on the factorials. The root count comes from §4 instead of DENSE §4, with an extra `1/log w = L^{o(1)}`.
  * The `ω(H)≤w²` discard is negligible: the bound `(e/100)^{100w}` against `w^{−4}/(gL)` holds. The "+p^{o(1)}" term is
    harmless because `ZX/P ≥ p^{.05−o(1)}`.
  * The weight at a is at most `O(W(a))`: at most O(1) large q divide `F(a)≈p`, and for a fixed q all P lie in one dyad
    and the class `−q^{−1} mod g`. ✓
* **Applying §4 to the q-cube.** The grid law is the CRT inverse of `Pq/r`. Bad q have relative measure `O(L^{−20})`
  among **all** units, while t-good q have proportion `≫w^{−4}`, so the union bound is fine.
  * Varied primes: `J/w → .682321 > .68`, so ⌊.68w⌋ varied primes exist.
  * Arc condition: `λ = X/m ≥ L^{−.47}/64 ≥ L^{−.4703}` eventually. `ρ log 2 − γ − 2δ = .00084 > 0`. ✓
* **Conversion.** The cost is `−.04 + min(Δ−I, Δ−.20)`.
  * Fixed g removes HUB's `N_t` factor and its `+10^{−7}`. The pivot gain is `log g/w ≥ .04` per pivot, by
    Brun–Titchmarsh at primes `≥L²⁰ ≫ g²`.
  * For `I≥I*` the first branch applies. For `I≤I*` the second applies, because `.20 > I* = .19775`.
  * Replayed: the row-1 margin is `.0617996` and the row-2 margin is `.0617362`, both above `.061736`.
  * So the ν-cost is `≤ L^{−.101736+o(1)}`, against the lower bound `L^{−.04−δ_H+o(1)}`, with `δ_H = .0617321…`. The gap is
    `≈2·10^{−6}`. It is valid asymptotically but ineffective, as the note says ("inherited slack").
  * Remark: `.20` is essentially forced (κ must exceed `I*`). The loss from `L^{−.13}` to `L^{−.20}` is structural, not
    an artefact of the write-up.

### §6.2: labels, relative rank, and the final sieve
* **CORREL §1 applies to `s∈2gℤ`.** CORREL fixes an **arbitrary** multiplier set `S⊂[1,L^A]`. ✓
* **The count.** `.33 − D_S(.55) − (1−S) = .20881 > .2087`. The exception mass is about `1/(Mμ)`, which is
  `≤L^{−.2088} ≤ L^{−.20}`. ✓
* **The rank charge (12).** I re-derived the factor bookkeeping:
  * a-columns all lie in the `(·/f)=+1` half, giving `(Sw/2)^{vw}/(vw)!` and the cost `−D_S(v) − v log 2`.
  * The label gives `(2Sw)^{m₀}/m₀!` after summing over j, which is the source of `+.55 log 2`.
  * Removing F's no-hit factor gives `L^{−I}`. The no-hit factor is `L^{−3S}`. The weight is `W≤L^{I}`.
  * The minimum of `D_S(v) + v log 2` is `S/2`, attained at `v=S/2` (replayed).
  * Since `.5 − .55 log 2 = .118769 > .115`, (12) holds.
  * Markov over labels gives a ν-loss exponent of `−.11419`, which is `<−.101734`. ✓
* **Why ν and not μ.** The reason given is correct: the μ-loss `≈L^{−.118}` would **not** fit the μ-budget `L^{−.20}`.
* **Overlap deletions.** The common primes of `n_s,F(a)` divide `16ps²+g` ✓. The bound `D_S(.554) = .11881 > .11` ✓.
* **Hyperplane count.** We have `ω_M(a) > .554w` columns against at most `.551w−1` hyperplane dimensions, so the kernel has
  dimension at least `.003w+1`.
* **Reciprocity.** `(−p/n_s) = −(n_s/p) = 1`, using `n_s≡3 mod 4` and `p≡1 mod 4`. ✓
* **The size of e.** e is a product of at most 100w primes from M, so `e≤exp(100w L^S) = X^{o(1)}` as §5 requires. ✓
* **§4 at the final sieve.** `ρ=.549`: `.549 log 2 − .378 = .00254 > 0`. `λ ≥ L^{−.375}/16 ≥ L^{−.376}`. There is room for
  `.001w` slack switches. ✓
  * The union over `(e,J,s)` costs at most `L^{−20+2+.33}`, which is the stated `O(L^{−16})` in μ, and then converts. ✓
  * All roots are units, because `(e,n_s)=1` (as `n_s≡−1 mod a`) and `n_s<p`. ✓

## 3. Challenges considered and dismissed
1. **"Does the companion actually minimise?"** Yes, at its own level, by the CHARGE §3 lock. The lock's size conditions
   hold with room (`p^{.6}` and `p^{.7}` against `p^{.95}`), and brute force confirms it in 200 nontrivial toy cases. The
   companion is not optimal over other levels sharing pC, and the note does not claim that.
2. **Is "full common credit H" an artefact of exhibiting a non-minimiser?** No. H is the **maximum** credit among the
   unrestricted minimisers at k₋, attained by `l = tb₀/a₀`.
3. **Is the "altered HUB launch" consistent with HUB?** Yes. The top path is literally a HUB path restricted to `2g|b`.
   The launch level and its t test are unchanged except that g has size `L^{.04}`.
4. **Fixed g versus summed Γ.** With fixed g, both the lower bound and the conversion lose the same `L^{−.04}`. The relative
   margin is unchanged from HUB, which I checked.
5. **The weighted rank deletion.** It is necessary, and it is done in ν with the right `W≤L^I` pairing.

## 4. Required fixes (form and scope; no substantive changes)
* **F1 — §0 Triage.** The line covers only §§1–3 ("BARRIER-SCOPED"). Add a separate triage for §§5–6: a positive
  fixed-p construction, NULL for STATUS, with a WAVES line. It is not a barrier.
* **F2 — §0 Scope.** "Absolute upper bounds on distinct incoming debts…" describes §§1–3 only. Split the Scope line by
  section. For §§5–6 say: a lower-bound existence count, at one fixed p, of unpaid minima. It is ineffective and
  numerically vacuous, with an inherited margin of about `2·10^{−6}` in the exponent (§6.1 conversion).
* **F3 — §0 Label, Result (§§5–6).**
  * Add COVER §§1–2. It is used for the grid law ("as in COVER (2)") in §6.1 and for the CRT transfer in §6.2.
  * Add Brun–Titchmarsh and MESH §3 (used via HUB §§3–4).
  * Pin the inputs: they are unchanged since `64dabdfcc`, so say so.
* **F4 — §0 "controlled release".** Replace this with the exact statement: the companion has minimum debt `c/2` and
  maximum credit `as/e` with `e≥exp(w^{3/2})`, so it covers neither a nor 2ga.
* **F5 — §6, first paragraph.** "(uniformly, not one exceptional set for all g)" is ambiguous. Rephrase as: "the bounds
  are uniform in g; the exceptional sets depend on g".

Optional:
* (O1) In §6.1 write the final comparison `−.04−δ_H = −.1017321… > −.101734` explicitly.
* (O2) In §6.2 note that CORREL allows an arbitrary multiplier set, which licenses `2g|s`.
* (O3) Say once that the note now bundles a barrier (§§1–3) and a construction (§§5–6) with different triage.

## 5. Coverage pinned
**Checked:**
* §0's new text and the diff.
* §5 completely, by hand and by brute force.
* The §6 diagram arithmetic completely, by hand and by brute force.
* §6.1 and §6.2 at the level of every interface, exponent and constant: all numerical margins were replayed in
  `num.py`.
* The (12) factor bookkeeping, re-derived.

**Not checked:**
* The proofs of §§1–4. They predate this diff. I checked only §4's hypotheses at the two application points.
* The internals of HUB §§1–5, CHARGE §3 (I used its statement, and my brute force agrees with it at toy sizes), MESH,
  DUAL, CORREL, COVER and SMALL.
* The GRH and Hughes inputs.
* The asymptotic-scale behaviour. Toy instances cannot test the sieve or the conversion.
* Priority.

**Scripts** (scratch only, not committed; `/tmp/rvmatch.*` from `mktemp -d`): `num.py` (constants), `toy.py`
(Pollard-rho plus a brute-force unrestricted minimum), `t5.py` (§5, 162 cases), `t6.py` (§6, 40 cases). Each ran in one
process under `ulimit -v 2000000` and `timeout 45`.
