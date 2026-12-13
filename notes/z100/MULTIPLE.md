## §0

Result: Two nonscaling solutions at a common multiple can descend by reciprocal midpoint, but at 2521 and 3361 no odd prime power works, however large. Label: PROVED (finite reduction, elementary); CERTIFIED (exact Python/SymPy and independent Opus replay, §3).
Result: For odd multipliers supported on a fixed set S, the number of normalized matches is bounded in terms of |S| per ordered target and split (§5), hence in terms of p and |S| overall. Moving primes give maximal-power growth of genuinely mismatched matches if ES holds, but also of provably unmatchable rows unconditionally. Label: PROVED rel. Evertse–Schlickewei–Schmidt (§5) and the lower-bound fundamental lemma of sieve and Mertens (§6).
Result: Four moving primes in a prescribed exchange profile give the optimal power H² of matches given ES, but the same power of unmatchable rows independently (§7). Label: PROVED rel. Green–Tao–Ziegler on linear forms in primes.
Result: Closing the exchange to a three-cycle leaves only finitely many normalized matches even with moving pairwise coprime costs (§8). Label: PROVED (elementary).
Scope: One simultaneous three-column rule, not arbitrary descent, and not a failure of ordinary ES. The positive matched-row growth is a reverse control, not a way to find the first solution.
Review: cross-model (Opus `data/z100/xreview/REVIEW_MULTIPLE_OPUS.md`, 4ad822d89, §§1–4 at 60d0396b3; §3 orientation bug fixed and rerun); §§5–8 at 9b220cf1d accepted in `data/z100/xreview/REVIEW_MULTIPLE_R1A2_OPUS.md` (0f7447c62), §3 fix at 358665195 verified in the addendum (543106360).
Triage: METHOD-CX
STATUS delta: none

## 1. What to ask of the multiples

Fix a prime p≡1 (4), especially p in 𝔐. Use two solutions A,B of `4/(mp)`, **neither** divisible throughout by m. Permit arbitrary permutations. Match columns by the test

    m(A_i+B_i) | 2 A_i B_i.                                      (1)

If all three matches hold, `T_i=2 A_i B_i/[m(A_i+B_i)]` pay ordinary ES at p: averaging the two equations after multiplying by m proves it. This is a forward test with no target divisors as input. For instance at `(p,m)=(241,23)` use

    A=(1386,7714476,1859188716),  B=(1518,15972,3849252).
    T=(63,1386,334026).

The first column alone is unpaid by A, both others by B. This example does preserve one pair ratio; no ratio condition is imposed. That degeneracy is not necessary: at `(p,m)=(17,5)` take `(24,255,680)` and `(40,51,408)` to get `(6,17,102)` with all three ratios between rows distinct. Neither example is a hard-class supply theorem. The question is whether choosing m, including arbitrarily large prime powers, forces even one match. I allow fixed ratios and slots also in the **negative** test.

This differs from stripping a common factor (`ES_CONNECTIONS_TODO.md` Z1812), the dyadic overflow fold (`DELTA_TRANSPORT.md` §3.3), keeping a donor slice (`AMPLIFY_EXCEPTION.md` Thm 2.2), smaller-input transports and donor pools (`notes/z91/AMPLIFY.md` §§1–8, `notes/z96/CONV.md` §§2–6), or deleting a fourth term (`notes/z94/STANDARD.md` §2). It is a chord in normalized reciprocal space, but `notes/z93/DIRECT.md` §§6–8 test two one-odd 2/p donors: our sources can have genuinely different unpaid multipliers **by column** and a priori unbounded m. The obstruction below uses odd residual numerators, not an incidence test at m=2.

## 2. A parity stop on arbitrarily large multipliers (PROVED)

Write each normalized entry m/A_i or m/B_i in lowest terms; call its numerator its cost. Two costs in one column have gcd dividing 2 since their sum is `2/T_i`. For odd prime power m this forces **at least one cost 1 per column**. More generally suppose this last property holds with m odd, prime power or not. Both rows have a cost >1. Exchange them and permute columns to put costs `(r,1,1)` and `(1,s,t)`, with `r,t>1, s≥1`. Write the output as `(X,Y,Z)`. In an all-mixed match (`s>1`) we may order the last two paid denominators in A increasingly; when s=1 the common paid column is Y.

