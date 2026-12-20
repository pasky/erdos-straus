# DRIFT — z113 cross-lab hostile review (Claude Opus 5.5, XREVB)

**Overall: ACCEPT (as scoped), with optional clarifications only.** No error found in any PROVED or CERTIFIED claim; the
CONDITIONAL parts state their hypotheses (rational truncated Vojta (V); Dickson + Dirichlet; unverified openai/math
family-385 EMW and Beal inputs) and I found no place where a conditional statement is used as unconditional. This is
the owed cross-lab review (author GPT Astra; prior review same-model Astra, `REVIEW_DRIFT.md`, read only after forming
the verdicts below). Internal review only; not externally refereed. No ES claim, no supply claim.

* Reviewed: `notes/z112/DRIFT.md` at main `8d6d77ed1ccdd18a012cda43347bdfb4eca50356`, blob
  `6a3a0b969cf50a0e4d522eae87399a654ae89306` = final author pin `3e3e7c4b24c121636931feed500a2056d8b4d9bf`.
* Not done: verification of the EMW / Beal manuscripts themselves (only their *use* was checked for internal
  consistency); a full re-derivation of the minimal-small-base Vojta formalism of `notes/z109/RETURN.md` §2 on which
  §§4–6,13–14 rest; priority search.

## Section verdicts

| § | Label in note | Verdict | What I checked |
|---|---|---|---|
| 0–1 | — | ACCEPT | Labels match the sections; every conditional input is named, manuscripts flagged unverified with pins/blobs. |
| 2 | PROVED (elementary) | **ACCEPT** | Full hand derivation, below. |
| 3 | PROVED rel. MIRROR §§7.1,10.1 | **ACCEPT** | Read MIRROR §7.1 descent; the `log H≥εX ⇒ i→∞ ⇒ log B≫X` contradiction and nonsquareness of Δ (z∣4, both halves even, `H=(p²+1)²`, `A≥p²B+1`) re-derived. |
| 4–6 | CONDITIONAL on (V) | ACCEPT (structural) | §4.2: descent of `ω=dlog Z/√Δ` (ρ∈K(√Δ), `Z·Z̄=T/p²`), norm–residue argument forcing all `b_i=0`; §6: `kx²≡l`, `hAB∣Gx²−F` re-derived. Did not re-audit every resolution step. |
| 7 | PROVED rel. QR + five-slice theorem | **ACCEPT** | Full hand derivation + exhaustive computer test (below). |
| 8 finite | CERTIFIED | **ACCEPT** | Independent replay (different engine). |
| 8 family | CONDITIONAL on Dickson (+Dirichlet) | **ACCEPT** | Every local-admissibility and sign step re-derived. |
| 9–11 | CONDITIONAL on EMW (unverified) | ACCEPT (conditional) | Constants, identities, elementary reductions, final inequality. |
| 12 | CONDITIONAL on Beal dihedral (unverified) (+§9 for the application) | ACCEPT (conditional) | (20) algebra, size bookkeeping, (21) numerics. |
| 13–14 | CONDITIONAL on (V), rel. RETURN, CONTACT | ACCEPT (structural) | §13.4 limit reading; §14.2 algebra (26), critical point, fibre-product irreducibility. |

## §2 odd-prime shortening (PROVED) — hostile derivation

