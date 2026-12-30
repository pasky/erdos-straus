# REVIEW — z133 ONETAG §§8–9 (Opus, hostile cross-lab, reviewer D)

Target: `notes/z133/ONETAG.md` at `7ebef18e8` (Astra-authored). Diff reviewed: `400c6e87d..7ebef18e8`, i.e. the new
§§8–9 (commit `3a034c20b`), the "Remaining gap" paragraph and the triage change (`7ebef18e8`). §§1–7 were read only for
the interfaces that §§8–9 use (§1 arithmetic transfer, §5 three-row separation).

**Verdict: ACCEPT-WITH-FIXES.** I found no flaw that breaks §§8–9 and no CLAIMED proof of ES. One fix (R1) is needed
because the "simultaneously" claim of §8.1 fails as literally written. The fix is a one-line change and the conclusion
stands. The other fixes are about scope and form.

Triage: I agree with NULL for STATUS. A FRONTIER §7 refinement of the HUB two-move supply is fine if it is worded as in R2.

## 1. What is claimed (§§8–9)

In HUB §5's two strict drops `(1,H)→(H,b)→(bs,c)`, one can additionally require `H, b, F_g(b), c, F_e(c)` to be
pairwise coprime, keeping `≥X L^−.13` distinct b in either row, and (row 2) `≥X L^.10` distinct pairs `(c,e)`
(HUB: `X L^.09`). Up to `L^.0005` adaptive (prime ≥ L²⁰, residue) bans per arrow are allowed for each fixed
label/coefficient. The label is PROVED relative to HUB §§1–5 and its inputs (GRH, Hughes v1 internals via CORREL), the
linear sieve and bounded differences (MANY §4), and MATCH §4's Haar-moment argument with a new rounding transfer.

## 2. Line-by-line findings

### §8 Transfer
* I checked the §1 identity at both arrows `(A,G)=(H,g),(bs,e)`. With `4A≡1 (mod 4A−1)`, `16A²≡1` gives
  `4(p+4Gu²) ≡ F_G(c)/G ≡ 0`, so k is integral. `k≡3 mod 4` because `p≡1`, `4A−1≡3 (mod 4)`. `x=AV` and `(V,c)=1`
  (a common prime would have to be p, but `V<p`). Credit `G·(A/G)=A`. Replayed (§4 below).
* The sentence "(10) is not coprimality of credits and previous debts" is correct and important: `b|bs` is the next
  credit.

### §8.1 Fixed-slack grid (the "lower grid floor")
* **Moment step.** This is a correct restatement of MATCH §4.1. A row outside the Q-span of the others has mean zero
  (character argument). k independent binary rows push Haar forward to Haar on `T^k` (an integer map of full rank is
  onto). A k-dimensional column space holds at most `2^k` binary vectors, which gives the gain `(2^{j}λ′)^{−(h−k)}`.
  For a small deficit, a relation with all coefficients nonzero exists, since a vector space is not a finite union of
  proper subspaces. Erdős–Littlewood–Offord/Sperner then gives `C2^h/√h` columns, and with `λ′≥2^{−j}` the bound
  `(C2^{K_*}/√h)^{j_*}` follows. ✔.
* **Slack exponents** (replayed with mpmath):
  * `Jℓ/w → .47294861` and `.525 ln 2 = .36390227`.
  * `2^J L^−.472 = L^.00095`; `2^{j_*} L^−.3635 = L^.00040`.
  * `2^{j}λ`: `L^.00295` (arrow 1), `L^.00170` (arrow 2, row 2), `L^.0039` (arrow 2, row 1).
  * All positive, and `L^.0005` bans < `L^.0017/(log w)³` eventually. ✔ The constants are astronomically ineffective:
    `K_*≳10⁵` from the `L^.0004` slack and `h≈4^{K_*}`. That is covered by the "no effective onset" scope.