A column `r/L + 1/M = 2/X` with `(r,L)=1` has

    2L = rX+a,    2M = X+r a',    aa'=X²,    (a,r)=1.

Indeed `r|2M−X` by clearing, and `(2L−rX)(2M−X)=rX²`. Conversely these conditions with integrality give the paid column. Thus choose positive `aa'=X², bb'=Y², cc'=Z²` with both factors of the same parity as their slot. Require `(a,r)=(b',s)=(c',t)=1`. Put

    U=rX+a,   W=Y+s b,   V=Z+t c,
    r/U + 1/W + 1/V = 2/p.                                      (2)

These are twice the reduced denominators in A; (2) forces the other row by the column equations. The least needed m is `lcm(r,s,t)`, since larger common scaling cancels. In particular all of U,W,V are even.

**Cutoff.** Put `L=min(W,V), J=max(W,V), D=2/p−1/X`. Then

    1/L+1/J = D + a/(XU).

If `2X<p`, positivity forces `r<2a/(p−2X)≤pX²`; also `L≤2pU≤2p(pX³+X²)=:H` by integrality of the numerator over pU. If `2X>p`, `L≤2pX/(2X−p)=:H`. Crucially **`1/L≠D`**. Every expansion `2/p=1/X+1/L` comes from `(2X−p)(2L−p)=p²`; all positive divisors are 1 mod 4, so L is odd. This uses the half-numerator 2 at a limiting two-term expansion; at numerator 8 the binary expansion of 4/p would be impossible outright for these primes, so this is not a 4-only positive mechanism. If `1/L>D`, then `a/(XU)>1/(pXL)`, hence `r<pXL`. If `1/L<D`, then `J≤pXL`, so `r≤2LJ` by reducing (2) (`gcd(r,U)=1`). Thus in this second regime `r≤2pXH²`. With r bounded, `J≤pUL` by subtracting `1/L` in (2). This bounds every cost in terms of T, hence p, without a prime support restriction. It is not a bound on a common scaling of a match.

For `m=q^k`, q an odd prime, both r and t are positive powers of q. Reducing the cleared (2) mod q, using `q∤U`, gives

    q | (2Z−p)Y−pZ                       if s>1,
    q | (2Z−p)(Y+b)−pZ                   if s=1.

In the latter case B likewise gives `q|(2X−p)(Y+b')−pX`. The common-column integers are nonzero by the even-denominator argument. The all-mixed integer is nonzero since `1/Y+1/Z=2/p` would give `1/X=2/p`. These controls do not assume `q∤pXYZ`.

## 3. Falsifier (CERTIFIED)

At **2521 and 3361** (both 1 mod 840) the complete reverse test gives 9 and 15 sorted ordinary triples respectively, and no joins (1) at any odd prime power, even allowing a common paid column. Also none at 97, 193 or 577. At 13 there are two all-mixed hits at 27, both giving `(5,10,130)`; one uses `(90,3780,49140)` and `(270,140,1820)`.

**Correction after Opus review.** The first replay imposed `Y≤Z` as well as `W≤V` in the all-mixed branch. Only the latter is legitimate. Removing the former recovers a second all-mixed match at 241 with `m=23`, `A=(1386,8381016,92191176)`, `B=(1518,364392,16632)`, `T=(63,30366,1446)`, and raises the all-mixed count at 17 from two to three. Every stated null survives. Printed common-column counts can include both row orders.

Replay from root, Python integers, SymPy 1.14 factor proposals checked for primality below 2⁶⁴ and product, lane replay after correction. The Opus review independently reproduced the corrected hit sets for the displayed inputs (17 in the addendum), plus direct small-m tests at 13, 97, 241, 2521 and 3361:

    ulimit -v 500000
    timeout 90 uv run --offline --no-project --with sympy python -B scripts/z100_multiple.py 13 17 97 193 241 409 577 2521 3361

