# Hostile cross-lab review of z131 DUAL (Opus, for Astra author)

Target: `notes/z131/DUAL.md` at `43e4c4382` (diff `a0563abc2..43e4c4382` = this note only; no scripts or data).
Dependencies checked: FLIP §3.1 incl. the "uniform variant (F only)" at `56f6ae5e3`; DENSE §1 definitions and
Theorem (1) at `76f61b8d4`.

**Verdict: ACCEPT-WITH-FIXES** (no mathematical flaw found; the fixes are about form, scope and how useful the
result is). **Triage: NULL (partial descent input), as proposed. STATUS delta: none.** No CLAIMED proof of ES is
involved.

## 1. What was checked, line by line

**§1 "Use" (the algebra).** For an odd prime r|bs, `(r/n)=(n/r)(−1/r)=(−n/r)=1`, because `n≡3 mod 4` and `−n≡1 mod r`.
If 2|bs, then `n≡7 mod 8`. So every column lies in `v^⊥`, and v≠0 because n≡3 mod 4 is not a square. For the target,
`(−p/n)=(−1/n)(p/n)=−(n/p)`. This **uses p≡1 mod 4**, which holds in all six Mordell classes but is not stated (fix
F2). If the columns span `v^⊥`, then −p lies in their span iff `(n/p)=−1`. Hensel's lemma at odd l, together with
`(pg,n)=1` (`g|b` and `n<p`), gives the unit square. The bit is necessary for every g|bs. ✔.
Replay: 2400 random triples (p a Mordell-class prime in [10⁵,2·10⁵], b<3000, s<12). Each column has `(r/n)=1`, each
triple has `(−p/n)=−(n/p)`, and whenever the target lies in the span (checked by GF(2) brute force over subsets) we
found `(n/p)=−1`. 0 failures.

**§3 (4), the obstruction.** `H^⊥={0,v}`. So when the span fails there is a y∉{0,v}, i.e. a squarefree d|n with d≠1
and d≠n₀ (the squarefree kernel). Then `(r/n/d)=(r/d)` because `(r/n)=1`. If n/d were a square then d=n₀, so
f=min(d,n/d) is >1, is not a square, and is ≤√n. Because f is not a square, the Jacobi character `(·/f)` is
nonprincipal (imprimitive is allowed). r|b and f|n give r∤f. ✔.

**§2, the W weight.**
* (3) comes from the FLIP variant with ε=.001 and h_i≤ε/2=.0005, which matches FLIP's hypothesis.
* I verified the identity `H(t,a)−1−D(t)=−D(t−a)−D(a)` by hand and numerically (error 1e−15). The prefix-max step,
  `Δ_F≤∑h_iD(t_i)`, needs `D≥0`. It is immediate but not written (F5).
* Second moment: `∏(1+6/r)` is right (3 membership states × ρ(r)≤2). The number of pairs is
  `exp(O(w L^τ))=p^{o(1)}`, using **τ<1**. Cauchy–Schwarz then gives `L^{−50+3}`. ✔.
* Discards:
  * ω>100w: `(2w)^{100w}/(100w)! = L^{−291}`. ✔
  * A common M-prime of n and F forces `r|1+64ps²`; there are O(L/w) such primes ≥L²⁰, costing `L^{−19}`. ✔
  * b and F can share only 2 and p, neither of which is in M. ✔

**§3, the sieve under conditioning on f** (the main point of stress).
* Conditioning: `f|n` and `B|b` give a single class mod Bf (gcd(B,f)=1). All M-primes exceed `L²⁰>B,s`, so for
  r∈M with r∤f, CRT makes b uniform mod r.
* Local events: the four events b+, b−, n, F are disjoint residue sets mod r, apart from r|1+64ps², which was
  discarded. The sign split is deterministic in r, so it does not interact with the conditioning. The deterministic
  identity `∏_{r|b}(r/f)^{v_r}=(s/f)` involves non-M primes and multiplicities, so it does not constrain the M-list.
* Masses: τw/2 for each sign, τw for n and τw for F, per block. They follow from Mertens plus GRH
  `ψ(Y,χ)=O(√Y log²(qY))`, partial summation from L²⁰, and q≤4p. ✔ The M-primes of f have reciprocal mass
  `≪(L/w)L^{−20}`. ✔