* **Floor L²⁰ instead of MATCH's L^B with B large.** The idea is to couple the *event* rather than the moment, so the
  rounding error is not multiplied by `λ^{−h}`. The idea is valid, and it is the real improvement over MATCH §4.1.
  **As written it is not**: "For each d separately, couple the rescaled nonzero grids to Haar shifts by rounding".
  A nonzero grid has total-variation distance `1/r` from rounded Haar. Each per-d coupling therefore fails with
  probability `Σ_r 1/r ≍ wL^−20`, and a union over `d≤L²⁰` gives `O(w)`, not the claimed `O(L^−15)` "simultaneously".
  See R1 for the fix.
* **Rescaling by `d⁻¹` / class counts.** The integer x in `[0,N)`, `x≡v (d)` corresponds exactly to the subset sum
  for `z=(x−v)/d` lying in an arc of length `λ/d`. I checked this, including that the representative is nonnegative.
  ✔ For `d=exp(O((log w)²))` one has `λ/d≥L^{−a−o(1)}≥L^{−a′}`. ✔
* **Sieve.**
  * Bonferroni truncation: `(O(log log w))^h/h!` at `h≈100 log w`. ✔
  * Summed relative errors: `w^−20∏(1+3/l)=O(w^−20(log w)³)`. ✔
  * Main factor: `(1/6)∏_{5≤l≤w⁴}(1−3/l)≫(log w)^−3`. ✔
  * Mid range `(w⁴,L²⁰]`: the upper bound by enlargement costs `O(w(w^−4+L^{a−a′}))` relatively. ✔
* **Large l (≥ L²⁰).** The three-row grouping is correct: at each prime either all rows agree or exactly one row is
  the singleton, so groups 1/2 enter `c₂−c₁` and groups 1/3 enter `c₃−c₁`.
  * Zero is excluded, so `P(|Z₁+Z₂|≤1/l)≤2B/(lφ(B))` with no `+1`.
  * The conditional second test costs `≪1/l+1/B₃`, with `B₃≥Y₀`.
  * `8^{j_*}Σ_{L²⁰≤l≤p²}(l⁻²+(lL²⁰)⁻¹)≪L^{1.42}w L^−20`. ✔
  * The bound is translation-invariant and uses only the grids, so adaptive lists are legitimate. ✔

### §8.2 First arrow, launch restrictions
* **Compatibility.**
  * `m≡3 (8)` refines `m≡−1 (4)`.
  * `m≡1 (3)` and `g≡1 (3)` sit on moduli coprime to g and P.
  * These give H odd and `H≡2 (3)`, so `3∤H`, which makes the `(H,(t+1)/4)=1` test only easier. `(t+1)/4` is odd
    for `t≡3 (8)`.
  * `k₀≡3 (4)` holds for either parity of H (checked mod 8 with `p≡1 (8)`). ✔
* **mod 3.** Every Mordell class has `p≡1 (3)`, so `F_g(b)≡1+g≡2 (3)` for `b≡1 (6)`, `g≡1 (3)`. ✔
* **Coprimality of H, b, F_g(b).**
  * `(b,F_g(b))=(b,4pg)=1`: b is odd, `b<p`, and b avoids the primes of H, including g.
  * Primes of H avoided on `F_g(b)`: at most 3 classes, and only 1 at l=g. `(m,H)=1`. ✔
* **`ω(H)>100w` discard.** `≪XL^{1.47−69.3}` values of H, times `2^{J+1}` roots, times `#Γ`: negligible. ✔
* **Shift law from the digits of q mod P (GRH):**
  * The switch at r is `2ρ_r((P/r)q)⁻¹`, which is uniform nonzero.
  * Transferring a union of unit classes mod `P=p^{o(1)}` costs relatively `p^{−.025+o(1)}`.
  * `L^−12 ≪ w^−4` against the usable-t proportion. ✔
* **Lower/upper bounds.** HUB §§3–4's upper bounds apply to a subset of tuples. The losses `(log w)^−3`, `1/6` and
  the halved Γ are `L^{o(1)}` against the δ-margin `1.9·10⁻⁶`. ✔ This is asymptotic only, as already noted in HUB.
* **Not checked:** MESH's usable-t second moment under the added mod-24 prescription on m. The note argues this only at
  the level of "bounded progression price". It is plausible but not re-derived by me.

