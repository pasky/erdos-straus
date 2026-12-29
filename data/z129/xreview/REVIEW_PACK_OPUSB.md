# Hostile review B of z129 PACK (Opus 5.5, cross-lab of Astra work)

Target: `notes/z129/PACK.md` at `66a562316` (96 lines; the lane diff `5daeea37d..66a562316` restricted to lane
note/scripts/data contains only this note — no scripts or data). Dependency read: `notes/z129/RELAY.md` at `397dfcfb6`
(§§1–4), `notes/z129/FILL.md` §§0–2 at `66a562316` for comparison. Main's later commit `a2adea26c` (PACK addendum,
"adversarial prime-avoidance exponent") is **not** reviewed here.

**Verdict: ACCEPT-WITH-FIXES** (all fixes are form/scope or one-line repairs; no substantive gap found).
**Triage: RECORD-merge** — fold into the RELAY/FILL §1D local-data row at export, not a new STATUS row (see §5).
No CLAIMED proof of ES; nothing here bears on ES at a given p (the note says so in its Limit paragraph).

## 1. Arithmetic of the table (§1) — checked by hand, all correct

* `4x = 4gd(pj+d)/m = (p(m+1)+4gd²)/m = p+k` ✓. `1/y+1/z=(C+d)/(pgdCj)` and `4/p−1/x=k/(pgdC)`; equality ⇔ `C+d=kj`,
  and `(pj+d+d(4gdj−1))/m = (pj+4gd²j)/m = kj` ✓.
* `j≡2 (4)`, g,d odd ⇒ `v₂(y)=v₂(z)=1`; `mC=pj+d` odd ⇒ C odd, x odd ✓. `x<p/2<y<z` (C>d since `gd²≤Z^.06≪p`) ✓.
  `p∤gdCj` by size ✓; Type II in Elsholtz–Tao's sense (p | y,z, p∤x) ✓.
* Support of a triple outside {2,p} is exactly the primes of `gdCj`; every pair among g,d,C,j co-occurs in some slot, so
  "all three squarefree" ⇔ `gdCj` squarefree (odd part) ✓. r, s are not in the denominators ✓.
* Distinct r ⇒ distinct triples (`4y/p−1=m`, r = unique prime factor of m above Z since `s<Z`) ✓.
* Disjointness at fixed r: `4gd²≤4Z^.06<r` recovers gd², then (g,d) by g squarefree and `(g,d)=1`, then s from
  `sr≡−1 (4gd)`, `s≤Z^.002<4gd` ✓. Hence `E[(N−Λ)²|digits] = Σ_r λ_r(1−λ_r) ≤ Λ` ✓.
* `j≡2 (4)` ⇔ `sr≡8gd−1 (16gd)`, a unit class ✓. At 3: m is a unit (s Y-rough, r>Z), so `j≢1/(4gd)`; the imposed
  `3|p+4gd²` makes `−d/p≡1/(4gd)` (mod 3) so exactly one of the two unit r-classes survives, and `3∤C` is then automatic
  ✓. At `5≤l≤Y`: excluded j-classes `0, −d/p`, distinct from `1/(4gd)` unless `l|p+4gd²` ⇒ factor ≥ `1−2/(l−1)`,
  product ≍ `(KV)^{−2}` ✓.
* Bonferroni numerics: `Σ_{l≤Y}2/l ≈ 2log(KV)`; order `k≈100V` gives tail `≤(e·2log(KV)/100V)^{100V}≤U^{−100}`
  eventually ✓; `≤Y^{101V}=exp(O_K(V²))=Z^{o(1)}` terms of that size since `L=cU≫V²` ✓. Moduli `16gda≤Z^{.04+o(1)}≤Z^{.11}`,
  BV at `x=Z²` with level `x^{.055}` ✓; g sieve modulus `6sa≤Z^{.002+o(1)}` vs dyad `≥Z^.01` ✓.
* BV error bookkeeping: `T(q)≤τ(q)Σ_{16gda=q}F(g,d)` (≤`τ(q)²` factorizations, `≤2^{ω(a)}≤τ(q)` classes) and Cauchy with
  `φ(q)E(q)²≪E(q)` ✓; F⁴ moment as RELAY §2 ✓ (not re-derived beyond that).
