## §0
Result: **152217035788476481** traps every ranked path from q=97 with all three faces even allowing d=1 (§1B), refuting both modes. A different planted pattern traps infinitely many ES-soluble Mordell primes under Schinzel H (Dickson alone for d>1).            Label: CERTIFIED (explicit trap, two in-lane checks and independent Opus replay); PROVED (elementary packet criterion and local contractions §§6,9–10); CONDITIONAL (§§2–3 and §7 replant)
Scope: §§1B,2 trap only the **unamended** `notes/z86/ESCAPE.md` §7 positive-character divisor rule. Not a counterexample to ES. §§6–8 PROVED elementary negative-payment and joint contractions, CERTIFIED strict repair exits at both explicit traps, PROVED elementary repair with bounded rank loans at all sufficiently large primes on the exact §3 and §7 variant progressions; the simultaneous second-loss replant is CONDITIONAL on Schinzel H. §§9–10 PROVED elementary local obstruction to stopping (neutral returns, power amplification and orbit bound), CERTIFIED two examples; not a proof of ultimate termination at a hit.
Review: cross-model Opus ACCEPT, `data/z87/xreview/REVIEW_SIBLINGS_OPUS.md` (§§1–4), `data/z87/xreview/REVIEW_SIBLINGS_R2_OPUS.md` (§§6–8, coverage in each report); `data/z87/xreview/REVIEW_SIBLINGS_R2B_OPUS.md` (§§9–10, independent example replay)
Triage: METHOD-CX
STATUS delta: none

# Siblings, complementary pivots and joint sign loss

## 1. Screen and target

Use the reviewed `notes/z86/ESCAPE.md` §§1,7–8 (`data/z86/xreview/REVIEW_ESCAPE_OPUS.md` §§4–5). At prime p in 𝔐, χ is Legendre mod p and q the least nonresidue. State `1≤y<p` starts at q with unrestricted bound. At each `a|p+y`, `1≤a<p`, `χ(ay)=−1`, put `b=(p+y)/a, t=⌊b/y⌋+1, f=ty−b`. Only use t strictly below the incoming bound. At f=1 win by `FOREST_DEEP_ASTRA.md` §2. Otherwise at t≥2 move to `z=ad<p` with bound t for every `d|f, χ(d)=+1` (either allow or exclude 1). At any y≡3 mod 4, regardless of bound, test *all* two-term completions with first denominator `(p+y)/4, p(y+1)/4, p(py+1)/4`. No other edges or stops.

This keeps p fixed, no moment, density or counting-to-existence step (B3,4,6). B2 is genuinely tied: a word needs `b≡−1 mod y` for an actual factor of `p+y`; a face needs `d|B², d≡−B mod A` for the reduced residual A/B. The latter follows exactly from `(Ax−B)(Az−B)=B²`, with positive factors. Character alone cannot give those classes. No claim for fixed menus (B1), relaxation transport, signed words or one-way closure (`notes/z83/ES_JUGULAR.md` A). The fixed tuple below **defeats** a rule; it does not claim to force ES for arbitrary p.

## 1A. Forcing attempt: primitive siblings (elementary)

Suppose `p>4q⁴`. From `(q,1)` let `R=−p mod q>1`; from `(R,q)` let `h=−((p+R)/q) mod R>1`. Thus `1<h<R<q`, `(R,h)=1`, and the two full moves are legal (defects below q). Put `Y=qh`. The last bound is `⌊(p+R)/(qR)⌋+1`. At Y, **every** divisor `a=R/r` of R is a positive pivot, since `p+Y` is a multiple of R and all its factors in R are small. Exactly `r<h` pass the bound, all with rank >1. Indeed compare `(p+Y)r/(YR)` to `(p+R)/(qR)`; after multiplying by `qhR` the difference is `p(r−h)+rY−hR`, with absolute size >qhR and the sign of `r−h`. Also every resulting `ad≤RY<p`. No claim that these are all pivots if `(p+Y)/R` splits.

Call a child fresh if it does not divide R; all divisors >1 of R were already available directly from q with larger bound. Let `V=−((p+Y)/R) mod Y=1+qk`, `0≤k<h`, since `p≡−R mod q`. The defects are **jointly**

    f_r = rV − m_r Y = r + q (rk mod h),     m_r = ⌊rk/h⌋.

Here `r<q` prevents an extra carry. Because `(r,Y)=1`, `g=(r,f_r)=(r,m_r)` and `f_r=g f_{r/g}`: writing `(r/g)k=hm′+e` with `0≤e<h`, `g|m_r=gm′+⌊ge/h⌋` gives `ge<h`. The new index has gcd 1 with its carry. Call such an index primitive.