### §9.1 Rough labels via CORREL
* `I_s` tests primes ≤ S on `n_s`. W tests only primes ≥ L¹⁹ (P₀), the bands (`>exp(L^.05/2)`) and Q.
  * In CORREL §3, `I(n_s)=I(m/u)` because the prime `k>S`.
  * `I(n_u)=I(h/s)` because the band primes of a are `>S`.
  * The first test is an α-restriction and the second a γ-restriction. Both are allowed as 1-bounded weights in
    CORREL (2). ✔
* **Unsigned (4) in each progression mod Π (primes ≤ S).**
  * `Π=exp(O(L^.362))=X^{o(1)}`.
  * The tested primes are coprime to Π.
  * Conditional on the class, I is deterministic, so the off-diagonal terms are `O(L^{−D₁})`. ✔
* **Sieve.** Linear sieve to `S^{1/50}` at level `S^{1/2}` (`s=25`), then McDiarmid for the remaining digits through
  S, with `Σ(2(S/l+1))²=O(S^{2−1/50})`. This is the same as MANY §4. ✔
* **Margins.** `m₀=L^{−.1367126…}`; row-1 exception exponent `.27−.1367126=.13329>.133`. ✔ `ΣI_s≍S/w` costs only
  `w`, which is absorbed: `L^{.00029}/w→∞`.

### §9.2 Simultaneous disjointness
* **ω demand.** `D_τ(.535)=.1303636 >.1303` (replayed), so raising the ω demand to `.535w` costs
  `XL^{−.13036+o(1)}=o(XL^−.13)`. The margin is only `3.6·10⁻⁴`, but that suffices asymptotically. Rank-nullity gives
  `2^{.009w}=L^{.006238}`, so `⌊L^.006⌋` corrections e with `e≥exp(w^{3/2})` are available. ✔
* **Labels coprime to the old integers.** A prime `l>S` dividing two labels `n_s,n_{s′}` divides `s−s′`, which forces
  `s=s′`. The old integers have `O(w)` primes: counting `h=300w` factors gives the bound `(e/150)^{300w}`, and there
  are at most `11000w` large primes. Only `O(w)` multipliers are deleted. ✔
* **Shift law at the second arrow.**
  * CRT mod `eJ²=p^{o(1)}`, since `≤101w` primes `≤exp(L^τ)` give `exp(o(L))`.
  * `n_s/l mod l` is uniform nonzero given `l‖n_s`.
  * The cofactor root only translates, and the event is translation-free.
  * Union `Σ1/(eJ)≪L²`, times `S`: total `XL^{−9.6}`. ✔
* **Coprimality of the last two integers.**
  * `c≡1 (6)` and `F_e(c)` is odd.
  * `3|F_e(c)` is possible (when `e≡2 (3)`), but it is harmless because `H,b,F_g(b)` are all prime to 3.
  * `(c,F_e(c))=1` because `e|b`, `(c,b)=1` and `c<p`.
  * Each prime of the old integers is banned in at most 3 classes, all off `n_s`. ✔

### §9.3 Pair count
* **Tuple count.** `−.13+.362−.137+.006=.101`. ✔
* **Multiplicity.** At fixed `(c,e)` there are `L^{o(1)}` large parts and `≤2` small parts per large part; then
  `(n,s)` determines b, and the e is fixed. The HARMONIC (3) triple charge sums over `e≥exp(w^{3/2})` to
  `XL^{12−√w/3}`. The (4) exceptions cost `L^{1.006}` per n. ✔
* **Where the gain comes from.** The new `L^.006` comes **entirely** from taking `⌊L^.006⌋` corrections e per
  `(b,s)`. The number of distinct `(b,s)` histories is still HUB's `XL^{.095}`, and no new terminal debts c are
  asserted. The note says "not necessarily so many c", but §0 and the triage do not say where the gain comes from (R2).

### Remaining-gap paragraph
I agree with it. Disjointness holds within a history only, and this gives no iteration.

## 3. Required fixes