The reverse search is only to **refute** supply. Generate sorted targets by `p/4<x≤3p/4`, `h=4x−p`, `(hy−px)(hz−px)=(px)²`; `x<p`, so every smaller factor is `p^i d, i=0,1,2, d|x²`. Try every orientation. Use the q restrictions above. Loop b,s (`W≤H` when all mixed), a,r. The positive residual `1/V=2/p−1/W−r/U` decreases in r. When V is integral recover `c=gcd(V−Z,Z²)` since `V−Z=t c` with `(t,c')=1`; check parity, `t=q^j>1`, and both actual rows using rational arithmetic. No bound on k is supplied by the user or assumed.

## 4. Screens and gap

| Screen (`data/z58/screens/`) | Test |
|---|---|
| F1 odd squares | (1) targets ordinary ES, not a pure ET type at composites; scaled solutions are possible there. No square-sensitive forcing step has been obtained. |
| F2 8/131, 8/241 and R₈ zeros | The parity stop uses 2/p binary denominators. At 8 the half-sum is 4/p, **not** 2/p; neither existence nor a C-even conclusion is transported. At 241 even the output slot 63 is odd. |
| F3 composite zeros | No claim at the 285 composites or that a normalized solution at a multiple is primitive at p. |
| F4 restricted primes | 409 admits a common-paid match, 577 does not, despite both being (★) zeros. No dependence on positivity of (★) or 𝔊*. |

B1–6: unbounded m before the proof; p fixed, no mean, no main-term inference from many rows, no signed solution or coset coverage. The remaining tie is (1) in **all three** columns, not just disjoint prime support. Universal supply at odd prime powers already fails. The next adverse test is whether allowing genuinely overlapping unpaid profiles at composite m buys anything other than encoding a known T back into two rational points. A forward construction, not reversal of the enumeration, is needed.

## 5. Overlapping unpaid columns: rigidity with fixed support

Take m odd throughout this section, with S a finite set of odd primes. Both costs in a column may exceed one. In lowest terms write `r/L+s/M=2/T`, with r,s odd, hence coprime. The same calculation gives

    2L=rT+s d,   2M=sT+r e,   de=T².

Indeed `s|2L−rT` by `(s,M)=1`, and symmetrically for r. Recovering exact reduced costs in the converse requires `(d,r)=(e,s)=1` as well as integral L,M. Thus if multiplier primes stay in S, the ratios `x_i=s_i/r_i` are positive S-units, and the first row requires

    Σ 1/(T_i+d_i x_i) = 2/p.                                      (3)

**Proposition.** Per ordered target T and fixed split `d_i|T_i²`, the number of ordered pairs of normalized rows satisfying (1) with multiplier supported on S is bounded by a constant depending **only on |S|**, even if both rows have all costs >1. Neither the denominator primes of the normalized rows nor the primes of pT₁T₂T₃ have to lie in S.

**Proof.** Clear (3) and remove zero coefficients. There are at most eight monomials with exponent vectors in `{0,1}³`. At any solution partition the terms into minimal vanishing sums. In each block divide by one term. By the Evertse–Schlickewei–Schmidt theorem on nondegenerate linear equations in multiplicative groups (Ann. of Math. 2002, Thm 1.1), there are boundedly many choices for the monomial ratios in the block: at most seven variables, group rank at most `3|S|` as an image of the three S-unit groups. A two-term block fixes the sole ratio directly. There are boundedly many partitions.

If the exponent differences within blocks span rank three, the ratios determine x uniquely by taking real logs. Otherwise there is a nonzero integral vector n perpendicular to all these differences; replacing `x_i` by `x_i u^{n_i}` preserves all blocks, hence (3) for every real `u>0`. Compare limits at zero and infinity: the sum of `1/T_i` over positive exponents equals that over negative ones. With three moving coordinates the singleton side has `1/T_i=2/p`, impossible. With two, their T's are equal. But `4/p=2/T+1/Z` gives `(4T−2p)(4Z−p)=2p²` with the odd positive second factor 3 mod 4, impossible. One moving coordinate cannot balance. Thus rank three is forced. Reduced r,s are recovered from x and then both rows are fixed. ∎

