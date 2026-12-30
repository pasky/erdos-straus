# Hostile cross-lab review — z133 STAIR (`notes/z133/STAIR.md` at `2c16bb537`)

Reviewer: Claude Opus (side agent z133-rstair), independent of the Astra author. Internal review only.

**Verdict: ACCEPT-WITH-FIXES** (only form and exposition fixes; I found no mathematical gap).
**Triage: METHOD-CX is acceptable**, but the result is low-value. At most one FRONTIER §6 line, merged with the PUSH/RELAY
chain lines. **STATUS delta: none (agree).** No CLAIMED proof of ES. The ES solution at the constructed p is planted by
the classical congruence `4p≡−1 (n)` with `n≡3 (4)`, as the note's scope says.

## Coverage

* What I read: STAIR §§0–4 line by line, CHARGE §§1,3 (the lift definitions and the unrestricted lock with its proof), and
  PUSH §§5–6 plus SIGN §5 for the comparison sentences. The commit touches only `notes/z133/STAIR.md`, so there are no
  STAIR scripts or data to audit. Within `64dabdfcc..2c16bb537` the lane consists of this single note.
* Hand checks: every identity and divisibility in §§3–4, the CRT and its coprimality, the terminal local conditions at each
  prime ≤N, the lock hypotheses and sizes, uniqueness of the minimizers, the edge exclusion, the sieve setup (densities,
  multiplicativity, dimension), the BV/Cauchy error sum and the exception count, and the least-nonresidue deduction.
* Replay: one toy run, exact (`uv` with sympy, `ulimit -v 2000000`, `timeout 45`, one process, a mktemp scratch directory).
  Script `/tmp/stairrev.Arxdsv/toy.py` (not committed). Settings:
  * N=12 and S={1,6,7,…,12}.
  * §2-type labels `n=4aM−1` with M 12-rough. The terminal label is `24M−1`, with M and 1+6M units at the primes ≤12. The
    top label is an extra prime ≡3 (4).
  * `p≡1 mod lcm(1..12)` and `4p≡−y² (n_y)`, giving a 34-digit prime p.

  At each level I factored x and enumerated **every** lift of debt ≤y: all G|x, all d|x/G, all h≤y with `(h,x/(Gd))=1`,
  and both T∈{1,p}. This search is exhaustive for the minimum and for all minimizers.

  Result: the minimum debts are exactly 1,6,…,12 and the levels are distinct. Each nonterminal minimizer is unique, with
  credit F_y. The terminal level has 2 minimizers, with credits 12162=6·2027 and one other large divisor of x; only 6
  divides either. The induced graph is **exactly** the path `12→11→…→7→6→1`. The toy is far below the asymptotic size at
  which the lock (2) holds, so the exhaustive enumeration, not the lock, certifies it.
* What I did not check:
  * I did not reprove Bombieri–Vinogradov, the linear-sieve lower bound or Linnik.
  * The CHARGE §3 lock proof was re-read only at sketch level; it is previously reviewed and accepted (CHARGE reviews A–D).
  * No asymptotic-range toy. No effective onset, and none is claimed.
  * No priority audit. CRT planting of this kind is standard, and the note makes no priority claim.

## Main deductions, line by line

**§4 identities (verified).** At each y we have `n=4F−1` and `4p≡−y² (n)`.
* Then `p+4F²y² ≡ p+Fy² ≡ 0 (n)`, because `4F≡1` and `4p+4Fy²≡−y²+y²`, and n is odd.
* `p+k = 4F(p+Fy²)/n`, so `x=FV` with `nV=p+Fy²`.
* `k≡3 (4)` from `p≡1 (4)` and `n≡3 (4)`. Also `0<k<p`.
* `(Fy,V)=1`: a common prime divides p, but `Fy<p`.
* G=1 and T=p give `d=(Fy,FV)=F`, credit F and debt y.
* At the terminal, `k=F+V` and `4FV=p+F+V`, which gives the displayed three-term identity (I checked it algebraically).

**Lock and uniqueness (verified).** Apply CHARGE §3 with t=n, R=F²y², g=1, U=Fy, D=F and W=y>1.
* The nonzero-dividend side condition `U∤x` holds since `(y,V)=1`.
* Sizes: x/k≤(n+1)/4, R≤(9/16)X²N² and W≤N, so both left sides of (2) are `N^{O(1)}`. Meanwhile `k≥p/(3X)` and
  `p≥e^{(1−o(1))N log N}`. Fine.
* Every minimizer has `G=b²`, `bd′=D=F` and credit bF. Then `bF|x=FV` gives `b|V`, and `b|F|Fy` gives b=1. So each
  nonterminal minimizer is unique and x has no ES completion (CHARGE §3).

**Edge exclusion (verified).** Take a nonterminal y and j∈S with j>y.
* `F_y=aM` with `P⁻(M)>N≥j`, so `j|F_y ⇔ j|a`. Since j≥a (a is the next element), j=a.
* At y=1 every credit divides x. The N-smooth part of x is exactly 6: M is a unit at r≤N, 1+F is a unit, and `n>N` is
  prime, so V is a unit. Hence j|6, and j≥6 gives j=6.
* The top level has no incoming edges. So the induced graph is exactly the path.

**Terminal local conditions (verified).** With F=6M:
* At 2 and 3, M must be a unit, and then 1+6M and 24M−1 are automatically units.
* At r≥5, three classes are forbidden and at least 2 remain.
* The class of n modulo `24R∏r` is well defined and reduced: `n≡−1 (24)` is fixed by M mod 2 and 3, and n≡−1 (R).
* Linnik gives `n≤exp(O(N))`, and `n≥24R−1>3X`, so n is distinct from every other label.

