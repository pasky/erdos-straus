# Hostile cross-lab review: z128 SCARCITY §3 (commit 616bc4304)

Reviewer: Claude Opus (Pi side agent z128-rscarcityc). Author: Astra. Object: `git show 616bc4304:notes/z128/SCARCITY.md`, diff
`9d04ddbe1..616bc4304` (only change: the §0 "Result (§3…)" line and the new §3; no scripts or data in the diff).

**Verdict: ACCEPT-WITH-FIXES.** No mathematical gap found in §3. Both halves of (4) check line by line. The fixes are
about form and scope: §0 bookkeeping for §3, consistent labels, the wording of the lower bound's scope, and a single B.
There is no CLAIMED proof of ES and no major flaw. ES remains open. §3 is an almost-all statement about the cost of one
planted family.

## 1. Coverage

* **Checked line by line, by hand:** all of §3 (statement, 3.1, 3.2, 3.3, boundary paragraph) and the §0 §3-Result line.
* **Checked at the level of main deductions:** §1 (the reverse incidence (1)), §2 (the Theorem, "What this refutes", the
  11-example, and the "Quantitative change" counts).
* **Tiny replays** (scratch `mktemp -d`, uv, `ulimit -v 2000000`, `timeout 90`, one process each):
  * the complete-sum bound `|Σ_u e((au²+bu)/D)|² ≤ D·gcd(a,D)` for all odd `D<120` and all a, b. The worst ratio is
    exactly 1.0 (equality is attained), so the bound holds;
  * `Σ_{l≤D/2} √gcd(l,D)/l ≤ 0.45·τ(D)log(2D)` for all odd `D<3000`;
  * the pair count (7) without the size cap. For `F=3·5·7·11·13`, every full-rank k≡3 (4) in `[F,F+6000)`, and 3 random
    unit classes m each (1643 tests), there are exactly `2^{n−1}` pairs `(G|F, 0<u<k/2)`. The cap `G≤F^.6` then keeps at
    least half up to the `Y^s` loss. My first run reported mismatches; they came from a bug in my own GF(2)-rank helper,
    and the rerun with the helper fixed gives 0 mismatches;
  * the §2 soluble example: for all 36 primes `p<10⁶` with `p≡1 (840)` and `p≡−3 (44)`, the triple `(x₃,4px₃,4px₃/11)`
    is an exact solution;
  * an illustration only, not a test, because the log powers are not visible at this size. F=1155 (n=4,
    F/2ⁿ≈72), 40 random primes p≡1 (4) near 2·10¹², δ≈0.249. The minimum cost on §3.2's J=3 list has median 10, and
    over 30 k on the progression the median is 5, with many zeros. This is consistent with (4) at `L≈28`, where
    `L^{±B}` swamps 2ⁿ=16. It neither confirms nor falsifies the asymptotics.
* **Not checked:** the z80 EXTREME §1 second moment (cited, and reviewed there three times); BANK §8's supply and the
  "only O(log X) lists" primorial paragraph of §2; the equivalence with the REMDESC §1 state machinery beyond the state
  equation `4G(uv+te)=P+ct` with `t≡3 (4)`, which matches (3) for Type II with k≡−p≡3 (4).

## 2. §3 statement

(3) is exactly a REMDESC Type II state with `t=k`. `e=0` gives `ab=uv | x` with `k|u+v`, which is an ES completion,
so M is a legitimate distance-to-a-solution on this planted family. Scales: `F=e^{θ(Y)}=X^{δ+o(1)}` needs PNT, and
`2ⁿ=exp(O(L/log L))=F^{o(1)}` gives `E,E′=F^{1−o(1)}`. Correct.

## 3. Lower bound (3.1): verified

* **Branch u<F^.6.** There are ≤2CX/F multiples x and τ(x)=X^{o(1)} choices of G (any G, not necessarily squarefree).
  From `x/G≡−u² (k)` we get `k | x/G+u²`, with value ≤X^{O(1)}, so X^{o(1)} choices of k, and k determines p. The total
  is `XF^{−.4+o(1)}`, independent of e and of the lift. Correct.
* **D|H.** This holds for **every** G|x, squarefree or not, because F is squarefree: a prime r|D=F/g has r∤g=gcd(F,G),
  so r∤G, so gcd(D,G)=1 and F|GH⇒D|H. The note asserts this without a reason; add the line (fix F3). `H=uv+ke≥ujk/2`
  because v≥jk/2. `h≤2CX/(gH)`. `(k,F)=1` because F|x and p>Y. Correct.