**Criterion.** The active packet has neither word nor fresh child iff **every primitive defect is a negative-character prime**. Indeed at a primitive index any positive-character divisor d>1 is coprime to r, so `ad` does not divide R. Such a divisor exists for every composite (positive factor, or product of two negatives), and 1 itself as defect would be a word. Conversely if all primitive defects are negative primes then `f_r=g·(negative prime)` with `g≤r<q`; the only positive divisors divide g, hence r. This is stronger than testing the principal defect or just decreasing rank. In particular for `k>0` even one primitive `(r,rk mod h)` of matching parity forces a fresh child since its defect is even and >q; for `k=0` there is a word. At `1012321`, `(q,R,h)=(11,9,4)`, principal 23 is negative prime but the primitive sibling r=3 has defect 25. This is only a local demonstration; a face already wins at q.

Joint failure also reaches back to the *actual* prime factors of the earlier siblings. If `2|R`, no negative prime may divide p+2: its complementary negative pivot gives a word since the prime is odd. More generally for `d|R, d>1`, a negative `b|p+d` with `b≡−1 mod d` gives a word at the direct child d, since `a=(p+d)/b` is negative, ≥q, and `(b+1)/d≤((p+d)/q+1)/d` is below the initial bound. For d=3,4,8 any negative prime factor suffices: for 3,4 use `χ(ℓ)=(−d/ℓ)` at odd primes to get `ℓ≡−1 mod d`; for 8 negative primes are 5,7 mod 8 and one can multiply a 5 by 3 (always present, positive). For d=1 when allowed the same holds since `a≥q` and `b+1≤(p+1)/q+1<⌊p/q⌋+2`. For distinct d dividing R, negative prime factors are private since differences are <q. These simultaneous restrictions need not contradict one another.

## 1B. Unconditional counterexample (CERTIFIED)

Set `p=152217035788476481`, `Q=1569247791633779`, so `p=97Q−82`. This is a Mordell-class prime with least nonresidue 97. Here is a closed invariant; the incoming caps are upper bounds. The products in the second column factor p+y into primes, grouping `82=2·41`.

| y | factorization | all sign-eligible a : f (before the rank cut) |
|---|---|---|
|97|2·76108517894238289|1:82, 2:41|
|1|2·113·673526707028657|none|
|2|3²·11²·1553·90004438099|none|
|41|2·3·9222589·2750800883|none|
|82|97·Q|97:13, Q:67|
|1261|82·1856305314493631|1:373, 2:817, 41:778, 82:389|

* From 97 all children lie among 1,2,41,82. At 82 the children are 97,1261 with bound 19137168190656 or Q,67Q with bound 2. All six fixed states are ≠3 mod 4.
* At 1261 the first two ranks 120711368587215 and 60355684293608 **exceed** the cap; the active defects are 2·389 and 389. The prime 389 is negative. Thus one can only return to 41 or 82; this is precisely §1A with `h=13,k=4`. Unlike the pattern in §2, here it matters that the other pivots are forbidden.
* Neither Q nor 67Q has `y−1|p+y`, the only possible rank-one word. Only Q needs faces. With `B=p(p+Q)/4, p(Q+1)/4, (pQ+1)/4` respectively, the residuals reduce to `Q/B`. The complete divisor counts for B² are **2187,2187,4725**, respectively; **zero** satisfy `d≡−B mod Q` in each. See the factorizations printed by the independent checker.

The full invariant works for either rule; the d>1 subgraph omits 1 and Q. In contrast, the word `(u,v,t)=(3,2201387,23048656111)` has `p=tuv−u−v`, `4|tu−1` and is a genuine ES exit *outside* the graph. The preliminary plant `101704449252224641` closes with d>1 but allowing 1 gives the word at y=1, a=14051. Both were sought by requiring the three principal shifted quotients prime, `p≡−82·389 mod 13`, least q=97 and negative 389. The finite verification does not rely on completeness or primality tests of the candidate sieve.

## 2. A different small closed set with an unbounded leaf (elementary)

Write

    q=1117, s=509, R=2s=1018, h=73, Y=qh=81541, j=2R−q=919.

Take p=qQ−R sufficiently large with §3 conditions. In particular p≡1 (24), q really is least, Q prime ≡3 (4),

    p+q=2P, p+R=qQ, p+Y=R U,
    p+1=2V, p+2=3W, p+s=30X

with all capital letters on the right except R prime. (The q in these formulae is prime too.) For positive y=1,2,s **all** factors of p+y are positive-character: the forced small factors are <q, and the remaining single prime then has the same sign. No orientations. None of these y is 3 mod 4.

