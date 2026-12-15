# REVIEW_CONTACT — cross-lab hostile review of `notes/z110/CONTACT.md` (z110, programme CONTACT)

Reviewer: RCONTACT (Claude, other lab than the Astra author; independent, not an author of any CONTACT argument).
ES is OPEN. Nothing reviewed here proves or claims ES, ES for large primes, or any fixed-rate contact.

## 0. Verdict table

| pin (full SHA) | content | verdict |
|---|---|---|
| `4f7c626de7287ad8648225b1eff4c9cc22198e8f` (R1) | §§0–5, Theorem A | ACCEPT at label CONDITIONAL on Dickson (12 forms); no MUST |
| `301e53da7fc0c66f819043cab89a3d06634dc7ce` (R2) | §§0,6–8, Theorem B | ACCEPT at labels (PROVED rel. Dirichlet + ternary prime pattern at the four `(8,p)`; CONDITIONAL elsewhere); no MUST |
| `3df8ac68c178743768a86900ab983492ac9d393d` (R3) | §9 Theorem C; S1–S5 edits | ACCEPT at label PROVED rel. Dirichlet + ternary prime pattern; no MUST; S7–S8 wording (fixed in R4) |
| `692b5665a6fc72d245b96f150d4beeaa85d0d261` (R4) | §10 Theorem D; S7–S8, Q4–Q6 edits | one MUST (M1, 2-adic compatibility in §10.1) and typo S10; superseded |
| `3fc484d1f570e1eee83d1bec07dd854d375edddd` (R4a) | M1 and S10 corrected (two-line diff, checked) | ACCEPT: supply PROVED rel. Dirichlet + ternary prime pattern; fixed-rate test CONDITIONAL on (V), elementary at exact equality |
| `64d967d6dbe42b8e0e93097ff4d1bb61f7342894` (R4b) | §0 `Result:`/`Review:` headers only (diff vs R4a checked; no mathematical change) | ACCEPT carries over |
| `afafd29b96505f3a017676a1c086e5cbc1378c85` (R5) | §0 Result E; new §11 Theorem E | ACCEPT: elementary test PROVED; power-close variant CONDITIONAL on (V); no MUST; SHOULD S11–S13 |
| `b387ba29b0e87084a9631ff1561e4542571d1d2f` (R5a) | S11–S13 applied (finite form of E, `H≥2` reason, §0 triage wording); no proof change (diff checked) | ACCEPT; S14 raised |
| `869c9bdec90e71b7932306f45b8b43a21319dca1` (R5b) | S14 applied: §0 Result E wording and one paragraph in §11.2 (`μ=1` positive branch empty under (20)); diff checked, embedded replays green | ACCEPT; nothing open |
| `8d25efda8dc7e0b4b062d2a0b74582d946961af4` (R6) | §0 Result F; new §12 Theorem F (pinned 22:57 UTC, ten minutes before the author's deadline) | ACCEPT: lower bound PROVED (elementary + Pell units), upper bound PROVED rel. number-field Subspace and S-unit theorems; no MUST; S15–S16 wording |

**Final coverage.** `CONTACT.done` names `8d25efda8dc7e0b4b062d2a0b74582d946961af4` (R6); it is the tip of
`side-agent/z110-contact` (checked 23:05 UTC, no later commit), and every line of that version of the note has been read
in the successive diffs below. Final verdict: **ACCEPT A–F at the stated labels and scopes; no MUST open.** Open wording
items for the export (non-blocking): S15, S16 (§5 below), and the note's §0 `Review:` pointer, which still cites
`7d7f5761c` "A–E through R5" — Theorem F and R5a/R5b/R6 are covered by this report, not by that commit.

Ancestry `8167c131b → 4f7c626de → 301e53da7 → 3df8ac68c → 692b5665a → 3fc484d1f → 64d967d6d → afafd29b9 → b387ba29b → 869c9bdec → 8d25efda8` verified with `git merge-base --is-ancestor`.
The full scoped diff `8167c131b..8d25efda8` is the single file `notes/z110/CONTACT.md` (508 lines; no scripts, no data);
`git diff --check` clean at every pin.
Triage and "STATUS delta: none" are agreed. The supply Theorems A–D are **direct F2 falsifiers**: they hold at
`8/11, 8/17, 8/131, 8/241`, where E(8,p) fails, so they limit how far the z108–z109 sufficient tests can be weakened; they
are not evidence towards `E(4,p)` at any prime. The tests in D and E are equivalences with `E(h,p)` for both h (equivalent
targets, no supply).

## 1. What is claimed (exact statements checked)

Rows are `(A,B,k)` with `(A,B)=1`, `p∤ABk(A+B)`, `k|A+B`, `hAB | 1+k p^j` (note (1)); they give two-pole points of the
`GEOM` §1 sector at order j with ratio `A/B` and third share `h/(1+kp^j)`.

* **A (rel. Dickson, 12 affine forms in one variable; `p≥7`, `h∈{4,8}`).** Three fixed distinct primes `k_i` and infinitely
  many `M→∞`, `M→0` in `ℤ̂`, with rows at `j_i=1+2^{i−1}M` whose ratio vectors form a Farey triangle (all `|det|=1`);
  `M=H^{6+o(1)}`, pairwise share distance `Θ(H^{-2})`, common rational limit `a/b` at distance `Θ(1/H)`.
* **B (rel. Dirichlet + primes `a,b,c=a+b−1`; at `(8,11),(8,17),(8,131),(8,241)` with the four listed seeds).** For any
  `b(M)→∞`: rows at every `1+iM`, `i≤N`, `N→∞` (N before M), `M→0` profinitely, one fixed rational target `q:1`, error
  `≤p^{−j/b(M)}`, `k≤b(M)` a power of one prime, `max u≤p^{j+o(j)}`. General `p≥7` with prime target: conditional (Dickson
  for `q,(q−1)/2`, or Kummer-field GRH).
* **C (same unconditional inputs; every prime `p≥5`, `h∈{4,8}`).** Same conclusion with target `r₁^U : r₂^V` for any two
  primes `r₁,r₂>p+1`, `χ(r₁)=−1`, and all `U,V` in two progressions; such targets are dense on the open edge.

* **D supply (same inputs as C; `p≥5`, `h∈{4,8}`).** At each `1+iM`, `i≤N`, rows in **both** charts of (15) — I: `hAB|1+kP`
  (two-pole, edge ratio), II: `hAB|P+k` (one-pole, direction at the vertex) — with `|v/v₀−1|≤P^{−1/b(M)}` to the same
  `v₀=Q/B₀`, one multiplier prime per chart.
* **D test (CONDITIONAL on rational truncated Vojta (V); elementary at exact equality).** `E(h,p)` holds iff for
  infinitely many `M→∞`, `M→0` profinitely, there is one row (15) at each `1+iM`, `1≤i≤17`, chart free at each i,
  `log k=o(M)`, with `|v_i/v_l−1|≪p^{−δM}` for all pairs; no bound on `v_i`, no height ceiling, no common limit.

* **E (PROVED, elementary; power-close variant CONDITIONAL on (V)).** Rows (15) at `M+1` in one chart and at `M−1` in
  the other, equal reduced ratio, multipliers `k/l→1`, `L=2^{v₂(M)}→∞` (plus the shape/rate condition (18) when the chart
  at `M+1` is I) imply `E(h,p)`; conversely an ordinary lift gives such pairs. No height, gap or odd-prime phase
  hypothesis. In the proof a single pair with `k=l` and `L>16(p+1)(p²+H)` already suffices (note (20)). **Caveat
  (R5b, verified):** for the orientation II at `M+1` (`μ=1`) every such deep pair is already an ordinary Type II row on
  the same labels, so that half of E is the ordinary solution restated; only `μ=p` (with (18)) is a genuinely different target.

* **F (PROVED; upper bound rel. Subspace and S-unit theorems).** In an exact sequence as in E, pairs that do not
  specialise on their own labels (`hAB∤μk+ν`) eventually have `μ=p`, `k=l` and `2^{v₂(M)} ≪_{p,h} log k = o(M)`; so the
  odd part of M must also tend to infinity. A restriction on where a new source could be, not a construction.

None of A–D's constructions reaches a fixed exponent `p^{−δj}`; within one stage of B/C the exponent E is fixed but then `E | j`, so j does
not tend to 1 profinitely inside a stage. I checked that this is why there is no clash with `GEOM` Thm B, `RETURN` §1 or
`INVERT` §1 (which need a fixed δ along `j→1`), nor with the elementary `δ>1/2` spacing argument of `GEOM` §2.

## 2. Hand verification (independent derivations; every displayed step re-derived)

**§1.** Shares sum to h; valuations `(j,j,0)`; `t₁+t₂=kP/(eAB)` has valuation exactly j; `t₃=h/(1+kP)`.

**§2.** `det(w₂,w₁)=1` solvable iff `χ((s−r)(r−t)(t−s))=1`; swap for `p≡3 (4)`; for `p≡1 (4)` the second-moment bound
`s₀²−s₀+1≤p` against `s₀=(p−3)/2` fails for `p≥13`. Lift `(a,b,L,u,v)` consistent mod p because
`det(w₂−w₁,w₁)=det(w₂,w₁)`. (4) gives (2) identically and (3) at `p|n`. Nine roots distinct.

**§3.** S-parts removed first; `ℓ_F≡−F(n₀)/C_F` gives `q_F≡r_F≡−1` at odd S-primes and `q_F≡3 (4)`. At `ℓ_F`:
`q_F≡r_F≡−1`. The ordering argument closes: the root of `E−c_E` is fixed when `ℓ_E` is chosen (so it can avoid every label
and sum root), and a later `c_F` avoids one nonzero class mod each earlier `ℓ_E`. Primes outside the step: ≥17 with ≤12
roots. Pairwise nonproportional.

**§4.** `(−1/k)=−χ(−1)` for both classes of p mod 4. `(ℓ/k)=χ(ℓ)` for odd `ℓ | cd` (reciprocity; the sign exponent
`(ℓ−1)/2·[1+(p−1)/2+(k−1)/2]` is even since `kp≡3 (4)`), and for `ℓ=2` via `kp≡7 (8)`. `q≡−m_i/((a+b)c) (k)`;
`(−k/q)=χ(−1)(q/k)=−(m_i(a+b)c/k)=1` by (6); product `(qq'/k)=(−1/k)(cd/k)=(−χ(−1))²=1` using `χ(cd)=χ(A_iB_i)`.
The L-sign in (6) is free (`L∥a+b`, `L∤hcd m_i`). `(p/q)=1`, so p has order the prime `r_F`; `2^{i−1}` invertible mod
`r_F`; `(D,R)=1`; exact 2-part from (6). All bullets of Thm A follow.

**§§6–7.** `deg F=deg G`; `1+X^E=∏_{m|E}Φ_{2m}(X)`; `X^E≡ℓ^z p≡−1 (q)` and `(E,q−1)=1` give `X≡−1 (q)`; `j/E` odd gives
`X≡−1 (h)`. `gcd(qF(X),G(X))=1` (orders of `−X`; `G(X)≡c (q)`). `(1+X)²(qF+G)=q+1+X+O(X^{min(a,b)})`, hence
`W≡unit·(H+V)` mod `ℓ^{min(a,b)−1}` and the Hensel root `v≡−H`. `⟨p⟩` mod `ℓ^{s+t}` has order `dℓ^t` and contains all
`ℓ^{t−1}` lifts of `p^w` mod `ℓ^{s+1}`, so `θ_t` exists, is a unit and is compatible in t. (10) gives `ℓ^E | qF(X)+G(X)`.
Induction: `gcd(iL,Edℓ^E)=dℓ^t`; the class of the extra prime of E is reduced mod `dℓ^t` and mod R (coprime moduli).
`F/G=1−1/X+O(X^{−2})` gives error `Θ(p^{−j/E})`.

**§8.** Four seeds: replayed. General seed: `(ℓ/q)=1` from `q≡3 (4)`, `q≡−1 (ℓ)`; `w=1` from `q+1≡−ℓp (ℓ^{s+2})`; the
two-form Dickson system is admissible at 2, 3, ℓ, p; `−1/p` is a nonidentity square. Kummer-GRH alternative: **checked
structurally only** (index 2-parts, `−1/p=p^{R−1}` of order R), tail estimates not rederived (same status as the Opus
review of `GEOM` §11).

**§9.** `(r₁/ℓ)=χ(r₁)`; `r_i∤d`; `λ≡−1/p (r_i^{a_i+1})` because `p^{Cr_i}≡1 (r_i^{a_i+1})`; `v_{r_i}(λ^C−1)=a_i`; the U,V
classes exist (`T≥J`); `v_ℓ(Q+B₀)=T`; (12); `χ(QB₀)=(−1)^U=−χ(−1)` in both classes of p. `z=1+Cy` is a unit mod R; (14).
The E-th power map is bijective on `(ℤ/QB₀)^×`, so `X≡−1 (QB₀)`. `G(−1)=c`, `F(−1)=ab` are prime to `r_i`.
`W≡H+B₀Y (ℓ)`, root `≡−H/B₀` mod `λ^{min(a,b)−1}`; `θ_{TE}`; the two classes of E agree modulo `gcd(R,dℓ^t) | C` (both
are 1); `gcd(iL,Edℓ^{TE})=dℓ^t`. `h=4`: `1+kp^j≡4 (8)`. Density of `r₁^U/r₂^V` on two progressions: irrational rotation.

**§10 (R4/R4a).** Chart II rows: shares `(hP/(P+k), hAk/((P+k)N), hBk/((P+k)N))`, valuations `(j,0,0)`, `u∈ℤ[1/p]`.
*§10.1:* `Z^E+λ^E` splits into homogeneous cyclotomic factors; `Z≡−λ (hQB₀)` from `λ^z≡−p`, `E≡z (R)`, `(E,φ)=1` and odd
exponents at h; coprimality as in §6 because `(Z,λ)=1`; labels mod p are `Qλ^n, B₀λ^n`; Hensel with `Y=p^{−j/E}`,
`v≡1/p`; `(r₁/ℓ₋)=χ(r₁)` (reciprocity redone for `ℓ₋≡−p (4r₁)`); `h=4`: `P+k≡4p≡4 (8)`. **M1 (found on R4):** the two
requirements `U≡(ℓ_±−1)/2 (ℓ_±−1)` are compatible iff `v₂(ℓ₊−1)=v₂(ℓ₋−1)`, which "same class mod 8" does not give in the
class 1 mod 8 (`h=8, p≡7 (8)`; `h=4, p≡3 (8)`). R4a adds `ℓ₋≡ℓ₊ mod 2^{1+v₂(ℓ₊−1)}`; this is compatible with
`ℓ₋≡−p (h)` since `ℓ₊≡−p (8)`, and closes the gap. *§10.2:* compared line by line with `RETURN` §§2–3,5. Only the
one-axis rule (K) and the strict-transform support statement are used, with axis `W=p^M` and marks `1+pk_iW^i` or
`k_i+pW^i` (normalised to `1+cW^i`, the constants kept in the integral z). `RETURN`'s use of `v≍1` is replaced by
`|b|,|c|≤1` (from `ht v_i≤log N_i`) and the real relation `ib+lc=0`; both normalised marks are irreducible because
`D|M` gives `gcd(1+iM,iD)=1`; `log gcd(N_i,N_l)=o(M)` from the p-orders of the roots (`i≠l`); then `γ=1` by spacing. I
found no hidden use of η, of a height ceiling on u, or of a common limit. (V) itself is a hypothesis; not audited.
*§10.3:* (17) in both charts with `(α,β)=(p,1),(1,p)`; every inequality re-derived: `xy≫AB` (parity of `hBCd_z=β`);
`A | αBd_z+βd_xd_y`; `z/B→∞` forces B,C bounded, `z=O(√A)` and `hBCT=p`, impossible; hence `x≍A`, `z≍B`, `D,d_x,w`
bounded; bounded B impossible (constant term); `C≫B`, `d_y≪A/B²`, `A≍B²`, `T₁,T₂` bounded; final identity (with the
`d_x` restored in R4a; S10) is positive. `a=b` needs nothing extra. Specialisation: chart I is `GEOM` (3); chart II is
the Type II shell form `m=k | A+B`, `hAB | p+k`.

**§11 (R5).** *§11.1:* `μk≡−νp^{σM}`, `μl≡−νp^{−σM}` in both orientations; integer equality impossible (p-units); the
negative case forces `hAB<p²`, order `<L`, `p^M≡1` and the ordinary mark. (19). `μ=p`: `H≤p²N²/(4AB)=o(L)` and
`|g−f|=f|k/l−1|→0`. `μ=1` Vieta descent: the other root is `<B` (the quadratic is negative at `A=B`), the sum changes
sign modulo f and g, the gcd stays 1, a zero entry is impossible, and at the first sign change
`(s−r)²+4Efg·rs=p²fg`, `s≠r`, so `f,g≤rs≤p²/(4E)` and `H≤p⁴/16`. *§11.2:* X odd, Y even, coprime; splitting
`A=aa'`, `B=bb'`; a prime `q | ab` has `p^{σM}≡−1`, so `2L | q−1`; `Y≡e+ν (L)` gives `v₂(Y)<v₂(L)`; the 2-adic first
mark gives `v₂(hAB)≤v₂(2Y)`, i.e. `h/2 | u` (hence `H≥2`); `fua'=μb+da`, `fub'=μa+cb`, `dc=μ²−H≠0`;
`Φ(a,b)=0` and `Φ(1,1)=2dc+μ(c+d)−νf²u≡0 (L)` with `|Φ(1,1)|≤(2μ+2)|dc|+νH<L`, so `Φ(1,1)=0`; the two displayed
identities; `k₀` integral (`p∤H`); common odd reduced denominator t with `t² | u`; `k₀ | R+S`, `hRS | μk₀+ν`; the
u-coordinate identities of §1/§10 hold without coprimality, giving a genuine decomposition of `h/p`. *§11.3:* marks
linear in `W=p^M` with normalised coefficients of p-order `1` and `−1`; both irreducible after the cover since
`gcd(M±1,D)=1`; `b+c=0` from real logs, then `γρ^b=1` with `ord_p ρ=2`, γ a p-unit, forces `b=0`. Converse checked in
both charts.

**§12 (R6).** *Freezing:* `(hvjR−p)S=pR+j` with `R≤S` gives `(hvR−1)j≤2p`, so `v,j,R,S` and then `k₀,e,t,f,u,H,c,d` are
bounded; `μ=1` is excluded by S14 and `a=b=1` by the restriction; `ab | p^M+1`. *Unit:* `Δ=H(H−p²)≠0`; the conic is
`Pa²+2Qab+Jb²=f²u` at `(a,b)` and at `(1,1)`; `N(Pa+(Q+z)b)=P·f²u`, so `N(U)=1`; scalar part
`b+d(p+c)(a−b)/(f²u)` is an integer because `p+c`, `p+d`, `b−a` are multiples of `fu/t` and `t² | u`; integer trace and
norm 1 make U a unit; `f²u(U−1)∈Lℤ[z]`. Imaginary and split cases give bounded U, hence `a=b=1`. Real case: `U=±ε^n`,
`U≡1` mod `L/2^w` (odd part of `f²u` is invertible), `r | n`, exact 2-power `2^{s+v₂(n/r)}` for `ε^{2n}−1`, so
`n≥rL/2^{w+s}`; `a=λε^n+λ'ε^{−n}` with `λ≠0` gives `log k≍n`. *Upper bound:* if `n≫M`, a fixed D makes the tail
`O(p^{−3M})`; the Subspace product is `≪(p^{−3M}(Y+1))^{1/2}` (S-unit coordinates contribute 1; W contributes
`≤(Y+1)^{1/2}` at the other real place and `≤1` over p) against height `p^{O(M)}`; a linear relation gives a nonzero
Laurent polynomial in `(ε^n,p^M)` since `λX+λ'/X ∤ Y+1`; the S-unit theorem then fixes a ratio of two distinct monomials,
impossible by p-adic growth in Y and real growth in X. The identities were also verified symbolically (`r6_sym.py`).
The Subspace and S-unit theorems are standard published results; I checked hypotheses and the exponent count but did not
consult source statements. Review time for this pin was short (pin 22:57, review 23:01 UTC); every line was nevertheless read
and re-derived.

## 3. Numerical verification (reviewer-coded, independent of the author's code; bounded scratch, not committed)

| check | coverage | independent? |
|---|---|---|
| Note §5 and §8 embedded scripts at R1, R2, R3 | `241 ok`, `131 ok`; four `seed ok` | same engine (author's code) |
| Thm A §§2–4 rebuilt from the text | `(p,h)` ∈ {(7,4),(11,8),(13,4),(17,8),(131,8),(241,8),(241,4),(193,4),(2521,4),(3361,4),(409,4),(23,8)} × 2 seeds: 12 forms integral, nonproportional, no fixed prime divisor (all step primes; all other primes <200); on 60 progression values × 3 rows: (2), (3), `k_i|S_i`, `q_F≡−1 (4p)`, exact 2-part, Jacobi `(p/q_F)=(−k_i/q_F)=1`; 0 failures | independent |
| §2 local triangle | exists for every prime `7≤p<300`; none at `p=5` | independent |
| Thm B §§6–7, index `i=1` | `p=11, ℓ=5, q=719, (a,b,c)=(7,11,17), E=17017`: j (39,540 bits) solving (10) and `j≡1 (4!(q−1)dℓ)`; `ℓ^E | qF(X)+G(X)` verified mod `ℓ^{E+1}`; control phase `j/E+d` gives `v_ℓ=2`; `v≡−H`; `θ_E≡θ_t≡w`; separate q-side `X≡−1 (8q)` | independent |
| Thm D §10.3 (17) | all solutions with the divisor conditions, `A≤6000`, both charts (C engine): `(p,h)=(5,4)`: max A 61/11 (I/II); `(7,4)`: 316/23; `(11,8)`: 393/23; `(13,4)`: 197/27; `(17,8)`: 71/71; none in `(400,6000]`; also Python scan `A≤300–500` at `p=29,131,193,241,2521` (inconclusive there: bound not reached) | independent |
| Thm D Ramsey step | exhaustive over all 2-colourings: least N with a monochromatic `{a,b,a+b,2a+b}` is 17 if `a=b` allowed (16 fails); with `a≠b` no `N≤21` | independent (note's script also replayed: `17 ok`) |
| Thm E §11 | note's F2 example `8/241, M=24, (357,11,23)` (I at 25, II at 23) by modular exponentiation; on **all** real reflected pairs with `k=l`, both orientations, `A≤300–700`, 11 `(p,h)` pairs: splitting, `a,b≡1 (L)` with the exact `L=2^{v₂(M)}` forced by the involution of `⟨p⟩`, `d,c∈ℤ`, `dc=μ²−H`, `Φ(a,b)=0`, `Φ(1,1)≡0 (L)`; when `p^M≡1` the recipe's `(R,S,k₀)` is an exact (Fraction) decomposition; at `8/11,17,131,241` no `p^M≡1` pair and `L≤8`. Descent bound: all `(A,B,k,l)`, `μ=1`, `A≤300–600`, 8 `(p,h)`: `4E·max(f,g)≤p²`, `H≤p⁴/16` | independent |
| Thm C §§9.1–9.2 | `(p,h)` ∈ {(5,4),(7,8),(131,8),(241,8),(17,8),(11,8),(13,4),(193,4),(2521,4)}: ℓ found, `(r₁/ℓ)=−1`, `r_i∤d`, U solved, (12); (13), `gcd(z,R)=1`, (14) with truncated exponents `n_i≤6` | independent |

**Not covered numerically (stated limits).** No actual 12-prime value for Thm A and hence no end-to-end Thm A row from the
proof's recipe (the two §5 instances are found by search and test only the determinant/order pattern, as the note says).
For Thm B, indices `i≥2` need `E≈ℓ^{t}` with t of the size of the previous E; for Thm C even `i=1` needs
`j≡1 (φ(r₁^U r₂^V))` with `U≥10⁹`. Thm D supply (§10.1) is likewise beyond computation. These parts rest on the hand verification of §2 above. The Thm B
run at `p=11` completed; three further seeds (`p=131,241,17`, larger E) did **not** finish within the 900 s bound and
are not counted as coverage. The §10.3 scan is evidence for boundedness at small p only; the proof is the hand check. For Thm E the decisive regime
(a pair with `p^M≢1` and L above (20)) needs prime factors `≡1 mod 2L>2p⁵` and was not reached; it rests on the proof.

## 4. Screens F1–F4 and scope

* **F1.** A uses (3), B the nonresidue `(p/q)=−1`, C `χ(r₁)=−1`: each uses a nontrivial character at a prime base. Agreed.
  (Earlier `.live` question: the mixed quadric `g(kf−1)=p(k+f)+p²+1` forces `(p/g)=−1`; verified; it is not in the pin.)
* **F2.** A–C hold at the four `8/p` failures. They are falsifiers of weakened tests, correctly labelled; the `h=4` sharp
  2-part remark (`8∤1+kp^j`) is correct but, as the note says, does not block fresh `h=8` constructions.
* **F3/F4.** Out of scope as stated (prime base; no restriction to (★)/gstar lines).

## 5. Fix list

No MUST at any pin. SHOULD items S1–S5 (L∈S wording; multiplicities in `(cd/k)`; "weakened test" wording; ternary
Vinogradov suffices instead of GTZ; "E fixed per stage") were raised on R1/R2 and are **fixed in R3** (diff checked).
S7 (§0 merged B with C) and S8 (Thm C quantifiers) were raised on R3 and are **fixed in R4**. On R4: **M1** (MUST, the
2-adic compatibility of the two U-classes in §10.1) and **S10** (missing `d_x` in the last display of §10.3) — both
**fixed in R4a** `3fc484d1f` (diff of two lines, checked). Pre-pin questions Q4 (Ramsey needs `a=b`), Q5 (channel II is
outside `RETURN`'s stated hypotheses, so the factor step must be re-proved), Q6 (rate in M; phases) are answered in §10.
Nothing open at R4a/R4b. On R5 (pre-pin E1–E4 answered in the text): no MUST; **S11** put the finite form of E (single pair,
`k=l`, `L>16(p+1)(p²+H)`; for `μ=1`, `L>(p+1)(p⁴+16p²)`) in the statement; **S12** say `H≥2` because `h/2 | u`;
**S13** mark E in §0 as an equivalent target not proposed for STATUS (the note's Triage METHOD-CX describes A–D).
All three are **fixed in R5a** `b387ba29b`; the finite form was re-checked (negative case uses `H=0`: `ord<hAB<p²<L`;
`μ=1`: `16(p+1)(p²+p⁴/16)=(p+1)(p⁴+16p²)`). **S14** (raised on R5a from the author's `.live` remark, verified
independently): for `μ=1` the positive branch of §11.2 is empty under (20) — the note's argument `dc=1−H<0 ⇒ (1+d)(1+c)≤0`
is correct; my own check: `R+S=tf(2e+p)` against `RS=(e+p)t²/u≤(e+p)/2` violates `R+S≤RS+1`. So every deep `μ=1` pair
with `k=l` is already the ordinary Type II row on the original labels (`k<p`, `hAB<p²`, `hAB | p+k`); only `μ=p` can
carry non-ordinary pairs. **Fixed in R5b** `869c9bdec`. Nothing open at R5b. On R6: no MUST;
**S15** say that F inherits E's hypothesis (18) (it is what lets §11.2 run before the freezing step); **S16** say that the
constant in (21) depends only on `p,h` because the frozen tuples form a finite set. Both are wording only.
Early `.live` exchanges (not in any pin): diagonal `a=B` of the mixed quadric is vacuous at `h=4`, `p≡1 (4)`; a mixed
contact exists at `8/241` (author's own example, replayed); both were conceded/used by the author before pinning.

## 6. Reviewer independence

I originated no argument in the note. Reviewer scratch (`RCONTACT-scratch/mixed0.py, r1_check.py, r2_check.py,
r3_check.py, r4_check.py, r4scan.c, ramsey.py, r5_pre.py, r5_check.py, r5_desc.py, r6_sym.py`) only re-implements the note's constructions from its text. No Lean. No external sources consulted; the
cited prime-pattern theorem (ternary `p₁+p₂−p₃=1`, or Green–Tao) and Dirichlet are standard; their statements were not
re-audited. Dickson and Kummer-field GRH are hypotheses.