* Lower scale: d, s masses `≫L/V`, g mass `≫L/(sV)`, r factor `≫V^{−2}/φ(16gd)` ⇒ `Λ≫_K L³/V⁵`, `L=cU` ✓; upper bound
  pointwise in digits (≤1 g-class mod s, BT) ✓.
* F1 screen: `−p≡g(2d)² (m)` and `m≡−1 (4g)` give `(−p/m)=(g/m)=1` by reciprocity; at a square p=n² this would force
  `(−1/m)=1`, false for `m≡3 (4)` ✓.

Toy replay (mktemp scratch, `uv … --with sympy`, `ulimit -v 2e6`, <5 s): for 200 primes near 10⁶, all 567 solutions of
the table with `g≤59` squarefree, `d≤39`, `(g,d)=1`, `j≤398`, `j≡2 (4)` satisfy the identity, `x<y<z`, C odd,
`v₂(y)=v₂(z)=1`, and `(−p/m)=1`. (Sanity of algebra only; no ranges of the theorem.)

## 2. Transfer (§2) — the priority item; sound

* Pointwise structure: `(N−Λ)² = Σ_{i,i'} Base_{ii'}·R_{ii'}·(X_i−1/r)(X_{i'}−1/r')`, R = product over `5≤l≤Y` of
  `1[l∤(pj+d)(pj'+d')]`. After expanding into four signed terms each multiplier of R is ≥0, so replacing R by the even
  (upper) Bonferroni truncation in `+` terms and the odd (lower) one in `−` terms gives a **pointwise** majorant
  `Up(p)` of `(N−Λ)²` on all integers ✓. Pointwise remainder ≤ `S_{k+1}` ✓.