* **Exponential sum.** Squaring gives `|S|²=Σ_h e(·)·Σ_u e(2ahu/D)`. The inner sum is D only when `(D/gcd(a,D)) | h`
  (D odd), so `|S|≤√(D·gcd(l,D))` with `a=lk⁻¹`, gcd unchanged. Completing the u-interval costs log(2D) per D-block;
  the e-sum is ≪D/‖l‖; and `Σ√gcd(l,D)/l≤τ(D)(1+log D)`. Hence the nonzero frequencies give
  ≪(1+U/D)√Dτ(D)log²(2D). Against UE/D: for U≤D, `UE/D≥U·2^{−n}L^{−B}≥F^{.6−o(1)} ≫ F^{.5+o(1)}`; for U>D, the bound
  needs √D·F^{o(1)}=o(E). Both hold uniformly in D|F, so the threshold .6>.5 is what makes this work. Correct.
* **Summation.** Per (g,U,j,k) the count is `(UE/D)·4CX/(gUjk)=4CXE/(Fjk)`. Summing with j≤(2CX+1)/k, k≤8CX, O(L)
  dyads U≤√(2CX) and 2ⁿ values of g gives ≪XE2ⁿL³/F=XL^{3−B}. So B>A+3 suffices (the note says A+4, which is fine).
  It genuinely charges every k with x≤Cp, every lift j, any e (e>u allowed), and G with factors outside F. It does
  **not** need p∤x. It **does** need F|x.

## 4. Sign rank (3.2): verified

* k₀≡−p (4F) gives 4F|p+k, so F|x, k≡3 (4) and (k,F)=1. Large ω: `Σ_{k≤5FJ}2^{ω(k)}≪FJ log(FJ)`. Each k value fixes
  i and hence one class of p mod 4F, so the loss is ≪XJL·2^{−n/20}, which beats every log power. Correct.
* Rank failure means a nonzero functional, i.e. a squarefree d|k with Jacobi (r/d)=1 for every r|F. Every prime of d
  is >Y. (6): primes r≤(log T)/4 are ≤Y, so they divide F, and their product is T^{1/4+o(1)}≤T^{.4} (Chebyshev). In
  each class d mod 4, reciprocity fixes (d/r), keeping (r−1)/2 of r classes, which gives
  ≪T2^{−π(z)}+T^{.4}. Then R≪exp(−c′log Y/log log Y), and the tail above exp((log Y)²) is Y^{−ω(1)}, times J·X. Correct.
* A common prime of d_i,d_j is >Y and divides 4F(i−j) with |i−j|<J<Y, which is impossible, so the d_i are pairwise
  coprime. Their product is ≤exp(J(log Y)²)=e^{O((log Y)³)}<F, so there are ≪F/∏d_i values of k₀ per tuple. The total
  is X·R^J=X·exp(−c(log Y)²/log log Y)≪X/L^A. Correct.

## 5. Second moment (3.3): verified

* **(7).** Fix a basis of s reserved primes. Of the 2^{n−s} subsets of the rest, at least half have product ≤√F
  (complement pairing). The basis fixes the adjustment uniquely, so the resulting G are distinct. The size loss
  Y^s≤Y^{n/20}=e^{(1+o(1))Y/20}=F^{.05+o(1)} (PNT), so G≤F^{.55+o(1)}≤F^.6. Hensel at odd prime powers gives 2^s roots,
  and k odd with u a unit puts exactly half in (0,k/2). Total ≥2^{n−2}. The replay confirms the uncapped count
  2^{n−1}.
* **d_i bound.** Over (G,d) pairs, ≤3ⁿ·k/d classes m are exceptional, i.e. ≤kF^{−.05+o(1)}. **(8):** u_i is a unit
  mod k, so it is legal to divide by w². The difference G_ia²−G_jb² is nonzero (squarefree G, positivity, distinct
  pairs, including G_i≠G_j with u_i=u_j), so it is ≥k, while it is <F^.6k²/(4w²). Hence w≤√(kF^.6). Correct.
* **Lift and cost.** `(x/G+u²)/k=uj+e`, integral by (7). `j≥1` because `x≥Gk²/2` (Gk²≤F^{2.6+o(1)}=o(X) for δ<1/4).
  `v=jk−u>k/2>u`. So e_i is exactly the minimal-lift cost for that (G,u,k), which is what the upper bound needs.
