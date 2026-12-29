# Hostile cross-model review: z129 RELAY (Opus 5.5 on Astra work)

Object: `notes/z129/RELAY.md` at `a25cbebb2` (the only file in `99168bf2a..a25cbebb2`, so the diff contains no scripts or data).
Dependency: `notes/z129/CHARGE.md` §3 at `8c30c331b`, read via `git show`.
Reviewer: Claude Opus 5.5, side agent z129-rrelay, in an independent worktree. I made no change to the reviewed work.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical flaw in CHARGE §3, in the arithmetic of §1, in the lower and upper
intensity bound (4), in the growing-moment Markov step, in the interval transfer or in the adaptive continuation. The
required fixes concern form and scope wording plus one merge-order problem (F1). **Triage: NULL, agreed.** STATUS delta:
none, agreed. Nothing here is a CLAIMED proof of ES. The result is an almost-all statement, and its ES content (the last
arrow) is the classical Type II parametric family, already known to hold off an exceptional set of this strength.

## 1. What I checked, line by line

### 1.1 CHARGE §3 (the lock), re-derived in full
* **Setup.** `p=kt−4R` gives `4x≡−4R`, so `x≡−R (mod k)`. Also `(x,k) | (p+k,k)=(p,k)=1`, so `Gd` is invertible mod k. This
  is used silently in (3) and holds because `0<k<p`.
* **(3).** In Type II, `Gu²≡R` together with `Gdv≡−R` gives `k | v+dh²`. In Type I, multiplying `1+4Gd²h²` by v gives
  `k | v−4Rdh²`. Nonvanishing in I: `v=4Rdh²` forces `x=4GRd²h²`, hence `gU² | x` and `U | x/g`, contradicting `W>1`. ✔
* **Case v≥k/2.** Since `d≤x/v≤2x/k`, we get `4Gu²=4xdh²/v≤16x²W²/k²`. Type I is impossible by (2). In Type II,
  `|Gu²−R|<k` forces `Gu²=R`, hence `G=gb²`, `bu=U`, `bd | D` and `h≥W`. ✔
* **Case d≥k/(8RW²).** `Gv²=xv/d≤x²/d²≤64x²R²W⁴/k²`. Multiplying (3) by Gv gives `k | Gv²−Rh²` (II) and
  `k | Gv²+4R²h²` (I). By (2) this forces `Gv²=Rh²`, so `x/g=b²dv=bdUh` and `U | x/g`, a contradiction. ✔
* **Attainment** by `G=g, u=U` (`k | p+4R=kt`). The "no ES at x" step goes through the two-divisor criterion: a coprime pair
  `a,b | px` with `k | a+b` maps to `G=x/(ab)`, `u=a` with debt 1. I checked this mapping by hand for both the `a/b` and the
  `pa/b` orientation. ✔
* CHARGE §3 is elementary and correct as stated, with W>1. At W=1 the uniqueness of minimizers fails, as it should (see
  §2, A).

### 1.2 RELAY §1 arithmetic
* **Integrality.** `p+k=4Gd(pj+dh²)/m`, so `x=GdC`. `C` is integral because `4Gdj≡1` gives `pj≡−dh² (mod m)`.
* **Residues.** `k≡3 (4)` from `m≡3`, `p≡1 (4)`.
* **The gcd.** `d=(dh,dC)=d(h,C)=d`, using `(h,C)=1`, which (3)'s last test gives. ✔
* **The identity.** `4/p=1/x+1/(pGdj)+h²/(pGCj)` reduces to `kj=C+dh²`. This holds since `(kj−C)m=dh²m`. ✔
* **Reducedness.** `(h,j)=1` because a common prime would divide `mC−pj=dh²` and `m≡−1` mod it, forcing it to divide C. ✔
* **Map to CHARGE (2).** `t=m`, `g=G`, `U=u=dh`, `D_CHARGE=d`, `W_CHARGE=h`. The size checks are:
  * `R≤Z^.06Y⁴≤Z^.07`;
  * `x/k<m/4+1≤Z^{2.002}`;
  * `k≥p/Z^{2.002}`;
  * `p>Z^100` puts both left sides of (2) below `Z^{4.2}<k`. ✔