* At q, P negative, the only orientations a=1,2 have defects R,s respectively. Thus every child is in {1,2,s,R}.
* At R positive there are exactly two negative pivots, q and Q: `χ(qQ)=χ(R)=+1`. Their defects are `−Q mod R=h` and `−q mod R=j`, respectively, both primes below q. Hence children q,Y or Q,jQ. The **large complementary pivot** a=Q has rank `⌊q/R⌋+1=2` so the latter two children have bound 2.
* At Y negative, U negative and the only pivots are a=1,2,s,R. Their defects, in order, are

      31177, 56359, 25693, 53617.

  These are distinct negative-character primes. There is no positive d>1 anywhere on this row. If 1 is allowed every child is in {1,2,s,R}. No rank bookkeeping can enable any more orientations at the fixed states. All those states are 0,1,2 mod 4.
* At y=cQ for c=1 or j, only rank 1 can be used. A word would need `a=(p+cQ)/(cQ−1)`; as Q grows this tends to `(q+c)/c`, nonintegral for c=j and integral but never attained for c=1 (`q+1≠R`). No further moves. The leaf jQ is 1 mod 4. **Only when d=1 is allowed**, Q itself is reachable and needs the next face check.

For this check additionally take `(p+Q)/24, (Q+1)/24, (pQ+1)/24` prime. The three reduced residuals are Q/B with `B=p(p+Q)/4, p(Q+1)/4, (pQ+1)/4` respectively. Each B is `6mN`, m=p,p,1 respectively, N the corresponding extra prime. A divisor of B² is `D m^i N^k`, `D|36`, `0≤i,k≤2` (i=0 suffices for m=1). Modulo Q evaluate at Q=0: m becomes `u=−R,−R,1`, N becomes `v/24` for `v=−R,1,1`. The face would force

    D u^i (v/24)^k = −uv/4   (mod Q).

These are not rational equalities. In the first case s-adic valuation would require i+k=2 but the right side is negative. In the second it requires i=1 but the right side is positive. In the third the signs disagree outright. Thus for large enough Q all faces fail. This checks every path including when rank-one words or unranked terminal checks are allowed. The subset without d=1 does not need the extra primality conditions at all.

## 3. Simultaneous realizability (conditional)

Use the CRT progression `Q=Q₀+Mn` specified by `scripts/z87_siblings.py`. For the ten integer polynomials

    p, Q, (p+q)/2, (p+Y)/R, (p+1)/2, (p+2)/3, (p+s)/30,
    (Q+1)/24, (p+Q)/24, (pQ+1)/24

it checks divisibility and that the values at Q₀ are units modulo every prime dividing M. Each divided coefficient stays fixed modulo those primes on the progression, since M is divisible by each denominator times each such prime. The modulus includes every prime through q; at any other prime outside M, each leading coefficient is a unit and their product has degree only 11, so no fixed prime divisor. The linear forms and the quadratic have positive leading coefficients; the latter has original discriminant `R²−4q=1031856`, nonsquare, so also irreducible after substitution. Thus Schinzel H supplies infinitely many simultaneous realizations. For d>1 delete the last three forms and also `(p+1)/2` (1 unreachable), and use Dickson alone.

The local tests are short: `Q=7,2,7,46,436,1,954` respectively modulo `16,9,25,h,s²,q,1123`; for each remaining odd prime r<q or r in the four-defect list take the first residue where the ten undivided values are units and `(p/r)=+1` or `−1` respectively. The script verifies existence, all prescribed defects, signs and gcds by small exact arithmetic. As p≡1 mod 8, reciprocity gives exactly the desired signs, including least q, hence also the hard classes. Finally `p≡−4 mod 1123`, so `t=(p+4+1123)/(4·1123)` is integral and positive. The word `(4,1123,t)` wins outside the search (slot 4; denominators `1123t−1, pt, pt(1123t−1)`). Thus the traps are ES-soluble, not just indeterminate inputs.

Replay `ulimit -v 2500000; timeout 20 uv run --offline --no-project python -B scripts/z87_siblings.py` (one lane checker; trial division). Output: 192 CRT primes, 1658-bit modulus, maximum absolute face-difference numerator 67132291477. No claim that these forms have been made simultaneously prime unconditionally.

## 4. A two-row forcing attempt after the refutation

The failure of §1B depends on cutting a large-rank sibling **before** it pays. As a different rule, at the single packet of §1A let even an inactive `r>h` fully pay a positive defect, provided the very next orientation has rank below the original incoming T at Y. Do not restart the rule at unrelated states. There is a guaranteed such orientation, not just a hope that the next shift splits:

* Write `p=qRT−Y−R`. Then `b=r(qT−1)` at the borrowed row, so `t_r=⌈rT/h⌉` since `r<q`. Unless the principal pivot wins (`h|T`), `h∤rT` by coprimality. Thus `f_r≥q+r>2r`.
* At the fresh `z=(R/r) f_r` we know `Y|p+z`. If χ(f_r)=+1 then Y itself is a negative pivot and its rank is `⌈t_r/f_r⌉=⌈rT/(h f_r)⌉≤⌈T/(2h)⌉`. Other pivots under T are also allowed. This contracts **past** the entry bound despite the intermediate rise.

At the explicit trap use r=82, a=1, f=373 positive. At z=373 use a=97 instead (rank 4207098637088 below T), defect 42 and d=6 to reach 582, where a=3671 gives a word of rank 71245246147. No d=1 required. But all four Y defects of §2 are negative, **including both inactive siblings**, so this amendment also fails conditionally. Sign repair rather than more positive subfactors would have to enter somewhere. Neither the criterion nor this additional forced orientation implies a win at arbitrary p.

## 5. Falsifiers and replay

|Screen (`data/z58/screens`)|Answer|
|---|---|
|F1 odd squares|No negative unit Jacobi symbol, no initial q.|
|F2 numerator 8|The sign-to-five-slot implication is only for 4. No inference at 8/11, 8/17, 8/131, 8/241. The eligible R₈ controls are run at numerator 4 only.|
|F3 composites, 4545 and Z₇|No composite transfer, and every explicit trap prime is certified.|
|F4 restricted zeros and stress|Both modes win on the 85 controls: the 50 reviewed z86 inputs (including all 14 (★) prime zeros, `13784401`, `40013²±840`), additional 1 mod 8 z58 screens and eight q=13 adversaries. This did not predict the planted failures.|

**Replay from root** (one lane; exact original BFS in both modes, separately implemented all-divisor invariant and face checker for the main trap; full Lucas primality checks, no independence claim for auxiliary panel runs):

```
ulimit -v 2500000
for s in cert test; do
  timeout 60 uv run --offline --no-project --with sympy python -B scripts/z87_siblings_$s.py || exit 1
done
# Optional discovery, candidate proposals only; both explicit primes occur.
g++ -O3 -funroll-loops -std=c++17 -Wall -o /tmp/z87_siblings_sieve scripts/z87_siblings_sieve.cpp
timeout 30 /tmp/z87_siblings_sieve 160000000000000000
```

The BFS exhausts after 6 and 8 queue removals respectively at the main trap. Neither the f=1 word bridge nor the original forced-prefix result is refuted. `WAVES.md` z86 quotes only the valid prefix and finite controls, not the conjecture.

## 6. R2a: paying a negative defect through a duplicate (elementary)

Here change the rule, retaining §1's hits. At **negative** y allow full payment `z=af<p` also for negative f. Then `p+z=y(at−1)`. For any negative factor λ of y, `y/λ` is a legal sign choice at z, with rank `⌊λ(at−1)/(af)⌋+1≤⌈λt/f⌉` (`ESCAPE.md` §7). Positive f instead uses y, rank `⌈t/f⌉`. Always check the cap. A negative prime defect can therefore enable a forced large step, not just prohibit all d>1. On the first packet of §1A the principal r=1 negative defect at least halves the rank (rounded up) since `1+qk` negative implies `k≥2`. For an initially inactive r the repair with λ=q still pays past entry T if `h f_r≥2qr` and T is large: `t_r=⌈rT/h⌉` gives rank `≤⌈T/2+q/f_r⌉`. The stronger inequality is not automatic for every r.

**A second joint contraction.** Write `y=cg` negative with c positive-character, g negative-character, `B=bv|p+y` with b,v positive-character. Suppose both pivots B,b are active (ranks ≥2 below the entry bound), `1<v<c`, `v q>g`, and `By<p`. Put `F=−(p+y)/B mod y`. Either there is a word, or positive F gives a half step, or **a negative F can be fully paid to the same `w=B F` with an admissible positive pivot c**, subject to rounding as follows:

* If `vF≥y`, use B. The next rank with c is ≤`⌈(v/c)t_B⌉` since `g/F≤v/c`.
* Otherwise pivot first at b, not B. Its defect is `vF`, still negative; payment gives `b(vF)=B F`. Now the rank with c is ≤`⌈(g/(vq))t_b⌉` since `F≥q`. This deals with the dangerous `F<g` where paying from B might raise rank. The payment uses the **nonprimitive duplicate** of the primitive residue. In both cases the stated bound drops strictly when the incoming pivot rank exceeds `1/(1−ratio)`.