**CRT (verified).** The labels are distinct primes. The §2 labels lie in (X/2,X], the extra label in (2X,3X], and the
terminal label above 24X. All are larger than T, so they are coprime to lcm(1..T). The classes are reduced because y≤N<n.
The modulus is `exp(O(N log N))`. The ordering is non-circular: labels first, then S, then p.

**Least nonresidue (verified).** `p≡1 mod lcm(1..T)` and p≡1 (8). So every prime ≤T is a residue, by reciprocity
(p≡1 (4)) and the supplement. Hence the least nonresidue exceeds `T≍N log N≍log p`; the upper bound on log p comes from
Linnik.

**§2 sieve (verified at careful-sketch level).**
* The sequence is `M=(n+1)/(4a)`, `n≡−1 (4a)`. Then `#{d|M}` corresponds to the class `−1 mod 4ad`, which is always
  reduced.
* The main term is `li-diff/φ(4ad)` and `g_a(d)=φ(4a)/φ(4ad)`. This is multiplicative on squarefree d, with `g=1/r` for
  `r|4a` and `1/(r−1)` otherwise. g(2)=1/2 always, and g(3)≤1/2.
* The dimension-1 condition holds with an absolute K, and `∏(1−g)≍1/log N` uniformly in a.
* Sieve parameters: z=N+1/2, D=N^10, s→10, and f(10)>0, so the main term is ≫A_a/log N.
* The remainder is `|r_d|≤E(4ad)`. The pairs (a,d) with 4ad=q number ≤τ(q). With Cauchy, BV at
  `Q=4X^{0.11}≪X^{1/2−ε}`, and `E(q)≪Xτ(q)/q` (using `q/φ(q)≤2^{ω(q)}≤τ(q)`, and also covering the X/q+1 integer count),
  we get `∑τ³/q≪(log X)^8`. The total is `≪X/(log X)^B`.
* Exceptions: `#{bad a} ≪ (X/(log X)^B)/(X/(N log²N)) = O(N/(log N)^{B−2}) = o(N)`.

  This step is correct, but the note leaves it implicit ("(1) follows"); see fix F3.
* **Necessity check.** I asked whether the sieve is overkill. Per-a Linnik labels would cost `exp(O(N))` each, giving
  `log p≍N²` and a path length of only `√log p`. So the BV sieve is what yields `log p/log log p`. Covering every a is not
  available from BV, so the "almost every" scope is honest.

**§0 numerics (verified).** `|S|=N−o(N)`, which is `≍log p/log log p`. The top of S is ≥N−o(N), so S covers almost all
of [1,top], minus {2,…,5} and o(N) others. The labels are ≤3N^100 for nonterminal levels and `exp(O(N))=p^{O(1/log N)}`
at the terminal.

## Stress points and debate

1. **Is the edge relation defined as "iff"?** §1 says an edge "requires" divisibility, which is only a necessary
   condition. The "exactly the path" claim needs the relation to hold if and only if `j | credit of some minimizer`. This
   is the intended reading, and under it the claim holds; but the text must say so (F1).
2. **Why does S skip 2–5, and why is the terminal a=6?** The note does not say. The terminal needs the N-smooth part of x
   to equal the next element a. That forces V to be a unit at 2 and 3, which is impossible unless 6|a:
   * for odd a, 1+aM is even;
   * for 3∤a, the three conditions M≢0, 1+aM≢0 and 4aM−1≢0 exclude every class mod 3. For example, at a=2 and a=4 all
     three classes are forbidden.

   So the smallest element of S above 1 must be a multiple of 6, and 2–5 cannot be intermediate elements either. This is
   correct, but should be stated (F2).
3. **Could a shortcut come from a non-minimizer or from other levels?** No, by definition. The scope correctly restricts
   to minimizers and to the induced graph on the selected levels. Exits through other levels are not ruled out, and the
   note says so.
4. **Is this significant?** The no-shortcut property is built in by design. It is a CRT planting with rough cofactors, and
   the only analytic content is the BV supply of polynomial-size labels. As a METHOD-CX it refutes only a heuristic of the
   form "a dense list of successive paid whole transfers at unrestricted minima forces a direct jump to debt one within the
   list". I did not find that heuristic stated as a lemma anywhere in the campaign. The note's comparison is with PUSH
   §§5–6, where the reserved exit d′ is divisible by every y, so each y jumps to 1. That matches what PUSH says. The
   triage METHOD-CX is defensible; NULL would also be defensible. Either way there is no STATUS impact.
5. **Distinct-levels argument.** The `k(n−n′)=4(u²−u′²)` argument is correct but unnecessary: distinct minimum debts
   already force distinct k (optional F5).
6. **Falsifier screens.**
   * F1 (squares): `4p≡−y² (n)` with n≡3 (4) prime makes p a nonresidue mod n. Correct.
   * F2: uses 4 literally. Correct.
   * F3: primality enters. Correct.
   * No claim at 8/131, 8/241 or 4545.

## Required fixes (form only)

* **F1 (§1, graph definition):** replace "requires that" with "exists exactly when" (or "iff"). Otherwise "exactly the
  path" is not well defined.
* **F2 (§3, before "Take S…"):** add one sentence explaining why S∩[2,5]=∅ and why the terminal a is 6: the local
  avoidance conditions at 2 and 3 force 6|a.
* **F3 (§2, end):** state the exception count explicitly: Markov over a gives `#{bad a}≪N log²N/(log X)^B`.
* **F4 (§0 Label):** also list the elementary CHARGE §3 lock (internal PROVED, reviewed) as an input.
* **F5 (optional, §4):** "levels are distinct" follows at once from the distinct minimum debts.
* **Review line:** update it to cite this review once the fixes are applied.