* Gap in the CRT model: given the s- and private congruences (primes > Y), digits at `l≤Y` are independent and each
  `E_l` has ≤2 residues since j,j′ are Y-rough units ✓ (also at nonunit p). Gap ≤ `U^{−100}`× absolute base weight;
  base weight = `E[N_b²]+2E[N_bΛ_b]+E[Λ_b²] ≪ U⁶V^{O(1)}` using the pointwise upper bound on `Λ_b` and the conditional
  Bernoulli bound ✓. Diagonal `i=i'` (R uses the same event twice) and `r=r'`, `i≠i'` (X_iX_{i'}=0 in both models) ✓.
* Periods: pairs `≤Z^{4.084}`, base periods `≤3Z^{4.004}`, `Z^{o(1)}` Bonferroni pieces of period `Z^{o(1)}` ⇒ total
  error `Z^{11+o(1)}/H = H^{−1+11c+o(1)}` with `c=10^{−5}` ✓. Count of a class mod Q in H consecutive integers deviates
  by ≤1 per class ✓.
* Centering at the actual random Λ, not its mean ✓; the lower bound on Λ is used only at prime inputs (unit digits
  mod all primes `≤Z<H`) ✓; Chebyshev gives `O(HV^{3B}/U³)` integers, relative to `π(H)≍H/U` this is `V^{3B}/U²` ✓.
* This genuinely avoids RELAY §3's high moment (which needed `L=U^{<1}`): only the second moment is used, so the
  scale `Z=H^c` is admissible. Good design.

## 3. Collisions (§3) — each case re-derived

Integer probability of a fixed index ≤ `1/m+1/H`; of a compatible pair ≤ `1/[m,m']+1/H`; same-r distinct pairs are
incompatible ✓. `Σ_{compatible}1/[m,m'] = E_CRT[N_b²] ≪U⁶V^{O(1)}` ✓.
* Squares in A: `Σ_{(g,d,j)}1/m·[l²|gdj] ≪ L³/(Y log Y)`; (g,d,j) fixes m and at most one (s,r) ✓.
* (3): l|g gives `L/(sl)`; l|d trivial; l|j: `l|s` impossible (`m≡−1 (l)`), class mod sl, per dyad `(1/l+s/R)/(gd)`
  with `R≥Z^.95` ✓. Actual size `≪U⁴V^{O(1)}/l`; the stated `U⁶` is loose but harmless.
* A–A′ pairs: `E ≤ E[Λ_b]·O(U)·sup(3)`, using that `l|A_{i'}` is an index property and `X_{i'}` is independent of
  `X_i` given digits for `r'≠r` ✓ ⇒ `U^{10−K}V^{O(1)}` ✓.
* C: `l|C, l|j ⇒ l|d` (square in A) ✓; else `l|C` is one class mod `l^{1+v_l(m)}` ✓; `l²|C` with `l≤√H`, using
  `≤1/(ml²)+1/H` even when `ml²>H` ✓ ⇒ `U³/Y + Z^{2.05}/√H` ✓. A–C within a triple: `l∤m` ✓, gain 1/l ✓.
* A–C′: `v_l([m,m'])=v_l(m')`, so `l|C'` gains 1/l ✓. C–C′: `l|dj'−d'j` ✓ (`|·|≤Z^{3.1}` ⇒ O(U/V) large primes);
  digit on the side of larger `v_l(m)` gains 1/l ✓. Zero determinant: ≤`Z^{.042}` companions of weight ≤`1/Z` ✓.
* Totals `≪U^{10−K}V^{O(1)}+Z^{O(1)}/√H = o(1/U)` for `K≥100` ✓. On the remaining primes **every** hit is kept ⇒
  `≫_K U³/V^B` squarefree, pairwise support-disjoint, Y-rough triples ✓.

## 4. Sharpness and labels

* **Fix (required, §3 last paragraph):** "Elsholtz–Tao Thm 1.1 and Markov bound … by `U³V`" — Markov at `U³V` gives
  only `O(π(H))` exceptions. Use `U³Vψ(H)` with any `ψ→∞` (or `U³V^{1+ε}`). Exponent conclusion unaffected.
  (ET Thm 1.1: `Σ_{p≤N}f_II(p) ≪ N log²N loglogN`, quoted from memory; source not re-opened.)
* Label "PROVED rel. RELAY §§2–4 at `397dfcfb6`": PACK actually uses only RELAY §2's BT/BV/four-s-moment template (at a
  different scale `Z=H^c`) and §1/§4's table; §3's moment is not used. **Fix:** repin to the integrated RELAY
  (`611d23906` or later) and name exactly the sub-arguments used; say the §2 argument is re-run at `L=cU`.
* Ineffective (BV/Siegel–Walfisz) ✓; no priority claim ✓.

## 5. Scope, form, triage

Required fixes:
1. **§0 Result wording**: say "at least `(log p)^{3−o(1)}` …, and no such family (indeed no set of Type II solutions)
   exceeds `(log p)^{3+o(1)}`", rather than the ambiguous "there are `(log p)^{3+o(1)}`".
2. **§0 exceptional set**: state it — per dyad `O_K(H(V^{3B}/U³ + U^{10−K}V^{O(1)}))` integers, i.e. a fraction
  `(log₂p)^{O(1)}/(log p)²` of primes. This is far weaker than FILL's `O(H/U^A)`; the reader should see that.
3. **§0 Label**: repin RELAY (§4 above); add the Markov ψ fix.
4. **Name collision**: `notes/z121/PACK.md` exists; always cite this as `notes/z129/PACK.md` in master files.
5. **Triage**: the count `(log p)^{3−o(1)}` of denominator-disjoint Type II solutions at almost all p is already FILL
  §1 (D_*=1). PACK's increment is the refinement squarefree + prime-disjoint supports + Y-roughness. By the STATUS test
  this is a clause in the (pending) RELAY/FILL §1D row, not a separate row; "RECORD (repository comparison)" is
  acceptable only as RECORD-merge. External priority (e.g. almost-all lower bounds for `f_II(p)`) unchecked.

Optional clarity: in §2 say explicitly "upper bracket in `+` terms, lower in `−` terms" and that the Bonferroni
remainder is bounded by the next symmetric sum pointwise; in §3 write the conditional-expectation step for A–A′
(`r_{i'}≠r_i`) as one displayed inequality; replace `U⁶` in (3) by `U⁴V^{O(1)}` or explain.

Falsifier screens F1–F4: F1 verified (§1), F2/F4 vacuous as stated, F3 correct (integers for transfer, unit digits only
at primes).

## 6. Coverage

Checked by hand: every displayed relation and every case in §§1–3; F1 by hand and a toy replay; Bonferroni and
period numerics; exception accounting integer → prime.
Not checked: the maximal-endpoint BV statement itself (standard; taken as input); RELAY §2's four-s moment and
Euler-product divisor moments beyond plausibility; the precise text of Elsholtz–Tao Thm 1.1; external priority;
main's later PACK addendum `a2adea26c`.