* **R1 (substantive, local; §8.1, the paragraph beginning "Here are details of the slack and the floor `L²⁰`").**
  Replace the per-d coupling with a single coupling:
  * Pass first from the nonzero grids to the **full** grids (residue 0 allowed). The total-variation cost is
    `Σ_r 1/r=O(wL^−20)`, paid once.
  * The full-grid law is invariant under `k↦d⁻¹k mod r` and equals rounded Haar exactly: `U^{(d)}_r=(d⁻¹k_r+V_r)/r`
    with one shared `V_r` is Haar for every d.
  * So for every d the subset sums move by `≤Σ1/r` with no failure event, and the union over `d≤L²⁰` costs only the
    Haar failures.

  As written, a union of per-d coupling failures gives `O(w)`, which contradicts "O(L^−15) simultaneously".
* **R2 (scope; §0 "Separate result", the Theorem statement in §8, and Triage/FRONTIER wording).** State that the gain
  from `XL^.09` to `XL^.10` pairs comes from `L^.006` corrections per `(b,s)`. Distinct `(b,s)` remain `≍XL^{.095}`,
  and there is no new bound on distinct c. The proposed FRONTIER line should lead with the five-way coprimality and the
  adaptive large-prime bans, not with the pair exponent.
* **R3 (label, §0).** Add Sperner/Erdős–Littlewood–Offord and Bonferroni to the §§8–9 inputs; they are used via
  MATCH §4. Also note that MATCH at `0c47f3c7f` is itself "Review: none". §8.1 restates its argument in full, so
  ONETAG does not depend on it, but say so.
* **R4 (minor form).**
  * Notation clashes: `t` is the launch prime in the §8 Transfer and `1−10⁻⁷` in `Dₜ` in §9.1. `J` is the profile
    count in HUB/§8.2 and the variable-prime product in §9.2.
  * Spell out "`Dₜ(.535)=.13036…`" in §9.2; the margin over `.13` is only `3.6·10⁻⁴`.
* **R5 (optional, §8.2).** Say explicitly that MESH's usable-t proportion `≫w^−4` under the extra mod-24 prescription on
  m is argued at the level of progression price, and is not re-derived.

## 4. Replays

All runs used one process, `ulimit -v 2000000`, `timeout ≤45 s`, and a fresh `mktemp -d` directory.

* **mpmath, 30 digits.**
  * `Jℓ/w=.4729486138`, `.525 ln 2=.3639022698`.
  * `D_τ(.525)=.1367125`, `D_τ(.53)=.1335145`, `D_τ(.535)=.1303636` (τ=1−10⁻⁷).
  * `m₀` exponent `.1367126`; row-1 exception exponent `.1332874`.
  * `.009 ln 2=.0062383`; tuple exponent `.101`.
  * All the note's numerical claims hold.
* **Toy chain identities.** At `p=1000002361≡1 (mod 840)`, `g∈{7,13,…}` with `g≡1 (3)`, `m=4H−1≡3 (8)` and
  `≡1 (3)`: 1,268 complete two-arrow chains `(H,g,b,s,e,c)`.
  * I asserted integrality of `k₁,k₂`, `k≡3 (4)`, `x=AV`, `mV=p+(A/G)c²`, `(V,c)=1` and `gcd(u,x/G)=A/G`, and all
    passed.
  * The size condition `k<p` does not hold at toy scale, so it was not tested.
  * 41 of the 1,268 unfiltered chains are already pairwise coprime in (10). This confirms that the condition is
    satisfiable and genuinely restrictive.

## 5. Coverage and what was not checked

* **Checked:** §§8–9 line by line; §0's §§8–9 label, scope and triage; the interfaces with HUB §§1–5 at `64dabdfcc`,
  CORREL §§1–5, MANY §4 and MATCH §4 (read, not re-proved).
* **Not checked:**
  * §§1–7 of ONETAG (except §1's transfer and the §5 three-row argument as reused).
  * Hughes internals, the CORREL Lemma, DENSE/MESH (including the t-count under the mod-24 restriction),
    COVER §2, and the proofs of HARMONIC (3)/(4), all taken as inputs.
  * Any asymptotic simulation of the grid moment or sieve.
  * Priority.
* **No CLAIMED proof of ES; no major flaw.**