**An automatic case, not conditioned on planting.** In §1A let p>8q⁶, r<h, `c=R/r>h` odd, h odd and `Y/2<g=f_r<Y` a negative prime. Then the packet forces this bridge with **no loans**. Indeed `z=cg` is odd, so `p+z` is divisible by 2Y. Take B=2h, b=2, v=h. Both ranks beat that of c at Y: `2z>cY` and the gap in the main terms `p/(cY)−p/(2z)` is at least `p/(2q⁶)>4`, exceeding floor and additive errors. Also `Bz<2q⁴`; both ranks exceed `4q²`, and each ratio is ≤`1−1/q²`. Thus even if *all* primitive siblings are negative primes at the next state, one can force a payment past that state with strictly smaller rank. This is a local contraction, not a way to iterate the size and parity hypotheses unconditionally.

**A different multiplier on the planted pattern.** The joint contraction lemma applies independently of second-row primality on **every** sufficiently large realization of §2 (here g is below Y/2, but 6 replaces 2). Take `c=509` at Y, `g=25693`, `z=cg=13077737`. Both `B=438=6·73` and `b=6` divide `p+z`: Y divides by full payment and `z≡5 (6)`. They clear the previous cap as `6g>Y`. In §6's lemma `v=73` and the worse ratio is `25693/81541<0.316`. Thus there is either a hit or a second sign-compatible descent even if new prime defects are planted. All size assertions here are for sufficiently large realizations of the pattern. This gives no claim yet at rank one.

## 7. R2a: an actual terminal residue, and what can be replanted

**Borrowing convention.** Allow at most K consecutive rows not beating the best rank so far. Before another loan group, a row must strictly improve this record; terminal face checks never require a rank. Thus any win here still needs a genuine terminal congruence, not an infinite walk. Borrowed rows use t≥2; at most K can precede a terminal face. The §1B trap already loses at K=1 by §4, with d>1 and without sign repair. **Strict sign repair alone** also succeeds there: at 1261 use a=82, pay negative 389 in full to get 31898. The pivot 13 is legal, but instead a=27 gives `37|21719`; state 999 wins by the dual face. For `101704449252224641` the same full payment followed by `(2551,13),(86692,11)` gives state 953612 and the word with a=1066518147, t=100. Both use d>1, K=0 (`scripts/z87_siblings_test.py`).

**Exact CRT in §3 (elementary, no conjecture needed for the implication).** On every sufficiently large prime p of that progression the following repairs force terminal faces, without further factorization assumptions. In each list an entry is `(pivot a, divisor d)`; start at q and first take `(1,1018),(1117,73),(1,31177)`; the third row is borrowed and uses the negative prime defect in full.

* K=1 with d=1 allowed: `(511,10058),(31177,11),(2,231544),(658801187,157),(2135,1)`. This ends at y=2135. For `x=(p+y)/4`, `3351|x` and `3351≡−px mod y`. Thus with `B=px` the actual divisor 3351 of B² supplies the completion. This uses p modulo **5,7,61** at the terminal class, not merely its sign data.
* K=2 and d>1: `(1,26610),(8760737,19),(27641,28489),(1123,5)`. At y=5615, `p≡−4 mod y`, so `x≡−1 mod y` and divisor p of `(px)²` works. This second route uses the extra 1123 congruence chosen to ensure an external ES solution; the first does not.

Both are checked symbolically by `scripts/z87_siblings_repair.py`. All y·a divide M, hence the defect and eligibility checks are fixed (the negative primes of M are q,1123 and G). For large p, all products y·a in each displayed path are distinct, so a new record in y·a means exactly a new lowest rank. This is a true termination argument **only for this progression**. It does not show that the small-prime residues that paid the terminal debt follow from failure of §1's rule.

**Replanting the next primitive loss (conditional on H for simultaneous primality).** Keep the §2 pattern including all four negative prime defects G but vary the CRT in §3. For each `c=1,2,509,1018` in order let g be its §2 defect, `z=cg`. Force

    p+z = q B P_z,     B=73D,   D=14,3,18,1 respectively,
    −(p+z)/B mod z = F,         F=1151,1129,1787,8243 respectively,

with P_z prime and F negative-character prime. These are all the **bounded** positive pivots after repair: divisors b of B. Indeed P_z is positive-character since q and z are negative and all prime factors of B are positive. With the new rank required to beat both the Y row and the original T, the bounded active b satisfy `b z>max(qR,Y c)`. On each one the next defect is exactly `(B/b)F`, no wrap. Hence every positive subfactor leads to a divisor of B; **the only primitive residue is another negative prime**. There is no word at any unbounded positive pivot either (the complementary `qB/b` is checked directly). This is not a new all-path trap: the unbounded pivots can have children, the divisors of B are new states, and full negative payments are allowed in this round.

The replay uses the same local test as §3 for the ten original forms plus these four new linear forms (1723-bit CRT modulus). It verifies all four new slopes after division by qB are integral, no local obstruction at any prime in M, all ≤q included; elsewhere total degree 15 suffices. Thus H applies as before. In the third row `B=1314`, `b=6` still works with `v=219`, so full negative repair actually gives a new state `w=1314·1787`, with the ratio in the second case `25693/(219·1117)<0.106`. The prime status of P_z is not needed to make this move.