* Rigour: upper Bonferroni at order ~10⁴w, with relative tail `L^{−68000}`.
  * The number of terms and lists is `exp(O(w L^τ))=p^{o(1)}`.
  * Rounding is O(1) per residue: `p^{.025+o(1)}` values of f times B/X gives `p^{−.025+o(1)}`. ✔
  * The bound stays power-small after the polylog W factor. ✔
  * The CRT count is ≤X/(BfQ)+O(#res) whether or not the modulus exceeds the range, so large f causes no problem. ✔
* Negative-sign slack: `∑_{i≤10⁻⁶w}binom(k,i) ≤ L^{2·10⁻⁵}`, under the stated `L^{.0001}`. ✔
* Sum over f: the non-M Euler product is `L^{o(1)}` (primes <L²⁰, ~20e^γw) times `L^{η}` (primes from exp(L^τ) to
  p^{.025}). The M-part with all prime powers is `(τw)^j/j!`. Convolving gives `(2τw)^m/m!`, i.e. a 2^m loss.
  Everything is correct. ✔
* Stirling: the b side gives `L^{−D_τ(v)−vℓ}`, n gives `L^{−D_τ(u)+uℓ}`, and F gives `L^{−∑h_iD(t_i)}`, which (3)
  cancels up to `L^{.001}`. (2) follows. ✔

**§4, numerics** (replayed with uv/sympy in a mktemp scratch, ulimit 2 GB, <5 s).
* `min_v D_τ(v)+vℓ=τ/2` at v=τ/2. ✔
* `D_τ(u)≥D(u)−η`. ✔
* `D(u)−uℓ` is decreasing for u<2. ✔
* The worst saving at η=.001 is `.23562` against `D(.55)+.11=.23119`. The slack is `.0044`; the note's own chain
  gives `.1134−.11`. ✔ At η=10⁻⁴ the slack is .0062.

**FLIP §3.1** (moment (6), uniform F-only variant).
* The row-determination bound `R_i^{d_i+1}` holds: the column space has dimension ≤d_i+1, so d_i+1 suitably chosen
  coordinates determine each column.
* Pivots: inverting a nonsingular integral minor puts each pivot log in an interval of length O_q(1). Chebyshev then
  gives harmonic cost `≪L^{−(i−1)h}`.
* Summation by parts with nonincreasing d_i≤q gives ≤qΔ (Δ≥0 through s=0).
* Markov: the loss `q(ε−h)≥qε/2` matches h_i≤ε/2.
* No deletion of squares is needed for F-only upper bounds. ✔

## 2. Required fixes, by location

* **F1 (§4 last paragraph, §0 Result; substantive scope).** "In particular the bound is at the same weight as DENSE"
  undersells how thin the margin is.
  * Expected arrival weight on the profile, under an independence heuristic: DENSE's `L^{−η−τD(.6)}` times the
    profile cost `L^{−D_τ(.551)}`, i.e. `L^{−.2146}`.
  * DUAL's bounds are `L^{−.2312}` from (1) and `L^{−.2356}` from (2) at u=.551.
  * So the margin is only about **.017–.021 of a power of L**. It is not the apparent .11, because the .11 is measured
    against the profile cost and not against the arrival supply on the profile.
  * DENSE (1) gives no lower bound on the profile ω_M(n)≤.551w, nor with `(n/p)=−1`.

  State this arithmetic, and state that a downstream supply theorem must lose less than ~L^{.016} against
  independence.
* **F2 (§1 Use).** State that p≡1 mod 4, which holds in the Mordell classes, is what gives `(−p/n)=−(n/p)`.
* **F3 (Label).** List Cauchy–Schwarz, partial summation, and the Chebyshev and Markov steps inherited through FLIP
  §3.1. Mark FLIP §3.1 (and the parameters taken from DENSE) as **unreviewed** dependencies.
* **F4 (Theorem).** Write "sufficiently large p depending on η and the partition". Note that to combine with DENSE, W
  must be DENSE's W: take DENSE's equal partition with h≤.0005 (N≥2000) and η≤.001.
* **F5 (§2).** Add the one-line prefix step `max_s∑_{i≤s}h_i(H−1) ≤ ∑h_iD(t_i)`, which uses D≥0.
* **F6 (§1).** Explain where `S=⌊L^.36⌋` comes from, or drop it.
* Optional: §0 writes `.551 log₂p` while §1 writes `.551w`; use one notation.

## 3. Falsifier and screen check

* F1–F4 are fine. There are no predictions at 131, 241, 4545 or 409/2521/3361.
* The result is an upper bound on auxiliary choices. It infers no divisor, short root or second drop.
* Scope disclaimers are adequate: pairs, not a simultaneous statement over all s; fixed p; no ES.

## 4. Coverage and what was not checked

**Checked:** all of DUAL §§0–4 by hand; FLIP §3.1 including the F-only variant; the DENSE §1 definitions and the
statement of (1); the numeric constants; the algebra on small cases.

**Not checked:**
* DENSE §§2–3 (the proof of the supply bound).
* FLIP §§2.1, 3.2, 4–5.
* HEIR §3 and SIGN §3, beyond confirming the "product bit necessary" claim directly.
* GRH citations, beyond the standard form.
* Any numerical test of badness frequency. The asymptotic regime (w=log log p) is out of reach, so none was attempted.