* **F1 claim.** `(−p/m)=(G/m)=1`, which I re-derived by reciprocity for odd and for even squarefree G (`m≡−1 (8)` when G is
  even). So the event cannot occur at a unit square n, since there `(−n/m)=−1`. ✔
* **Secondary requirements from (3).** `(h,GaC)=1` and `(x/D,M)=1` with `x/D=GaC` both follow from coprimality to
  `W⊇rad(Mh)` and `(C,W)=1`. ✔

### 1.3 RELAY §2: the intensity bound (4), uniform in unit digits
* **Disjointness at fixed r.**
  * `4Gd²h²≤Z^.07<r`, so the residue fixes the integer.
  * The integer fixes `Ga²`. G is its squarefree part, because G is squarefree and `(G,a)=1`; a need not be squarefree.
  * `s≡−r^{-1} (mod 4Gd)` with `s≤Z^.002<4Gd` then fixes s. ✔
* **Sieve over G.** The sum over G in one unit class mod s, coprime to `N=2DWa`, squarefree, runs on dyads `V≥Z^.01`.
  * Main term `≍Vφ(N)/(sN)`; error `O(√V τ(N))`.
  * The ratio main/error is `≥Z^{.005−.002−o(1)}`, so the error is harmless. ✔
* **Lower bound.** The harmonic sums over s, a and G each give `≫L/log L` (the G-sum `≫L/(s log L)`). The r-sum gives
  `log2/φ(4GDa)≥1/(4GDa)`. Total `L³/(D·logs)`. ✔
* **Upper bound.** BT with modulus `≤Z^.05` against `r>Z`; the G-sum `≪L/s`. Total `≪L³log L/D` for arbitrary digits. ✔
* **Third test, `l | W`.**
  * If `l | b₀`, then `j=j₀+st` runs over all classes as the lift varies, and exactly one is forbidden (`δ=1/l`).
  * Otherwise at most one unit class of r is forbidden. This includes `l | h` (then the condition is `l∤j`) and `l | D` (then
    `l | b₀`).
  * The l are distinct (W is squarefree), so the multiplicative main term follows by CRT. The product is in fact `≫1/log L`,
    and the stated `(log L)^{−2}` is conservative. ✔
* **BV error.**
  * The moduli satisfy `q=4DGac≤Z^.11≤(Z)^{1/2−}` on every dyad of `(Z,Z²]`. Maximal-endpoint BV with dyadic partial
    summation gives `ΣE(q)≪L^{1−A}`. ✔
  * Multiplicity: `T(q)≤τ₃(q)^{1/2}(ΣV²)^{1/2}`. The bound on `ΣT²/φ` comes from Cauchy into `τ⁴` and `V⁴` moments; the c-sum
    over `c | W` costs `∏(1+1/l)≪log L`.
  * The four-s expansion puts G in at most one class modulo an lcm `≤Z^.008<Z^.01`, costing `L/l`. There are `τ(l)⁴` tuples,
    and `Σ_{l≤Z^.008}τ(l)⁴/l≪L^{16}`. ✔
  * The final Cauchy step `ΣTE≤(ΣT²/φ)^{1/2}(ΣE)^{1/2}` closes. Excluding one r costs `Z^{.042}/Z`. ✔
* **Range condition.** `D≤Y≤L³` holds exactly because `α≤3`. ✔

### 1.4 RELAY §3: moments, Markov, transfer, continuation
* **Model.** Given the small digits (all at primes `≤Z^.06`), N is a sum over r of independent Bernoulli variables with
  parameter `n_r/r`, by CRT uniformity and the disjointness above. ✔
* **Bernstein-type moment.** `E|N−Λ|^{2J}≤(CJΛ_max)^J+(CJ)^{2J}`. ✔
* **Exponent arithmetic.**
  * `b≥U^{(3−α)/4}/logs` and `J=U^{(3−α)/4−η}`.
  * Hence `J²/b²≤U^{−2η}logs` and `JΛ_max/b²≤JY·logs/L³=U^{−η}logs`. ✔
  * The union over `Y²` requests is absorbed. ✔
* **Markov.** For a prime `p>Z^100`, every small digit is a unit, so `Λ(p)≥b`, and `N(p)=0` gives `|N−Λ|^{2J}≥b^{2J}`. The
  centering uses the exact Λ(n), so it is legitimate on every n. ✔