This controls arbitrarily high exponents on any given finite set, not just prime powers, and does not assume that actual ES denominators are smooth. It does **not** prevent a single match. It also does not give a computational height bound.

## 6. Moving primes: how much abundance actually costs

Fix a hard prime p. In §§6–7 we use `p≡1 (3)` for the unmatchability argument, `p≡1 (4)` for distinct T, and `p∉{5,7,13}` for the local checks. Measure a normalized row `R_i=r_i/L_i` by maximum reduced numerator. For the forward experiment take **all** ordered positive rows summing to `4/p` with `r_i≤H, L_i≤4p⁸H`. This denominator bound excludes no match with both rows of height ≤H: for sorted T, `T₁≤p`, `T₂≤2p²`, `T₃≤pT₁T₂≤2p⁴` by positive residuals, and apply §5. We restrict matches to odd m. Call a pair *separated* when the six reduced numerators are >1 and their product m is odd, squarefree and has at most B prime factors, B an absolute constant. In particular every column has two unpaid entries, not a scaled slot. These rows give solutions at the **same** mp by taking `A_i=m L_i/r_i` and similarly B (here the row name B and the absolute bound are distinct).

**Proposition.** For some absolute B and all sufficiently large H depending on p:

* There are `O_p(H³ log⁸(2H))` rows in the whole experiment.
* There are `≫_p H³/log⁶ H` distinct rows belonging to separated pairs but having **no possible midpoint partner**, even outside the experiment or at another multiple.
* **If** ES(p) holds, there are `≫_p H³/log⁶ H` distinct rows in separated **matches**. This last assertion is reversible by (1), and is **only a control** on the use of multiplicity.

**Upper bound.** For fixed denominators, put `Q=lcm(L₁,L₂,L₃)`. Since each entry is strictly below 1, the numerators inject into their residue groups. The map from the product of those groups to `ℚ/ℤ` given by the sum has image of order Q, so any specified sum gives at most `L₁L₂L₃/Q` rows. This fibre bound is at most `(4p⁸H)³/Q` by the denominator cut. There are at most `τ(Q)³` denominator triples at Q. Sum for `Q≤(4p⁸H)³` using `τ(Q)³≤τ₈(Q)` (prime powers by induction) and the elementary harmonic sum bound for the eightfold divisor function.

**Both supplies.** For the negative control use the rational centre

    a_i/b_i = (7/(6p), 7/(6p), 5/(3p))_i.

Its sum is `4/p`. Take the two rows

    (a_i N ± b_i h_i)/(b_i N),     h₃=−h₁−h₂.                    (4)

Require all six chosen numerators to be odd, pairwise coprime, squarefree and almost prime as specified, and `N` prime to every b. Then fractions are reduced: a prime in common with N divides both signs, and `gcd(a_i N,b_i)=1`. In a small box about `(N,h₁,h₂)=(H/20,0,0)` of side `c_p H` (take a sufficiently small absolute multiple of H/p), all numerators lie between a positive multiple of H and H, the denominators are within the experiment and every entry is **greater than 1/p**. Any midpoint with any positive partner would have `T_i<2p` throughout. Clearing the target equation forces some T divisible by p, thus equal to p. But `3/p=1/Y+1/Z` would imply `(3Y−p)(3Z−p)=p²`, impossible at `p≡1 (3)`. Hence each row is unmatchable on its own, not just badly paired. For the positive control replace the centre by `1/T_i` from a given ES solution. Use the same box with smaller constant if necessary, dropping the lower bound `1/p` on entries. The midpoint then pays automatically. Different parameter triples give distinct first rows because the reduced denominators recover N.

**Sieve details.** The six homogeneous forms in (4) are pairwise nonproportional. Fix a residue class on all primes up to a sufficiently large constant depending on p (and T in the positive control), including all prime divisors of the b's and of one nonzero rank-two minor per pair of forms. Require N prime to these primes and all forms nonzero there. For the unit centre choose `N=1,h₁=h₂=0`. The same works for the negative centre except at 5 and 7. At 5 take `h₁=0,h₂=1` and N nonzero avoiding `7N=±6p`; at 7 take `h₁=h₂=1`, N nonzero avoiding `5N=±6p`. This works since p>7. Combine by CRT.

