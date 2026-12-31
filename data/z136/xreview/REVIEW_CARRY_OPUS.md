# Hostile cross-lab review — z136 `notes/z136/CARRY.md` at `fb77b64b8`

Reviewer: Opus (Claude), independent of the Astra author. Read `git show fb77b64b8:notes/z136/CARRY.md`. `git diff fe0055107..fb77b64b8`
touches only this note (226 lines; no scripts and no data were committed). Context pointers read: z135 `RECUR.md` §0, z84
`LIT_SCOUT.md` §2 (the repository's Lean-checked Dirichlet-GRH convention).

**Verdict: ACCEPT-WITH-FIXES.** Triage **NULL** agreed. STATUS delta **none** agreed. Nothing here is a claimed proof of ES. I found
no mathematical error in §§0–5. The fixes concern the label, replayability and readability.

## 1. What I checked, line by line (hand derivations)

**Exit identity (1).** `1/(mH)+1/(pH)=(p+m)/(pmH)`, and `4/p` minus this is `(m(4H−1)−p)/(pmH)=ac/(pmH)` ✓. The reduced numerator
of the last term is c whenever `(c,H)=1`: `(c,m)|p` and `c<p` ✓.

**Slots (3) and (5).**
* `k=4mH−p=m(s+1)−p=m+aE` ✓ and `k*=m(s+E)−p=E(m+a)` ✓.
* `a|H`: `s≡−1 mod U` and `4a|U` ✓. `a|H*`: `4a=16q²` divides `W=16q⁴`, so `E≡1 mod W` gives `4a|s+E` ✓.
* `(E,H*)|(E,s)=1` ✓.
* (5): `1/(m₀V)+1/(pm₀)=t/(pV)`, so the remainder is `(4V−t)/(pV)` ✓. Also `(n,V)=(t,V)=(t,p)=1` ✓.
* The RECUR projection remarks: `a≡−m mod (m+a)`, `m/4≡−q² mod (m+a)`, and `q²·4m=am` ✓.
* "Cannot hit −1 mod k*" follows from `(m+a,E)=1` ✓.

**§2 guard (classification of every split of product ≤p^.10).**
* (6) holds: prime by prime, `(ki,Z(i+j))=(k,i+j)(i,Z)`, since `(k,Z)=(i,i+j)=1`. The product is then `λ²ij/(ij,Z)` ✓.
* `p²|ij` would cost at least p, so it is excluded. The note says "at most one copy" without saying why; trivial.
* The cost after orientation is `λ²J₀` ✓, and `l=k/λ≥p^.95/p^.05`, because `m≥p/s≥p^.95` ✓.
* α=1: `Fb≤2J₀x/l`, hence `Fb²≤(Fb)²` ✓. Next, `uFb(b+d)≡uFb²−J₀VH`, using `ux≡−VH mod l` ✓. Both sides are `<p^.5<l`, so they are
  equal. That gives `ub/d=V/m`, i.e. (A) ✓. The orientation `b≤d` silently needs `V<um`. This is automatic here (`V≤p^.05≪m`) but
  should be said.
* α=p: `u(pb+d)≡ud−4VHb mod l`, using `p≡4x` ✓.
  * Case `d≥l/(2u)`: multiplying by `4Fb` gives `l|p(4Fb²+J₀)` with `(l,p)=1` ✓, and `4Fb²+J₀=O(p^.5)` ✓.
  * Case `b≥l/(8VH)`: multiplying by `4u²Fd` gives `4u²pJ₀x≡J₀(4ux)²≡16J₀V²H²` ✓, with size `O(p^.7)` ✓.
  * Otherwise `ud=4VHb`, which is (B) ✓.
* I also verified (B) independently: `up+4VH=s(um+V)` ✓.
* At x the (B) numerators are `1·4aE` (s is coprime to a, and `(m,aE)|p`). At x* they are `E·4aE`. So the minima E and E² are unique
  ✓. Route 1 and the companion slot follow with c in place of E, using `(c,s)|p` and `c≡1 mod 4a` ✓.

**Static count (7).**
* For coprime legs, `(i′j,H)=(i′,H)(j,H)`, so the cost is `r·w` and `bd|H` ✓.
* The three "missing variable" recoveries are all correct:
  * modulus `4Fbd−1` dividing `λ(αbr+dw)`;
  * `×4Fb` gives `λ(4αFb²r+w)`;
  * `×4Fd` gives `λ(αr+4Fd²w)`.
  These are positive integers of size `p^{O(1)}`, hence have `p^{o(1)}` divisors ✓.
* Counts: `O(Z log Z)·O(Y^{2/3}log Y)·p^{o(1)}` ✓. Then `(8/9)+(1/12)=35/36` ✓. Charging τ(H) per H to the incoming n is correct ✓.

**§3 launch.**
* Sign and residue bookkeeping: `(s/p)=(y/p)=−1` and `s≡−1 mod U` ✓.
* `(−p/l)=1` at every prime of s: for `y≡−1 (8)` the two signs cancel, and for the others reciprocity applies with `p≡1 (4)` ✓.
  Squarefreeness holds because the prime intervals are disjoint ✓.
* (8) gives `n∈(1.12N,1.73N]`, `E∈(X,2X)` and `E≡1 mod W` ✓. The interval for m₀ has length `<1`, so the count is an
  equidistribution statement for `p/(UArb·t)` mod 1 ✓.
* Type II (9): Cauchy over y, diagonal `T^{1.5}` ✓. Off-diagonal amplitude `F≈lp|z−z′|/(QT^{1.5})`, which lies in
  `[Y,Y^{O(1/δ)}]` with `Y=√T` ✓. So the saving is `T^{−κ/4}` ✓.
* Erdős–Turán at cutoff `T^{8ω}`, with `b²·2^{ω(b)}` class tests, gives an error `≤T^{1−5ω}` once `ω<σ₀/100` ✓.
* The main term needs no AP distribution of the primes y, z modulo b. For every (y,z) the E-class is a single class, so the density
  `g(b)` is exact per pair. Nice, and correct.
* Sieve: dimension 2 with `g(ℓ)≤2/ℓ`. The main term `N/(ArL⁴)` beats the summed error `T^{1−4ω}`, because `N≥T^{1−ω−o(1)}` and
  `Ar≤T^{ω+o(1)}` ✓.
* Multiplicity: `t|p+aE` or `t|4p+n`. Then A is recovered by the roughness of M, and r is one of `O(1)` large prime factors ✓.
* Divisor trick `d(s+1)=rAt+d`: primes of E exceed A, so they clash for at most one d ✓. Likewise `m+a`, using `(E,M)|p` ✓.
* The static deletion at `H=(s+1)/4` costs `T^{3/4+2ω/3+o(1)}`, which is negligible ✓. H determines E because `0<aE<s` ✓.

**§4 transfer lemma (unconditional).**
* The m-window has length `a/(4hΔ)<1` ✓. The class `m≡−p−a mod U` is equivalent to `c≡1 mod W` ✓.
* (12) is `≍√L/log L` ✓. Removing `τ(h)>L³` costs `O(log²N/L³)` ✓.
* Truncation, comparison terms: `√L·N^{o(1)−η}` ✓.
* Truncation, indicator terms: `‖4bp/(4br−1)‖≪1/r` with the r-phase amplitude `≈lp/R₀`, so the count is `R₀^{1−η₂}`. Here η₂ depends on
  (η,δ), as it must, and the order "η, then η₂, then γ" is respected ✓.
* Model moments: each product term is `≤P_{h,1}/lcm`, and summing over squarefree r gives `∏(1+(2^i−1)/l)` ✓. In the j-th moment each
  h occurs at least twice, so the moment is `L^{j/4+o(1)}` ✓.
* Actual versus model:
  * The Vandermonde argument on the distinct `1/(4h)` is correct.
  * The denominator bound `|b_i|≥N^{−jη−j²γ}` is correct; `∏R_h≤N^{jη}`, since there are only j r-indices in total.
  * Domination of the first nonzero term under differentiation needs `jη+j²γ<.1` ✓.
  * Amplitude: `δ<1/(10j)` gives `p≥N^{10j}`, so `F` lies in `[Y,Y^{O(1)}]` ✓.
  * ETK in at most j dimensions, the `N^{jη}` boxes and the freezing of the moving endpoints are all standard ✓.

**§5 iteration.**
* Incoming bound `τ(p+ac)τ(n)τ(h)` ✓.
* Shiu with modulus a, gcd(p,a)=1, length `≥p^{δ/3}`, gives `∑τ²≪N′L³` ✓.
* With `A_{i+1}=4A_i+24` the Cauchy loss is `N′L^{−A_i−4.5}`, which is `o(N/L^{A_i})` ✓.
* `#{τ(n)>L^{A+3}}≤N/L^{A+2}` ✓.
* Base step: `N^{35/36}` ✓.
* Distinct h give distinct slots, since the unique unit leg `1/(pH)` determines H ✓.
* Route counts: `X/L^{A₀}=o(X/L^{C₀+5.5})` ✓. For the power version only the n-deletion is used ✓.

**Quantifier order** (I reconstructed it; it is consistent but scattered): B, q, J → C₀ (independent of δ) → A₀…A_J → D → j → δ → σ₀(δ) → ω → λ₀. In §4, η and γ are chosen depending on (δ, j, ξ).

## 2. Analytic losses and GRH

* GRH is used **only** in §3, for primes in a fixed class mod U with a prescribed Legendre sign at p, on the intervals
  `(√T,1.1√T]`, `(T^ω,2T^ω]` and `[L^{10},e^{√L}]`.
  * The error term `√D·log²(pD)` against a main term `D/(2φ(U))` holds on every one of these intervals. At `D=L^{10}` it is
    `L^7≪L^{10}/log L`.
  * The twisted character is nonprincipal, since it is ramified at p ✓.
  * Unconditionally this is hopeless: intervals of length `p^{δ/2}` sit far below the Burgess range. So GRH is genuinely needed for
    the launch.
* The log budget is `L^{C₀}` (A) · `L^{−1}` (r) · `L^{−2}` (density of y,z) · `L^{−2}` (sieve) = `L^{−C₀−5}` ✓. C₀ depends only on
  (B,q), because the reciprocal mass of the A-primes is `≍log L/(4φ(U))` ✓. This independence is essential for choosing A₀ before δ.
* §§2 and 4, and the §5 induction run from an arbitrary dyadic starting set, use **no** GRH. They need only van der Corput, ETK, Shiu,
  the divisor bound and Mertens.
* The van der Corput saving is about `2^{−O(1/δ)}`. It is tiny but fixed, which is all that is used.

## 3. Replay (EVIDENCE §5)

Scratch directory from `mktemp -d`, one process, `ulimit -v 2000000`, under 5 s. Script `chk.py` (Python, `Fraction` and integer
arithmetic only; reproduced from the note's data). Results:

* `p≡1 mod 840`; 1032 bits; Proth test `11^((p−1)/2)≡−1` holds with `k<2^896` ✓.
* `E≡1 mod 256` ✓.
* `t=81997823` is **prime** and `≡−1 mod 4096`, with `(t/p)=−1` and `(−p/t)=1` ✓.
* `j=61441, 65537` are prime and `≡1 mod 4096`, with `(−p/j)=1` ✓.
* `s=jt` divides `p+16E` and `s≡−1 mod 4096`, for both j ✓.
* `n=4161`, `(n,V)=1`, and identity (5) holds exactly ✓.
* The §2 size hypotheses (`s,V,H,u≤p^.05`, `0<k<p`) hold at all eight slots (four slots for (3), the (5) slot, and the two pairs at the
  new H). At each, the (A)/(B) numerator products are:
  * (3), x: `1281281` and `82001984`;
  * (3), x*: `E²` and `4aE²`;
  * (5): `4161` and `113736751808`;
  * transfers: `769/49216` and `257/16448`;
  * companions: `769²` and `257²`.

  In every case `(E,H)=(m+a,E)=(c,H)=1`.
* Exit identity (1) holds exactly for `(H,c)=(4096E,769)` and `(4096·4161,257)` ✓.
* Static test: I independently rebuilt the 377 tests (108+16+9+6 multiples H, the r values allowed by `r¹²≤b`, and the two H with
  `b=E`). There are 377 tests and **0** failures ✓.
* The test logic is sound. λ=1 means `s|αi′+j` for unit divisors of rH. Non-unit divisors (3 | s) would force a common factor of the
  coprime legs. λ≥2 costs at least 4, which exceeds `b^{1/12}≤3.23`.

Caveat, a form issue: the illustration is **not** of the §3 shape. t is a single prime rather than `y·z`, the j are primes with no
A/r/d structure, there are only two pairs, and E is not checked for roughness. "Not an asymptotic-scale instance" is stated, but the
shape deviation is not.

## 4. Challenges and debate

* **Is this anything?** No, and the note says so. The global per-slot minimum is already at most 2, and the drops are by `Δ=√L` per
  step for a fixed J. The terminal c is still `p^{δ−o(1)}`. The "static exclusion" is generic: it deletes a density-zero exception
  set (`N^{35/36}`) and uses nothing of the descent structure. So the reading "drops do not by themselves repair a short static
  slot" is an *existence* statement: some descents avoid cheap short static slots. It is not a statement about all descents. The
  note's wording is compatible with this, but "cannot finish" in §0 should read "need not finish (on the selected descents)".
* **Sharpest claim** ("minima exact over all two-rational splits"): correct, by the §2 guard, since `E²<p^{.02}<p^{.1}`.
* **Falsifier screens F1–F4:** adequate and appropriately modest. F1 is right that `(y/p)=−1` is impossible when p is an odd
  square.
* **Scope `p≡1 mod 8`:** only `p≡1 (4)` is used, via reciprocity and `x=(p+3)/4`. The restriction is harmless (the other classes are
  classically soluble).

## 5. Required fixes (by location)

1. **§0 Label.** Split it.
   * Unconditional: the §2 guard and (7); the §4 transfer lemma; the §5 induction from arbitrary dyadic sets of n. These are PROVED
     rel. van der Corput, ETK, Shiu, the divisor bound and Mertens.
   * Conditional: only the §3 launch, and hence the E-structured starts of §1, are rel. Dirichlet GRH.
   * Drop "the classical GRH prime-character estimate" as a separate input; it is the same hypothesis.
   * Add one sentence on the unconditional corollary: J fixed drops from almost every n in a dyad.
2. **§0 Result.**
   * "short static slots … cannot finish" → "need not finish: on the selected descents no `H≤n^{4/3}`, `n|H` has a split of price
     `≤n^{1/12}`".
   * "arbitrarily many fixed" → "any fixed number J of".
3. **§5 illustration.**
   * Commit the replay script (`scripts/`) and cite it. At present "checked by Python Fraction" cannot be replayed.
   * State that t is prime (not `y·z`), that the j are primes without the A/r/d structure, and that only two pairs are used.
4. **§0 Review:** update to this file.

## 6. Recommended (non-blocking)

* **Notation.** J/J₀ and j are overloaded: steps, the moment exponent, `j=rA/d`, the ratio `i/j`, the vdC shift. So are r, b, D, F
  and Z. At least rename the §4.2 moment exponent and the §3 `j=rA/d`.
* **Quantifiers.** State the dependency chain of §1 above once, in §1 or §5.
* **§3 "reciprocal estimate".** Replace the muddled differencing sketch with a citation of the k-th derivative test (e.g.
  Graham–Kolesnik Thm 2.8), with `κ=2^{−O(K)}`.
* **§2.** Say explicitly that α=1 uses `V<um`, and that `p²|ij` costs at least p.
* **Name collision.** `notes/z86/CARRY.md` exists. Master-file pointers must use the full path `notes/z136/CARRY.md`.

## 7. Coverage and what was not checked

* **Checked by hand:** every displayed identity; all of §2 (guard and (7)); the §3 sign, size and multiplicity bookkeeping; the
  structure of (9) and (10) and the sieve losses; the §4 moment, truncation and Vandermonde argument; the §5 induction arithmetic.
* **Replayed:** all of the §5 arithmetic, including the 377 static tests.
* **Not checked:**
  * Exact hypotheses and constants of the sieve fundamental lemma at dimension 2.
  * A full proof of the multidimensional ETK step with moving boxes; accepted as standard.
  * Shiu's uniformity in the AP modulus; a is fixed, so this is fine.
  * The vdC iteration as written; I rely instead on the standard k-th derivative test.
  * The z84 Lean-GRH provenance; the repository convention was not re-audited.
  * No search for the minimum independent of the §2 guard (that would be infeasible at 1032 bits).
  * Priority.

**Triage: NULL** (WAVES line only). STATUS delta none. FRONTIER: no entry needed.