* **Transfer.**
  * Each centered summand is `1[S_i](1[n≡c_i (r_i)]−1/r_i)`, bounded and with period `|s_i·rad(Mh)·r_i|≤Z^{2.06}`.
  * The expansion has `Z^{O(J)}` terms, each with period `Z^{O(J)}`. Since `LJ=U^{1−η}=o(U)`, the absolute error is
    `H^{o(1)}`.
  * This is independent of where the interval lies, because only `p>Z^100` is used. ✔
* **Continuation.**
  * `E[1[A_i](N′−Λ′)^{2J}]=E_small[Pr(A_i|small)·E((N′−Λ′)^{2J}|small)]` holds because the successor excludes `r_i`. The
    bound on Λ′ is uniform over `M=Gd≤Z^.04Y≤Z^.05`, and `ΣPr(A_i)≤Y²Λ_max`.
  * The transfer error, summed over `Z^{O(1)}` values of i and Y values of h′, is still `H^{o(1)}`.
  * Every actual successor satisfies the weakened event `A_{i′}`, so the induction needs no path length. ✔
  * The successor's `(M,x′/h)=1` with `x′=h·(x′/h)` gives `(Gd,x′)=(Gd,h)` as stated. ✔
* **Sanity cross-check.** As `α→0` the exponent approaches 3/4, the campaign's existing ES exponent
  (`paper/es-threequarter-note`; Liu II §9.5 "3/4 for existence"). This is consistent with the §0 disclaimer and shows no
  suspicious overshoot.

## 2. Independent replays

These are scratch scripts in a `mktemp -d` directory, run under `uv run --offline --no-project`, `ulimit -v 2000000`, one
process each and under 90 s, except the chain search (under 120 s). Exact integer and `Fraction` arithmetic throughout.

* **A. Table (1) plus the CHARGE lock.** 300 random instances with `p∈(10^8,10^9)` prime and `≡1 (4)`, small
  `D,h,a,G,j` and the congruence enforced. I asserted:
  * the identity, `k≡3 (4)`, `x=GdC`, `d=(u,x/G)`, `(h,j)=1` and `(−p/m)=1`;
  * exact minimum debt over **all** lifts, by brute force over every `G | x`, every `d | x/G`, every `h′≤h` and both types.
    This brute force is complete, because a lift represented with any `d | (u,x/G)` overstates its actual debt.

  Of the 75 instances with `h>1` satisfying CHARGE (2), all 75 have minimum h and every minimizer is Type II with `Gu²=R`.
  At `h=1` other minimizers appear, for example `(G,d)=(2,63811794)` at `p=446682557`, which is consistent with the lemma's
  hypothesis `W>1`.
* **B. Falsifier for hypothesis (2).** Over primes in `(10^5,1.4·10^5)` there were 1415 small instances, where (2)
  generally fails. One of them breaks the lock: `p=136841`, `(D,h,a,G,j)=(1,3,1,2,1)`, `m=7`, `k=19559`,
  `x=39100=2²5²·17·23`.
  * The exhibited debt is 3. The true minimum is 2, from the Type I lift `G=23, d=68, h=2`
    (`1+4·23·68²·4=87k`, `23·68·25=x`).
  * This is exactly CHARGE's second branch (large d), and here the second inequality of (2) fails
    (`6.7·10⁶>k`).
  * So the size hypothesis carries real weight and is not decorative.
* **C. Online chains at actual primes.** Ranges are ignored, so this is an arithmetic illustration only. Chains
  `4→3→2→1` were found at the primes 100000073, 100000469 and 100000493 (3 of the first 14 primes `≡1 (4)` after `10^8`). For
  each:
  * every receiving level had exact minimum h by brute force;
  * the incoming D divided d;
  * `(M_prev, x′/D′)=1` and `(M_prev,x′)=(M_prev,D′)`;
  * the largest prime of m differed from the previous one;
  * the last arrow gave a verified ES triple, e.g. `4/100000073=1/25396844+1/1600001168+1/10158745015878448`.

  At `p≈10^9` with `D=6` my bounded search found no full `5→…→1` chain, because CHARGE (2) needs `p≫m³` and the search box
  was small. This is expected and not a falsifier.