## 8. Two sibling routes beat the second plant (elementary implications)

The second loss is real but still does not trap the repair. On the exact variant progression of §7, again without primality assumptions beyond p, **K=1, d>1** suffices. Neither route uses the planted external hit at 1123. Start with `(1,1018),(1117,73)` as before.

* Borrow at Y with `(1,31177)`, then `(73,16114),(437,798541),(3528966,4),(13,2651)`. The second negative payment is the composite duplicate `16114=14·1151`; primary pivot 1022 would have had a tighter cap. The last move borrows again. At y=34463 take the dual face `x=(py+1)/4`, first denominator px. With `D=485506128=2⁴·3·17²·31·1129`, the progression gives `D|x²` and `4D+1=56351y`. Thus `D≡−x mod y` as required for the reduced residual y/x. This route does not use a particular residue at 61.
* Instead take the principal `(1018,53617)`, borrow with `(1,601739)`, then `(509,16),(74187,17),(61,35)` (last move borrowed). Here `601739=73·8243` is the negative full payment. The endpoint is 2135 with the same window and divisor 3351 as in §7. This uses no residue at 1151,1129 or 1787. In both statements about omitting residues retain the least-q and prime assumptions. The two branches use the prescribed 1151 and 8243 defects via p modulo 31177 and 53617 respectively, and the symbol/residue at the corresponding new prime; 1129 also enters the dual divisor.

Thus to kill both **specific** certificates by changing the second-prime residues alone requires changing at least two of them (the first uses only 1151 and 1129 among F; the second only 8243). The argument is one-sided: a different CRT selection, or a failure of these factor shapes at arbitrary p, need not leave either terminal congruence. No proof that every maximal path wins or that every prime has a winning path.

Replay `ulimit -v 2500000; timeout 20 uv run --offline --no-project python -B scripts/z87_siblings_repair.py` (exact small arithmetic; one lane check). Optional `scripts/z87_siblings_symbolic.py` with the same command discovers the §8 paths, keeping only states dividing the known CRT modulus, with queue, depth and divisor limits; no negative conclusion uses this finder. F1–F4 unchanged, nonuniformity in 4 enters at the word or face conversion. Both reduced progressions in p contain infinitely many primes by Dirichlet, independently of H; the simultaneous factorization is the conditional part.

## 9. R2b: two more payments or a neutral word (elementary)

Return to **arbitrary** p and §1A, with `p>4q⁴`. Keep the K=1 rule, including negative full payments. Put `A=⌊√p/(4Y)⌋`. At Y consider any positive-character `a|p+Y` with `R≤a≤A`. Such a pivot beats the entry rank from R since `aY≥Rq h≥2Rq`. The useful size range is nonempty for `p≥16R²Y²`; no conclusion from this budget otherwise.

Here call a row **stalled** only if the following explicit test cannot force a word, a positive state with a known opposite pivot at a new record rank ≥2, or two consecutive negative payments reaching a state with such a record orientation. This is a local method obstruction, not a necessary condition for ES failure: continuation is not success.

Let `g=−(p+Y)/a mod Y`, `z=ag`. At g=1 win, at χ(g)=+ use the full payment and Y. Otherwise `g>q` since `(g,Y)=1` and q is least. Pivot h at z is active since `hz>aY`. Write `F=−(p+z)/h mod z`. If F=1 win. If F>1 is positive-character pay `w=hF`: the pivot z is negative; if F>a one can instead use the smaller negative pivot g, as `g|z|p+w`. Use z when `F≤a`, g otherwise. Both choices beat the h rank and retain rank ≥2.

For χ(F)=− we have `F≥q`. If `F>g`, pay to `w=hF` from h, and pivot a at w since `z|p+w`, giving a record. If `q<F≤g`, then `hF<ag=z`: **borrow at pivot 1 instead of h**. Its defect is hF, so payment to the same w still works. The new pivot a now only needs to beat the record at Y; it does since `aw> aY`. This is the point of bounding consecutive loans rather than requiring the new rank to beat every available intermediate pivot.

For the rank comparisons, each rank at `(y,b)` lies in `(p/(by),p/(by)+2]`. We have `p≥16a²Y²`. In passing from product aY to ahg, or aY to ahF with F>q, or ahg to ahF with F>g, the drop in main terms is at least `p/(ahY²)≥16a/h` by comparing successive integers. In the positive F branch the product grows by F or F/a respectively, giving a gap at least `p/(ahg(a+1))>2`; all final products are at most `a²Y²`. All paid states are below p as well.