Marks with `k=l`, M even: `p^M≡−pk` and `pk·p^M≡−1 (hAB)` give `p²k²≡1`, and `p^M≡1 (8)` gives `pk≡−1 (h)`, so
`(pk−1)/2` is odd; each odd prime power of AB lies wholly on one of the coprime halves and the 2-part of AB plus `h/4`
on the `u`-side, whence `h/4∣u`. `p^{2M}−1=D·Σ_{i<r}p^{2mi}` and the sum is `≡r≢0` at every prime of D (r∤D), so
`v_ℓ(hAB)≤v_ℓ(D)` there and `z↦z₀` is the full D-part, multiplicative, `hA₀B₀∣D`. Other primes of AB have `r∣ord`, so
`≡1 (r)`, hence each label component ≡ its 0-part mod r. Then both identities in (4) hold mod r; all three sides are
nonnegative and `<r` by (3) (`N₀≤A₀B₀+1≤D+1`, `2e a₀b₀+1≤(2D+1)e`), so exact; `p∤F ⇒ F∣N₀`.
Marks at m: `p^M≡p^m (hA₀B₀)` (r odd, `p^{2m}≡1`), so it suffices that `pk₀≡pk (hA₀B₀)`: at odd ℓ both are `≡±1` to
the full retained power on the same side; at 2, `pk−pk₀=2u a′₀b′₀(odd−1)` is divisible by `h·2^{v₂(A₀B₀)}`. The sign
detail is correct for any odd p: `k₀≡−p^{m−1}≡−p (h)`, `(k₀/q)=(−1/q)(p/q)` and the two reciprocity signs multiply to
`(−1/q)` because `(k₀+p−2)/2` is odd, so `(q/k₀)=(q/p)`; at 2 use `k₀≡−p (8)`. With `A₀≡−B₀ (k₀)` this gives
`(A₀B₀/p)=−(−1/p)`, contradicting `p∣N₀`. Ordinary case m=2: `1/(vA₀B₀)+1/(pvFA₀)+1/(pvFB₀)=(pF+N₀)/(pvFA₀B₀)=h/p`.
`H=4euF²≥F max(e,u)`, so `H=o(r)` suffices. No gap.

## §7 coupled charges (PROVED) — hostile derivation and test

* Payment: charge one ⇔ `t∣q+1`. `p+t=(ta−1)w ⇒ p=K(t,a,w)` (HJ continuant, middle a) with `A*=ta−1=q`,
  `(ta−1)(aw−1)=ap+1 ⇒ χ(aw−1)=χ(q)=−1`; so a length-3 word with negative symbol, ES by `DEDEKIND_ES.md` Thm 4.5
  (letters 1 via §4.2 boundary, i.e. a negative divisor of `p+1`). `pt+1=(ta−1)(tb−1) ⇒ p=K(a,t,b)`. Correct.
* `B<Q`: at `t=[−p]_Q<Q` the charge `[−Q]_t≤t<Q`. Every q is coprime to t (`gcd(N,t)=gcd(p,t)=1`), so `[−q]_t≤t−1`,
  hence a mark needs `t≥B+1`; even t gives `t/(t,q+1)≤t/2`. Non-wrapping: `[d]_t=c≤j`, prime `ℓ<t/j ⇒ ℓc<t`, and
  inductively `Sc≤j`, and backwards `Sb≤j`; `Scb≡1 (t)`, S even ⇒ n odd ≥1. For `t≡3 (4)`: `χ(q)=(p/q)=(−t/q)=(q/t)=(c/t)`
  on both rows; n square ⇒ every odd ℓ∣c has `(ℓ/t)=(−t/ℓ)=(n/ℓ)=1`; 2: `t≡7 (8)` fine, `t≡3 (8)` ⇒ `p+t≡pt+1≡4 (8)`,
  so `4∣S` and c odd. Contradiction. The strip bounds `j²≥2(1+t)`, `j²≥4(1+3t)` follow. Correct.
* **Independent computer test** (`scripts/z113_xrevb_drift7.c`, C, trial division, all primes `p≡1 (8)`, `p≤40000`, both
  rows, all `t<p`, all negative *divisors*): with `B_t` = least charge at index t (the argument is local in t), in all
  **32 973** cases with `2≤B_t`, `t<2B_t` the index was odd, and all **65 375** negative divisors q of `N/S` satisfied every
  clause of (10) (bounds, `n` odd, `j²≥S(1+nt)`, `n` nonsquare when `t≡3 (4)`); `B<Q` held at every p. 0 failures.
  (No p in range has global `B≥2`; every one is paid already at `t=1` or by a charge one, consistent with ES.)

## §8 (CERTIFIED example; Dickson family)

