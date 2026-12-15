# REVIEW_CONTACT — cross-lab hostile review of `notes/z110/CONTACT.md` (z110, programme CONTACT)

Reviewer: RCONTACT (Claude, other lab than the Astra author; independent, not an author of any CONTACT argument).
ES is OPEN. Nothing reviewed here proves or claims ES, ES for large primes, or any fixed-rate contact.

## 0. Verdict table

| pin (full SHA) | content | verdict |
|---|---|---|
| `4f7c626de7287ad8648225b1eff4c9cc22198e8f` (R1) | §§0–5, Theorem A | ACCEPT at label CONDITIONAL on Dickson (12 forms); no MUST |
| `301e53da7fc0c66f819043cab89a3d06634dc7ce` (R2) | §§0,6–8, Theorem B | ACCEPT at labels (PROVED rel. Dirichlet + ternary prime pattern at the four `(8,p)`; CONDITIONAL elsewhere); no MUST |
| `3df8ac68c178743768a86900ab983492ac9d393d` (R3) | §9 Theorem C; S1–S5 edits | ACCEPT at label PROVED rel. Dirichlet + ternary prime pattern; no MUST; S7–S8 wording open |

Ancestry `8167c131b → 4f7c626de → 301e53da7 → 3df8ac68c` verified with `git merge-base --is-ancestor`. The full scoped diff
`8167c131b..3df8ac68c` is the single file `notes/z110/CONTACT.md` (287 lines; no scripts, no data); `git diff --check` clean.
Triage METHOD-CX and "STATUS delta: none" are agreed: Theorems A–C are **direct F2 falsifiers** (they hold at
`8/11, 8/17, 8/131, 8/241`, where E fails), so they limit how far the z108–z109 sufficient tests can be weakened. They
are not evidence towards `E(4,p)` at any prime.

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

None of A–C reaches a fixed exponent `p^{−δj}`; within one stage of B/C the exponent E is fixed but then `E | j`, so j does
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

## 3. Numerical verification (reviewer-coded, independent of the author's code; bounded scratch, not committed)

| check | coverage | independent? |
|---|---|---|
| Note §5 and §8 embedded scripts at R1, R2, R3 | `241 ok`, `131 ok`; four `seed ok` | same engine (author's code) |
| Thm A §§2–4 rebuilt from the text | `(p,h)` ∈ {(7,4),(11,8),(13,4),(17,8),(131,8),(241,8),(241,4),(193,4),(2521,4),(3361,4),(409,4),(23,8)} × 2 seeds: 12 forms integral, nonproportional, no fixed prime divisor (all step primes; all other primes <200); on 60 progression values × 3 rows: (2), (3), `k_i|S_i`, `q_F≡−1 (4p)`, exact 2-part, Jacobi `(p/q_F)=(−k_i/q_F)=1`; 0 failures | independent |
| §2 local triangle | exists for every prime `7≤p<300`; none at `p=5` | independent |
| Thm B §§6–7, index `i=1` | `p=11, ℓ=5, q=719, (a,b,c)=(7,11,17), E=17017`: j (39,540 bits) solving (10) and `j≡1 (4!(q−1)dℓ)`; `ℓ^E | qF(X)+G(X)` verified mod `ℓ^{E+1}`; control phase `j/E+d` gives `v_ℓ=2`; `v≡−H`; `θ_E≡θ_t≡w`; separate q-side `X≡−1 (8q)` | independent |
| Thm C §§9.1–9.2 | `(p,h)` ∈ {(5,4),(7,8),(131,8),(241,8),(17,8),(11,8),(13,4),(193,4),(2521,4)}: ℓ found, `(r₁/ℓ)=−1`, `r_i∤d`, U solved, (12); (13), `gcd(z,R)=1`, (14) with truncated exponents `n_i≤6` | independent |

**Not covered numerically (stated limits).** No actual 12-prime value for Thm A and hence no end-to-end Thm A row from the
proof's recipe (the two §5 instances are found by search and test only the determinant/order pattern, as the note says).
For Thm B, indices `i≥2` need `E≈ℓ^{t}` with t of the size of the previous E; for Thm C even `i=1` needs
`j≡1 (φ(r₁^U r₂^V))` with `U≥10⁹`. These parts rest on the hand verification of §2 above. The first Thm B run completed;
further seeds were started under a time bound and are reported only if they finished (see `CONTACT.review`).

## 4. Screens F1–F4 and scope

* **F1.** A uses (3), B the nonresidue `(p/q)=−1`, C `χ(r₁)=−1`: each uses a nontrivial character at a prime base. Agreed.
  (Earlier `.live` question: the mixed quadric `g(kf−1)=p(k+f)+p²+1` forces `(p/g)=−1`; verified; it is not in the pin.)
* **F2.** A–C hold at the four `8/p` failures. They are falsifiers of weakened tests, correctly labelled; the `h=4` sharp
  2-part remark (`8∤1+kp^j`) is correct but, as the note says, does not block fresh `h=8` constructions.
* **F3/F4.** Out of scope as stated (prime base; no restriction to (★)/gstar lines).

## 5. Fix list

No MUST at any pin. SHOULD items S1–S5 (L∈S wording; multiplicities in `(cd/k)`; "weakened test" wording; ternary
Vinogradov suffices instead of GTZ; "E fixed per stage") were raised on R1/R2 and are **fixed in R3** (diff checked).
Open SHOULD on R3: **S7** §0 "Result B–C … every prime p≥5" merges Thm C with Thm B (B alone is the four `(8,p)` plus a
conditional extension); **S8** §9 should say "(7) with q replaced by `Q/B₀`, `k=λ^E`, quantifiers of Thm B".
Early `.live` exchanges (not in any pin): diagonal `a=B` of the mixed quadric is vacuous at `h=4`, `p≡1 (4)`; a mixed
contact exists at `8/241` (author's own example, replayed); both were conceded/used by the author before pinning.

## 6. Reviewer independence

I originated no argument in the note. Reviewer scratch (`RCONTACT-scratch/mixed0.py, r1_check.py, r2_check.py,
r3_check.py`) only re-implements the note's constructions from its text. No Lean. No external sources consulted; the
cited prime-pattern theorem (ternary `p₁+p₂−p₃=1`, or Green–Tao) and Dirichlet are standard; their statements were not
re-audited. Dickson and Kummer-field GRH are hypotheses.