**Exact exceptional equation.** Only F=q survives this test. Then `z|p+Y` since `z|p+hF`; conversely `z|p+Y` gives F=q by `Y|p+z`, `(Y,z)=1` and `q<z`. Thus

    p = τYz−Y−z,   χ(Y)=χ(z)=−1,   C=(p+Y)/z=τY−1,   D=(p+z)/Y=τz−1.

This is not a winning word: it has equal signs. In particular 4 divides none of its five slots. For the principal row at **both** q=97 plants and at the q=1117 pattern, one can reject this exception even before looking at p beyond the first packet: g is respectively 389 or 53617 and `(−Y/g)=+1` in both cases, contradicting `χ(g)=−1` by reciprocity if `g|p+Y`. The test applies with ample budget there.

## 10. Simultaneous stalls force prime powers and a small orbit (elementary)

**Local obstruction.** Use §9 and also test the following alternative pivot when a neutral return occurs. If D is even, then at z use 2h: its defect is `(q+z)/2` since z is odd. This exceeds g (a≥R>h≥2). Thus a negative payment repairs with a, beating the 2h rank; a positive payment uses z or g as in §9. The 2h row beats the record at Y. The comparisons still have room with the factor 2: the costs `2h z`, `2h a F` and `2h g F` for `F<z` are ≤`2a²Y²`; use g instead of z for the positive case when `F>a` as before. Hence a stall including this test requires **D odd**.

More generally if `a q≤A`, allow also testing the pivots below. A stall requires **no divisor `1<d<min(q,ah)` of D**. Indeed d is positive-character; at z the pivot hd has defect `F=(q+m z)/d` for some `1≤m<d` since `D≡−1 mod z`, `d∤q`. If `F>g`, then `F−g>g/d` (use `ma≠d` and `g>q`). Otherwise `d>a` and one may use pivot d instead: its defect `hF<z` satisfies `hF−g>g/d` since `d<ah`. Both indicated pivots beat the Y row, since in the latter case `d>h`. For a negative payment the next rank with a is ≤`⌈d t/(d+1)⌉` and for a positive one use z or g as before. There is ample room: `p≥16a²q²Y²`, the pivot rank t exceeds `p/(qh z)>16 a q`, and final products are at most `a²q²Y²`. So all the transfers are strict with rank ≥2.

Assume `2R≤A`, let `g=1+qk` be the principal (a=R) defect and suppose it is a negative prime. It is enough to consider that case if testing the primitive losses of §1A. Suppose *every* available positive-character pivot `R≤a≤A` at Y stalls in the preceding tests. In particular with `z=Rg`, Y and z are one each 1 and 2 mod 4:

* No 4-slot is possible. If Y and z were odd then D would be even. If Y is even, `Y≡2` and D odd implies `z≡1`. If z is even but `Y≡3`, C is even. Now `2R|p+Y`, and at that pivot the defect is `(g+Y)/2` and the new paid state `R(g+Y)` is divisible by 4, impossible for a stall. This proves the assertion. In particular C is also odd.
* At **any** stalled `a=R g^{2j}` (when available; see amplification below) its defect v satisfies `v≡g mod 4`. For Y even, use D odd at that row as above. For Y odd, `a≡2 (4)` so v is odd. For a neutral word with Y≡1 and `a v=2w`, `FOREST_DEEP_ASTRA.md` (2.2) gives `1=(2/Y)(−1)^((w−1)/2)`. Thus w has fixed residue mod 4; `a/2≡R/2 (4)` proves the claim.

**Amplification.** Put `U=(p+Y)/R`. Suppose another negative-character `X≡g mod Y`, `(X,g)=1`, divides U. This is not arbitrary supplementary data: if `1<d<q` divides the principal C and `Rd≤A`, take the pivot `Rd`. Its stalled defect `s=−(p+Y)/(Rd) mod Y` gives `X=ds=g+mY`, `0≤m<d`, `X|U`. Since d cannot divide the prime g we have m>0; `m<q<g` gives coprimality. Also χ(X)=−1.

Write `v=g⁻¹ mod Y` in `[1,Y)`, `K₀=g v`. For each n≥1 with

    R X g K₀^(n−1) ≤ A,

we must have `χ(v)=−1` and **`X K₀^n | U`**. Indeed suppose `X K₀^i|U`. Pivot `a=R K₀^i` has defect g; it is positive-character (trivially at i=0). Its stall forces `g | U/K₀^i`. By coprimality we can now pivot at `a g X`, still positive-character, with defect v, since `g X≡g² (mod Y)`. This stall forces χ(v)=−1 and `a g X v|p+Y`, exactly the induction. In particular the two pivots cannot both be explained away by single copies of their negative primes. The multiplier can be a square if v=g.