On the remaining primes ℓ the union of the six zero hyperplanes has `6ℓ²+O(ℓ)` points. For squarefree d composed of these primes let ρ(d) be the multiplicative count. Counting by boxes modulo d on the fixed progression gives main density `ρ(d)/d³`, error `O_p(ρ(d)(H/d+1)²)` for `d≤H^{1/2}` (T fixed also). The sum of errors is `O_p(H^{5/2+o(1)})` since `ρ(d)≤6^{ω(d)}d²`. Thus the ordinary lower-bound fundamental lemma at dimension six, level `H^{1/2}`, and cutoff `H^δ` with absolute δ>0 sufficiently small gives `≫_p H³/log⁶ H` survivors; the dimension condition and product size follow by Mertens. Each numerator is ≤H, so `B=⌈6/δ⌉` suffices.

To exclude a common prime `ℓ>H^δ` of two forms, sum `O_p(ℓ(H/ℓ+1)³)` per prime up to H using the rank-two count. This costs `O_p(H^{3−δ}+H² log H)`. For a square factor above the cutoff count modulo `ℓ²≤H` with one linear equation, giving `O_p(H³/ℓ²)` per prime. These losses are negligible. This proves both estimates without requiring simultaneous primality. ∎

**Numerator control.** The same supply of separated pairs exists at **8/131 and 8/241**, where no midpoint match is possible at all. In (4) take the centre `(9/(4p),9/(4p),7/(2p))`, of sum 8/p. For the sieve modulo 3 take `N=1,h₁=1,h₂=−1`; modulo 7 take `h₁=0,h₂=1` and N nonzero avoiding `9N=±4p`. At every other fixed prime use `N=1,h₁=h₂=0`. The same argument applies, with `8/(mp)` rows. The target failures are the full numerator-8 controls in `FRONTIER.md` §4.2, not C-even-line failures. Thus even quite strongly mismatched row profiles at a common multiple come free at the adverse numerator.

**Consequence for the attack.** Smooth auxiliary support of fixed rank cannot give unboundedly many normalized matches, whereas constantly many *moving* primes already suffice for maximal-power growth if one knows a solution. But whole families of the same growth order in H (up to logarithms) fail even the archimedean slot test plus the forced p-slot. There is no inference of a match from these counts. In particular using (4) with a unit centre to choose the multipliers is exactly the reverse coding to avoid. No average over p or efficiency in p is asserted. The remaining possible route would need to select rows by an independent arithmetic constraint on their partners, not by high multiplicity or small Ω.

## 7. A rigid exchange before choosing the target

Try something stronger than disjoint support. Require **four distinct odd primes** `u,v,w,z≤H`, `m=uvwz`, with the exact ordered costs

    A: (u,v,w),    B: (v,u,z).

Thus they exchange two primes, each carrying a fresh one in the last slot. At any p there are `O_p(H²/log² H)` normalized matched pairs of this profile. Indeed fixing T and splits (finitely many by §6), u,v determine `x₁,x₂` of (3); hence `x₃=z/w` is determined and in lowest terms, so §5 fixes both rows. Use the elementary upper bound on the prime-counting function.

**Sharp power, relative to Green–Tao–Ziegler.** At every fixed hard prime there are `≫_p H²/log⁴ H` distinct rows A in this profile having no possible partner. If ES(p) holds, there are also `≫_p H²/log⁴ H` distinct rows A in matches of this exact profile. These are counts at *one* p over the changing prime inputs, not assertions about prime denominators of ES solutions.

For the negative test, in (4) take

    centre = (7/(4p), 7/(6p), 13/(12p)),    h=(3j,−2j,−j).