* **Residue structure.** `gcd(F/G_i/d_i,u_i/d_i)=1` because F/G_i is squarefree (unstated; fix F3). So the selected t
  form an affine image of an interval, s_i=E′/d_i+O(1), and P_i=E′/u_i·(1+F^{−.95+o(1)}). For the pair bound, the
  number of y in an interval of length s_j in a fixed class mod g is ≤s_j/g+1, so the joint probability is
  ≤P_iP_j(1+g/s_j)(1+O(r_ir_j/N)), with g/s_j≤F^{.8+o(1)}/F^{.95−o(1)} and r_ir_j/N≪F^{4+o(1)}/X. So
  c_δ=min(.15δ,1−4δ)−o(1) works; 1−4δ>0 is exactly where δ<1/4 enters. Correct.
* **Mean and count.** μ≥2^{n−1}E′/k≫L^B/log L (the note's L^{B−2} is weaker but fine). Chebyshev gives a failure
  fraction ≪L^{2−B}+X^{−c_δ}, uniformly per (p mod 4F, m mod k) integer interval. Summing gives ≪XL^{2−B}+XF^{−.05+o(1)}
  integers, which bounds the primes. k≤F(4J+1)≤FL², and x<p gives p∤x. Correct.

**Stress points tried, none breaks:**
* a selected k depending on more than p mod 4F (it does not);
* coincident u for different G (excluded by (8), because u>E′≫F^.8);
* non-unit classes m (they contain no prime p>k);
* small U against Gauss-sum completion (covered by the .6 threshold);
* nonsquarefree G in the lower bound (D|H still holds);
* the r_i/N errors (power-saving).

## 6. Labels, scope, falsifiers

* "PROVED rel. PNT, elementary divisor bounds, quadratic Gauss sums and reciprocity" (§0) and "PROVED, elementary apart
  from PNT for the scale of F" (§3 header) are both defensible: Gauss sums here are the elementary squaring bound, and
  reciprocity is Jacobi reciprocity. They should still read the same (fix F2).
* The scope is honest: almost all p, one planted family, no pointwise or least-failure claim, nothing at F=1, and no
  STATUS record claimed.
* The §0 wording "even allowing all p-free levels with x≤Cp for the lower bound" over-reads. The lower bound keeps
  **F|x**. What it frees is k (all k with x≤Cp), the lift, e, and G (not necessarily squarefree or dividing F); it does
  not use p∤x. Fix F1.
* Falsifier screens: F1–F4 in §0 are about §§1–2. For §3 nothing is needed beyond what the note says: the result is
  over inputs and only says that the planted start is far from zero. A tiny-scale run cannot falsify it (§1).
* Novelty and priority: none claimed. The method (reverse union bound, completed quadratic sums, a Chebyshev second
  moment over a progression) is standard, so no priority check is needed for a non-record.

## 7. Required fixes

* **F1 (§0, §3 Result line):** replace "even allowing all p-free levels with x≤Cp for the lower bound" with "the lower
  bound keeps F|x but allows every k with x≤Cp, every lift and every G|x".
* **F2 (§0, and the §3 Theorem header):** use one label for §3, e.g. "PROVED rel. PNT (elementary otherwise: divisor
  bounds, complete quadratic sums by squaring, Jacobi reciprocity)".
* **F3 (3.1 and 3.3):** add the two one-line reasons that depend on F being squarefree: gcd(F/(F,G),G)=1 gives D|H for
  any G, and gcd(F/G_i/d_i,u_i/d_i)=1 gives the unit slope.
* **F4 (3.1/3.3):** state a single B for both halves of (4), e.g. B=A+5 (the lower bound needs B>A+3, the upper
  B≥A+2).
* **F5 (§0 Triage / STATUS delta):** both currently refer only to §§1–2, which are already exported. Add a §3 line:
  **Triage BARRIER-SCOPED** (this quantifies that the planted-primorial Type II start costs F^{1−o(1)} at almost all p;
  merge it as one scoped sentence into FRONTIER's "Move off a rich level" entry, or into §6), and **STATUS delta:
  none**, with a WAVES line only. Update "Review:" to point here.

Optional:
* in 3.3 the mean is ≫L^B/log L;
* in 3.2, say that (6) uses only Chebyshev;
* move the "With δ small enough … BANK size constraints" remark next to the δ<1/(4√e) and G≤p^ε conditions it relies
  on.

## 8. Triage

The triage should be BARRIER-SCOPED / an almost-all DATA-level theorem: not HEADLINE, not RECORD, and STATUS unchanged.
This needs F5 in §0. §§1–2 keep their exported REFUTATION classification, which is unaffected by §3.