* Replay by my own engine (`scripts/z113_xrevb_drift8.py`: Miller–Rabin + Pollard ρ, Euler criterion; not the
  author's trial division): `p=31398620306089` prime, `≡169 (840)`, `Q=41`; `p+49=2·103·152420486923`,
  `49p+1=2·691·1113265119391`, the four odd primes negative and `≡103 (196)`; the charges over all negative divisors at
  t=49 have minimum exactly **39**, so `j=10`, `S=2`, `j²=100=2(t+1)`. The global minimum at this p is 1 (`p+1` has the
  negative prime 19262957243) — consistent with the note's "not a value of the global minimum".
* Family: `t=2d²−1≡1 (8)`, `≡1 (3)`; `W≡Z≡1/(2d)≡d (t)` and `≡−d (4)`; `χ=(−1/q)(t/d)=(−1/q)(−1/d)=−1` because
  `d≡1, q≡3 (4)`. Negative divisors have classes `d,2d` (mutually inverse), charges `t−d, t−2d, t` (`gcd(t,d+1)=1`,
  `gcd(2t,2d+1)=1`), `B=t−2d`, `t<2B ⇔ 2d²−4d−1>0`. Small-prime feasibility (ℓ=3: units at p=1; ℓ=5: `5∤t` and squares
  are self-inverse; ℓ≥7 by count); `Q>2L+3` and the hard class mod 840; at u, v the off-index rows are units since
  `|x−t|,|tx−1|,t²−1<u,v`; f divides no strip value; `4Hmw−H−w=p` is Type II. Admissibility: ≤2L forms below ℓ, unit
  slopes, distinct roots `0,−t,−1/t,−x,−1/x` except the suppressed duplicate. Off-index rows: removed primes are `<Q`,
  and `χ(p+x)=χ(x)=1`, `χ(px+1)=1`, so the single remaining prime is positive. Correct relative to Dickson.

## §§9–14 (CONDITIONAL) — checks performed

* Constants: `1−R/(6Y)=(5−√10)/9=0.20419…`; `R/(6J_∞)=0.5893>0.58`; §11 threshold `(6J_∞/R−1)/17=0.040992>0.04`
  and `d/dg(RHS−LHS)=J_∞/2−R<0`. **Fragility note:** the rate 0.48 is only just above the implied threshold
  `δ*=(1−0.040992)/2=0.47950`; any loss in the inactive-place accounting (11R/12 at primes of V, R/2 at primes of
  `sf(U−V)`) would break it. This is honestly computed, not an error.
* §11 bookkeeping: `log rad G=o(log P)` because `G∣R₀=abkP`, which gives `log sf(U−V)≤(γ+o(1))log P` and
  `m_p log p=Z+o(log P)`; `C,e≤P^{γ+o(1)}` from `I₋≠0`. The phase step uses `λ(hab)∣lcm(1,…,hL)` (every prime power of
  `hab` divides `ha` or `hb`). Correct.
* Identities verified symbolically (`scripts/z113_xrevb_identities.py`, SymPy): (17) `ds=euF²−p²` and both signed
  quadratic forms for p; the two §10 completed-square identities; §11 `S=R₀+C`.
* §12: (20) re-derived; `log|n|≤(.01+o(1))X`; `Y₀≥log|T₀|≥log V−o(X)≥(.495−o(1))X` because `|T₀|≥V/w`;
  `(.17311−1/6)·.495=.00319>(10/39)·.01=.00256`. Uses of B:`eq:master`, `lem:F4good`, `lem:F4off` not verified against
  the manuscript by me.
* §13.4: `−(1+λ)=c(1−λ)` at ∞ and `1=−c` at p — incompatible for λ>0, rational c forces rational λ. §14.2: (26) and
  `x∈K(y,S)` re-derived; `∂_y log x=0 ⇔ y=−3`, `∂_S log x=0 ⇔ S=1`; the critical fibre is the fibre product of degree-3
  and degree-4 covers of the τ-line, irreducible by coprime degrees, and the argument correctly stays in the algebraic
  local ring. Correct at the level checked.

## Optional clarifications (not required)

1. §8 item 1 writes `B=t−2d` for the **local** minimum at index t, whereas §7's B is the global minimum. The Scope says
   so; writing `B_t` in §8 would prevent conflation.
2. §11: record the threshold `δ*≈0.4795` next to "δ≥0.48".
3. §7: state the convention `[x]_t∈[1,t]` (used at t=1).

## Master-file quotes

All master quotes of DRIFT (WAVES z112, FRONTIER GEOM and MIRROR bullets) are consistent with the note; see
`EXPORT_OPUS.md` for one wording fix in the WAVES line on §§2,7–8. No ISSUE filed.

Replay (all ≤1 GB; seconds, the C test ≈35 s):
```
uv run --offline --no-project python -B scripts/z113_xrevb_drift8.py
gcc -O2 -o /tmp/t7 scripts/z113_xrevb_drift7.c -lm && /tmp/t7 40000 | tail -1
uv run --offline --no-project --with sympy python -B scripts/z113_xrevb_identities.py
```