All coordinates stay >1/p in a sufficiently small box around `(N,j)=(H/100,0)`, so the §6 obstruction applies. The four numerators are precisely `7N±12pj, 13N±12pj`. These integer linear forms are pairwise nonproportional and locally admissible: take `N=1,j=0` away from 7 and 13, and at either of these take `j=1`, N nonzero avoiding the at most two forbidden residues. For the **positive control only**, use the unit centre and

    h=(T₂ j,−T₁ j,(T₁−T₂)j).

This gives `N±T₁T₂ j, N±T₃(T₁−T₂)j`. Again these are pairwise nonproportional: the T's are distinct by §5 and `T₁T₂=T₃|T₁−T₂|` would equate one unit fraction with the sum of the others, impossible since `2/p` is not a unit. Take `N=1,j=0` at every prime for local admissibility.

In each case use the finite-complexity linear equations in primes theorem (Green–Tao, *Linear equations in primes*, with the inverse and Möbius inputs of Green–Tao–Ziegler and Green–Tao; fixed coefficients only). Choose the indicated box of side `c_p H` sufficiently small that all forms have size comparable with H and below H, and entries are positive. Pairwise nonproportionality implies finite complexity and local factors `1+O_p(ℓ^{-2})` outside fixed primes, so the positive singular series gives `≫_p H²/log⁴ H` simultaneous prime values. There are only `O_p(H)` points with a repeated value. Primes this large do not divide the fixed b's; a prime dividing N and one sign would divide both signs, hence all fractions are reduced. The first row recovers N and j. At **8/131 and 8/241**, use the same negative construction replacing 7 and 13 by 11 and 41 respectively: the centre sums to 8/p, local tests are identical at 11 and 41, and there is no match by the full target failures.

**Decision.** The exchange relation is available before picking target factors, but cannot by itself force a match. The prime-pattern theorem only supplies matched rows when fed an already successful centre. I would retire multiplicity as a forcing mechanism. An adverse test is to close the exchange into a three-cycle; there is a further rigidity here.

## 8. Closing the cycle kills unbounded growth (PROVED)

Suppose costs are `(u,v,w)` versus `(v,w,u)`, with u,v,w odd and **pairwise coprime** (not necessarily primes, and no fixed support). At any fixed prime `p≡1 (4)` there are only finitely many normalized matches, effectively enumerable. Fix T and a split as in §5. Rotate so u is largest, and put

    L₁=T₁u+d₁v,   L₂=T₂v+d₂w,   L₃=T₃w+d₃u.
    F=p(u L₂L₃+v L₁L₃+w L₁L₂)−2 L₁L₂L₃.

Equation (3) gives `F=0`. But `F(0,v,w)=vw(Av+Bw)`, with

    A=d₁[p(T₂+T₃)−2T₂T₃],    B=d₁d₂(p−2T₃).

Neither is zero (the first would force `1/T₁=2/p`). Hence `Av+Bw=k u` with integer `|k|≤|A|+|B|`, by coprimality and maximality. This puts every point on a finite list of projective lines.

On any such line containing a positive point the cubic does not vanish identically. For k=0 the ratio v/w is fixed and u can vary through all positive reals. In `u/L₁+v/L₂+w/L₃=2/p` the limits at zero and infinity would give `T₃=T₁`, impossible by §5. For nonzero k, each pair among u,v,w restricts to independent linear forms on the two-dimensional subspace since all three coefficients of the relation are nonzero. Thus each summand has an uncancelled simple pole on the projective line when considered by itself. A constant sum requires all three poles to coincide (otherwise there is a singleton pole), impossible since the coefficient matrix of the three L's has determinant `T₁T₂T₃+d₁d₂d₃>0`. Thus each line gives at most three projective points, each with at most one primitive positive integral representative. The row pair is then fixed by §5. ∎

**Checkpoint.** A first cycle would still pay by (1); finiteness is not emptiness. The adverse next test would be to eliminate all such cycles at a hard input, e.g. 2521, using the line test with modular filters before relying on any supply theorem. This only tests a method. The missing positive step is to force an actual column match for a fixed arbitrary p *without* first supplying T. Neither growing the multiplier nor making the cost supports exchange primes provides that step here.