**Not checked:**
* any asymptotic quantity at true scale. `Z=exp(U^{(1+α)/4})` is far out of reach, so the sizes of Λ, BV and the moments
  are not tested numerically;
* the exact numerical constants in the stated BV/BT forms and in the Bernoulli moment inequality (I accept them as
  standard);
* the SCARCITY §1 two-divisor criterion beyond the hand mapping in §1.1;
* the CHARGE sections other than §3, and anything in LIULIFT beyond the analogous §§3,6 structure.

## 3. Challenges and debate (no fix needed unless listed in §4)
1. **Is the "relay" a descent?** No, and the note says so: the levels are linked only by `D | d′` and `(Gd,x′/h)=1`. The
   last arrow `D→1` alone is an ES solution, and it is the classical Type II family `p≡−4Gd² (mod 4Gdj−1)` from §1 at h=1.
   Intermediate arrows add nothing to it. The "graph" is a simultaneous almost-all existence statement for a family of
   lockable levels. It is not a mechanism that reduces difficulty. NULL is the right triage.
2. **Private-prime intensity.** The one place where this could have broken is disjointness at fixed r together with
   uniformity in the small digits. Both are sound. The lower bound for Λ is deterministic at every unit-digit
   configuration, which is exactly what Markov needs at actual primes. It uses no prime sampling for p.
3. **Transfer.** It is location-free: an interval of H integers anywhere above `Z^100`. The absolute exceptional count also
   covers non-primes, which are harmless. No uniformity in p is hidden.
4. **Continuation.** Conditioning on `A_i` is valid only because `r′≠r_i` is imposed and all other A_i tests are small
   digits. The claim correctly restricts to consecutive r's.
5. **Exponent.** `(3−α)/4` never exceeds 3/4, so there is no conflict with the known ES exceptional exponent, and no
   improvement either. LIULIFT D's `(2−α)/3` for Type I gcds is the analogous two-log count. The third log here comes from
   the free s-factor of m. This is plausible.

## 4. Required fixes (by location)
* **F1 (§0 Label and merge order).** `8c30c331b` (branch `side-agent/z129-charge`) is **not** an ancestor of `a25cbebb2`,
  and `notes/z129/CHARGE.md` does not exist in the RELAY tree, so the link `CHARGE.md` is dangling as committed. RELAY must
  land together with or after CHARGE at `8c30c331b` (or a descendant whose §3 is unchanged), and the pin must be kept.
* **F2 (§0 Result).** Define the "direct debt graph" and an arrow: a direct level k at p whose exact minimum debt is h, with an
  **exhibited** minimizer whose gcd d is divisible by D. Other minimizers `(Gb²,u/b)` can have gcd `d/b`, so "the entire
  incoming D in the actual gcd" holds for the exhibited minimizer only. Write `O_{α,η}`.
* **F3 (§1).** RELAY's equation label (2) collides with "inequalities (2) of CHARGE §3" in the same section; rename one of
  them. In "a solution whose two displayed integral slots have common divisor `DaG`", name the slots (`x` and `pGdj`).
* **F4 (§0 Scope, §1).**
  * "Any **strictly decreasing** itinerary": the proof gives arbitrary itineraries in `[1,Y]`, and strictness is used only
    for distinct levels. State it that way.
  * Make explicit that `r′≠r` holds between consecutive arrows only.
* **F5 (§0 Review).** Replace "none" with a pointer to this file (cross-model, Opus 5.5).
* *Optional:* state that the h=1 table is the classical Type II parametric identity (no novelty claimed for it); note that
  the `Π_W` bound is in fact `≫1/log L`; and cite a standard reference for the Bernoulli 2J-moment inequality.

## 5. Coverage summary
* **Read in full:** RELAY §§0–3 at `a25cbebb2`; CHARGE at `8c30c331b`; LIULIFT §§3, 6 for comparison.
* **Hand-checked:** CHARGE §3 fully; RELAY §1 fully; RELAY §2 including the V⁴ and T² moments; RELAY §3 including the
  exponent arithmetic, transfer periods and the conditioning in the continuation.
* **Replayed:** A, B and C in §2 (only small scales).
* **Not replayed:** the asymptotic sizes; external BV/BT/Bernstein constants; SCARCITY §1 beyond the hand mapping; CHARGE
  §§1, 2, 4.