**Small primes along the amplified siblings.** This growth also constrains the *other* cofactor, before reaching any full orbit. Suppose the budget reaches n as above, and take X from the Rd pivot for the second family. For `α=z` or `α=R X` we have negative states `α K₀^i` for the neutral equations at `0≤i≤n` (for `R X` at i=0 use the second pivot Rd above). Indeed `R K₀^i` has defect g, and `R g X K₀^(i−1)` has defect v for i≥1. For the `z` family at i=n the pivot is within budget because `v≤X`: when X comes from d as above, `X=g+mY>Y`; in general X is a different representative from g. At each index where that pivot is ≤`A/q`, the quotient `(p+α K₀^i)/Y` has no prime divisor ℓ below `min(q,Rh)`.

* For such ℓ dividing h, if the budget with this extra q factor covers the first ℓ indices of the z family then **`ℓY | K₀−1`**. Indeed writing `K₀=1+Y H`, those quotients are `D+i z H mod ℓ`; otherwise they run over all residues since `(z,Y)=1`. In particular covering that many indices for all primes dividing h forces `Y rad(h) | K₀−1`.
* For such ℓ not dividing `Y K₀ z`, as soon as the z family with the extra q budget covers `ord_ℓ(K₀)` indices, the actual residue p avoids `−z⟨K₀⟩ mod ℓ`. The same test applies to `−R X⟨K₀⟩` when the Rd pivot is present and the analogous size and unit tests hold. Thus even a *single* primitive-root prime in this range rules out simultaneous stalling. This uses p fixed: the cosets are forbidden by divisibility at specific repaired states, not by an equidistribution heuristic.

**Orbit restriction.** Let `e=ord_Y(g)=ord_h(g)>1`. If the budget reaches n=e−1 then e must be even. Otherwise `R v^(e−1)` is an available positive-character pivot with defect 1 (`v^(e−1)≡g mod Y`), an actual word. For e even all `R g^{2j}`, `0≤j<e/2`, are available. Their defects run over the least positive representatives of the odd powers of g modulo Y. Hence these representatives all equal `1+q k_j` with `0<k_j<h` and every `k_j≡k mod 4` by the neutral parity condition.

In particular, without any primality assumption on h,

    e ≤ 2√(2h)   for h odd,       e ≤ 6√(h/2)   for h even.

Proof: set `m=h` or `h/2`, respectively; m is odd since `4∤Y`. Odd powers reduced modulo m form a coset of the subgroup generated by g² in the units, of cardinality `e/2` (reduction mod m is faithful on units mod h). Any unit-frequency exponential sum on this coset has magnitude ≤√m: multiplication by the subgroup gives `e/2` distinct frequencies with identical sum, while Parseval over all frequencies gives squared mass `m e/2`. After the invertible affine map `x↦(x−1−q r)/(4q) mod m`, `r=k mod 4`, the coset lies at integers `(k_j−r)/4` in an interval of length `<h/4`. For odd h rotate the phases of the first harmonic to center this arc: every real part exceeds `1/√2`. For even h the centered phases satisfy `|θ|<π/2`; use `cos θ−(1/2)cos(2θ)≥1/2` there. Both frequencies are units, giving the two inequalities.

**Self-attack (CERTIFIED, exact Lucas checks and rank/face engine, one lane).** At `p=1756045059051925849`, `(q,R,h,g)=(29,10,9,59)` and `d=19`, both base pivots R and Rd are genuinely neutral. But `X=2147`; at `a=R X g=1266730≤A=1269308` the inverse defect is 146, positive-character, and 4 divides the new state (neutrality impossible). At `p=20782308727712123273926729`, `(q,R,h,g)=(29,14,5,59)`, `d=23`, `X=1219`, and `e=2`, the inverse is g itself. The base pivots and both rounds of amplification really are neutral; `X·59⁴|U`. This is not a full stall: principal D has no factor below q but the Rd sibling has a factor 3 in its D. After paying at Rd, use `(y,a)=(17066,3)` with positive defect 5737 to get a terminal **window** at 17211. Thus varying a second neutral return to allow repeated powers can leave the other cofactor open. Even ignoring that factor 3, `(K₀−1)/Y=24` is not divisible by 5: this same initial configuration cannot stay stalled at all sufficiently large p, even though its order is only two. Replay `ulimit -v 2500000; timeout 30 uv run --offline --no-project --with sympy python -B scripts/z87_siblings_neutral.py`.

**Scope.** These are necessary conditions for no word and no *specified continued descent*, not for ES failure. The rank budget can run out before seeing a full orbit. More seriously, even a successful non-neutral transfer does not entail an eventual face. This test does not use unrestricted one-way connectivity or a distribution assumption on p.
