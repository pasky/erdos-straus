## §0
Result: Primitive Test R fails at p=876481; all finite recurrent layers divide a universal conductor from one-negative solutions, but even their union at 3361 supports no positive crossing; each sum permits at most one triple per type; the Type II gap gives a combined-height test; mixed Pell roots with negative sign occur at 3361 even over a nonpaying slot, and forcing the full mixed-root cut by nearest-unit height requires c≤27 (§17). Label: PROVED (elementary, §§6–7 also divisor bound and §7 cited inputs; §§11–15 elementary, reciprocity and Pell theory; §§16–17 also continued fractions, Dirichlet for progressions); CERTIFIED (§5, §8 dual split, §9, §14 exclusion, §16 mixed lifts); EVIDENCE (other finite tests)
Scope: Prime p≡1 (24). Structural consequences and obstructions to the stated sufficient tests, no proof or disproof of ordinary ES.
Review: cross-model (Opus `data/z92/xreview/REVIEW_ADVERSE_OPUS.md` on 404eaf7e6 §§1–4, `data/z92/xreview/REVIEW_ADVERSE_R1B_OPUS.md` on 596e4ed3a through §8, `data/z92/xreview/REVIEW_ADVERSE_R1C_OPUS.md` on bab7d9f76 §§9–10, `data/z92/xreview/REVIEW_ADVERSE_R2_OPUS.md` on d88bfba81 §§11–12, `data/z92/xreview/REVIEW_ADVERSE_R2B_OPUS.md` on bf8cedb21 §§13–14; rescopes applied; `data/z92/xreview/REVIEW_ADVERSE_R2C_OPUS.md` on 4bd419316 §§15–17.)
Triage: NULL
STATUS delta: none

## 1. What a disproof would have to separate

Keep p prime, 1 mod 24. Use the group of rationals modulo 4ℤ and the positive step set

    A = {p/d : d≥1} = {p/d : p∤d} ∪ {1/d : d≥1}.

An element is a class, not its positive representative. An equation a+b+c=0 with a,b,c∈A gives 4m=p/d₁+p/d₂+p/d₃ with m≥1, hence an ordinary ES solution with denominators m dᵢ. Conversely use m=1. There are no loops or opposite pairs: scaling an opposite pair would give a two-term decomposition of 4/p, impossible by `(4x−p)(4y−p)=p²` (both factors positive since each reciprocal is below 4/p, but 3 mod 4). This uses both types at once. Failure is a global orientation constraint on **all** translates of these steps. In particular take the link with vertices A and −A and directed edges u→v iff v−u∈A. Failure forbids every step from A to −A. The reverse steps are *not* forbidden. The restriction to the link is essential: 1→2→3=−1 would work in the ambient graph.

## 2. A strongly linked block

Write J=(p−1)/3, D=(p−1)J. Even before assuming a solution, one strong component contains

    B={1/j:1≤j≤J} ∪ {p/i:1≤i≤D}.

Indeed 1→1/J is legal since `1+p/J=4+1/J`. For either h=1 or h=p the move `h/(i+1)→h/i` costs the single step `h/(i(i+1))`. Finally `1/J→p/D` costs `1/D`, and `p/1=1` in the group. Negation reverses all arrows so −B also lies in one strong component. Also −1→−1/2→1/2→1 is legal.

**Amplification.** If ES holds then these two components coincide. In fact order a solution x≤y≤z. We have `p/4<x≤3p/4` and

    y ≤ 2px/(4x−p) ≤ p(p+3)/6 ≤ D,

because `4x−p≥3` and p≥73. Thus `p/x→−p/y` is a cross edge witnessed by p/z. This includes Type I even with y>p and a much larger multiple of p in the last slot. Conversely any path 1→−1 must have an A→−A edge, giving the positive solution of §1. The proof does not need to classify edges locally or orient any signed solution by fiat. Even the link induced on ±B suffices if differences are still tested in the full A. Within each family the listed elements are distinct for p-free indices by cancellation modulo 4; in particular this concerns Ω(p²) distinct classes. The argument does **not** make Ω(p²) different solutions: the same cross edge can service the entire block.

## 3. Can the two components be sustained internally?

The proof uses steps *outside* the block. Try a stronger structural disproof: perhaps a prime can act like a square on every finite piece which sustains its own steps, with no way to close up the non-square part. This suggests testing a local rigidity assertion **independently** of trying to produce such pieces. At L coprime to p, scale fractions by L. Take

    m=4L,   V={d,pd mod m : d|L, d>0}.

This is exactly A on the p-free denominator grid of divisors of L (1/d or p/d there; no assertion about representations with p dividing d). Work in ℤ/m. Call T closed here if `T⊆V, T⊆T+T` (every step can be split indefinitely within T). The largest T results by iterating `T←T∩(T+T)` starting at V: monotonicity and finiteness. Nonempty T gives a finite self-supported strongly connected piece: take any source component for edges x→x+y within T with y∈T. Each decomposition of a member has *both* summands in that component, by symmetry. A single infinite chain of subdivisions would give nothing of this kind.

**Test R (false, §5).** If `0∉V+V+V`, must every t in this largest T vanish modulo every odd prime `q|L` with `(p/q)=−1`? This asks about the **top** q-adic layer. A positive answer would rule out a closed T using the full denominator at q. The hoped-for consequence, forcing an actual crossing on that grid by producing such a T at even one L, is refuted in §5. In this direction full use of the ambient divisor grid, including steps outside the recurrent set, seems important.

**Early kill of the intrinsic version.** At p=577, L=140, q=5 the following T′ works (coordinates mod 560):

    1 2 4 5 7 10 14 17 20 28 34 35 68 85 119 170 238 340 476.

It contains 1, `(577/5)=−1`, every entry is a sum of two entries, but no three sum to zero. This is *not* an R counterexample: restoring 70 and 140 gives the largest T, with `14+70+476=560`. For comparison at p=409, L=20 (image 9), the largest T contains 1, has size ten, and all of V avoids zero triples, but `(409/5)=1`. Exact checks by `scripts/z92_adverse.py` (single engine). This is a divisibility constraint, not a local move from one existing solution to another.

**Weak absence EVIDENCE (rescoped following Opus §B).** At `L≤1200`, run a over *all* units mod 4L compatible with `1 mod 24` with at least one such negative q. Of 231181 pairs `(L,a)`, 210768 had no zero triple and of these 308 had nonempty T. No R violation, but Opus found all 308 are lifts of the single primitive core (20,9 mod 80) above. In fact among **all** residues tested by Opus including those with no negative q (same unit and 24 conditions) only five primitive bases occur for nonempty silent cores, at L=20,156,272,600,780, all squares mod 4L. Hence zero nontrivial confirmations. Replay of the original counts: `ulimit -v 900000; timeout 30 uv run --offline --no-project python -B scripts/z92_adverse.py`. This screen is for falsifying a proposed implication, not an ES census.

**Simultaneous splits.** A way to build a closed T is to generate divisors of L starting at 1, adding two available integers when the sum divides L. If p and its inverse mod 4L are each sums of two generated divisors, take the generated list and its p-multiple. Both roots 1 and p then have decompositions as well. At 577 above use `17=7+10`, `33=5+28`, `17·33=561`. This was the reason to attack R first on these simultaneous splits, then ask for supply. No assertion that this is typical. Enlarging L so that its divisors generate well does **not** preserve either residue identity.

## 4. Screens and gap (checkpoint)

| Screen | Outcome |
|---|---|
| F1 odd squares | No negative q on unit grids. The full A at an odd square tests ordinary ES there, not the vanishing typed counts (T1). |
| F2 numerator 8 | The directed link would be modulo 8, not 4. Even at 241 the move using `1+p/J=4+1/J` fails. No C-even positivity. The R₈ controls in `data/z58/screens` do not test the mechanism. |
| F3 composites | Primality in the opposite-pair exclusion. No inference on the 285 composites in `data/z58/screens` or on strict Type II at 4545. |
| F4 line zeros | All witnesses are eligible; no restriction to (★) or 𝔊*. The old parameter checks were tautological, not validation. Both examples of §3 are (★) zeros. |

B1–6: p fixed; no finite congruence menu, positivity reflection, denominator relaxation, count estimate or averaging over primes. The tie remains: e.g. the difference `−p/y−p/x` being a step requires the *exact* reciprocal class `p/z` modulo 4. A high-multiplicity reachability statistic has a fixed-p dichotomy, but a separation argument must show that **every** path between the components is blocked. Positive-density or spectral estimates blind to one edge cannot force a crossing.

## 5. R1b: primitive simultaneous-split counterexample

**CERTIFIED** (author Python and C++ search, independent Opus divisor/sumset engine, R1b review). Take p=876481 (361 mod 840), L=43758, m=4L. Then p mod m is 1321=34+1287 and its inverse is 265=78+187, with all four summands generated divisors as in §3. The least nonresidue q=13 divides L. **All 88 elements of V** split, including 1; V+V has size 3399 and misses −V. In particular the obstruction survives at the primitive level, with the entire divisor grid. Even taking p literally one of the summations and requiring product m+1 does not repair R: use p=2473 (1 mod 24, not in 𝔐), L=3813984, q=19 (not least), `2473=136+2337, 6169=697+5472`. Here all 284 elements split and the 35070 sums again miss −V. These statements are small exact checks by `scripts/z92_adverse.py` (same command as §3, trial primality, generation by addition, direct pair sums). The C++ discovery scan used the equivalent condition on `m−pd mod m` or `m−d/p mod m` being a sum of divisors, since three ordinary divisors cannot total m. To recover the examples use `mkdir -p data/z92/adverse; ulimit -v 900000; timeout 30 g++ -std=c++17 -Wall -O3 scripts/z92_adverse_splits.cpp -o data/z92/adverse/splits` and run the binary under `timeout 30` with arguments `50000` then `4000000 exact` (second mode restricts product and asks for a prime representative 1 mod 24). No completeness claim. Neither prime obstructs ordinary ES: respective triples `(219121,66801875896,1536443145608)` and `(620,229989,4599780)`.

## 6. Which layers actually recur? A fixed-prime restriction

For a finite set T of classes in A define its conductor C as the lcm of the reduced denominators. When T is given by integer labels mod 4L, this is `L/gcd(L,labels)`; if p∤L the gcd with 4L gives the same answer for nonempty T. Dividing the labels and L by this common gcd identifies the subgrid of multiples with the grid at C. This explains the lifts in §3 (Opus §B). For general L allow **all** A on the grid, even if p|L.

**Prime-specific recurrent bound (PROVED).** Let U be the lcm of the reduced denominators of `p/z` over all solutions

    4/p=1/x+1/y−1/z,   x,y,z>0.

Every finite T⊆A with T⊆T+T has C|U. In particular **p∤C**, including for a putative core at a ramified level. One has `log U ≤ p^{3/5+o(1)}`. This is independent of the ambient L and uses actual whole denominators, not an order condition.

For each t fix a positive real lift `w(t)=p/d(t)` in A's defining list. For a prime power Q exactly dividing C, take a vertex of minimum w among those whose reduced denominator is divisible by Q. In a split t=u+v at least one summand has denominator divisible by Q, hence weight ≥w(t). Thus `w(u)+w(v)−w(t)=4m` with **m≥1**. The resulting signed solution has `z=m d(t)`, so the reduced denominator of `p/z` is a multiple of Q. This is where the *whole finite* assumption enters: the dyadic splits on A itself escape to zero. The p-adic assertion follows from the signed valuation lemma (`SIGNED_REFACTOR.md` §2, proof at lines 67–78): every p-divisible denominator in such a triple has valuation one. The same minimum argument over **all** t shows that every chosen lift weighs at least p divided by the largest z from these triples. No direction from a signed solution to an ordinary one is used.

**Size proof.** Adapt the Elsholtz–Tao Prop. 1.7 determining products (`POINTWISE_MN3.md` Lemma 5.2 for I; `notes/z84/GEOM_LATTICE.md` §2 for the unsigned normalization). Details for signs follow. By the valuation lemma the two possible shapes, with positive parameters and signs σ,τ, are

    I:  x=ebd, σ edt, τ p ebt,    (b,t)=1,   4ebdt=p(t+σ b)+τ d,
    II: x=ebd, σ p ebf, τ p edf,  (b,d)=1,   4ebdf=pf+σ d+τ b.

Here x denotes a positive p-free slot, not necessarily the first denominator of the preceding display. In I take the smaller positive p-free slot when both are positive. Write their magnitudes gb,gt with (b,t)=1. Then bt divides the remaining magnitude after dividing out p, say ebt, and `g(4ebt−τ)=pe(t+σ b)` gives e|g, hence g=ed. In II the p-free slot must be positive as the others contribute at most 2/p; writing p-divisible magnitudes pgb,pgd with (b,d)=1 gives bd|x and x/(bd)|g, so g=ef. In either case x≤p (in I, if the other p-free denominator is negative then x<p/3). Put k=4x−p≠0.

In I, `H=(4ebt−τ)/p=(t+σ b)/d` is integral and positive. Then `kt=σ pb+τ d, Hk=4σ eb²+τ` and

    |Hk| (ed)² (bd) ≤ 5x³.

Each of H,k,ed,bd determines the triple up to `p^{o(1)}` choices by the ordinary divisor bound. H fixes ebt, k fixes x, and t+σ b=dH or kt=σ pb+τ d recovers the missing variable. At fixed ed, `k | σ p²+4τ ed²` by multiplying kt by 4ed; at fixed bd, `k | σ pb+τ d`. Neither integer is zero (parity or p∤d). Thus at most `p^{3/5+o(1)}` triples.

In II order b≤d. Then `kf=σ d+τ b`, so

    k² (ef)(eb)(bf) ≤ 4x².

Here k fixes x; ef fixes the product `(4efb−σ)(4efd−τ)=4ef²p+στ`; bf fixes the right side of `(4efb−σ)d=pf+τ b`; and eb gives `k|σ p+4τ eb²`. Nonvanishing follows from p∤b or parity. This gives `p^{2/5+o(1)}` triples. In both shapes all coordinates are polynomially bounded from x≤p and the displayed equations; hence the claimed log bound for U follows by summing log denominators.

## 7. Actual crossing height, not formal level

**PROVED (rel. `notes/z84/GEOM_LATTICE.md` Thm 3(b), reciprocity; sharpness examples also Dirichlet).** Write q for the least quadratic nonresidue at p. The conductor of the three steps in *any* crossing divides the conductor C of the resulting ordinary solution, defined by `C=lcm(x,y,z)/p` on its three denominators. Indeed scaling by the positive m of §1 can only increase the reduced denominators by integer factors, and the p-adic assertion follows as in §6. For the actual solution take x to be its smallest denominator; then

    (p+3)/4 ≤ x ≤ C,
    Type I:   C ≤ (p+1)(p+3)²/(48q),
    Type II:  C ≤ (p+q)(p+q+4)/(16q).

In particular arbitrarily high L is allowed for the *ambient* test but cannot supply arbitrarily high primitive crossings. More precisely an L containing a crossing contains it on a subgrid dividing L within these upper bounds. The lower bound here is for C of an actual solution, not for unscaled labels.

Use the §6 parameters with both signs +, `k=4x−p`, so `3≤k≤2p`. Type I: `C=ebtd` from coprimality, `kt=pb+d`, and `e≥q` by the cited sign theorem. Thus

    C=px²/(ked)+xd/k ≤ (p+1)x²/(kq).

The maximum of `(p+k)²/k` on that interval is at k=3 (convex, compare endpoints for p≥73). Type II: `C=ebdf=xf` since `kf=b+d` implies `(bd,f)=1`. We have `k≤x/e+1≤x+1`, so `k≤(p+4)/3<p`. Also `χ_p(ek)=−1`: indeed `χ_p(k)=χ_p(x)`, and `χ_p(bd)=(bd/k)=−1` by `b≡−d mod k`. For the transfer use `p≡−k` at odd prime factors and reciprocity with k≡3 mod 4; if 2|bd then k≡−p mod 8. Therefore k≥q or e≥q. For k≥q, `C≤x(x+1)/k` decreases as an upper bound until k=p. For k<q,

    C≤x²/(qk)+x/k ≤ (p+3)²/(48q)+(p+3)/12,

smaller than the claimed bound by expansion.

Both leading constants occur already at hard primes. Use `p≡1 mod 840`, q=11. For I prescribe `p≡−3 mod 11` and take `e=11,d=1,b=(p+3)/44,t=(pb+1)/3`. Then k=3 and `C∼p³/(48·11)`. For II prescribe `p≡−15 mod 11` and take `e=b=1,d=(p+11)/4,f=(d+1)/11`. Then k=11 and the displayed II bound is exact. The two residues at 11 are nonresidues; all divisions are integral and `3t=pb+1` in I forces `(b,t)=1`. These examples are for *individual* crossings, not growth of the least successful conductor.

## 8. Failure of supply and true prime-specific reachability

**All-level dual split supply fails already at 3361 (CERTIFIED, Python and independent Opus enumeration, R1b review).** Even without the addition chains, let p mod 4L be the sum of two positive divisors of L and let its inverse be c+d with c≤d both dividing L. Each sum is automatically below 4L. Since `(c,d)=1`, `cd|L` and

    e=(pc−1)/d ∈ [1,p),   4L | p(c+d)−1 = d(p+e).

Hence `e≡3 mod 4`, `c|(p+e)/4`, `L=cdz` with `z|(p+e)/(4c)`. These loops are exhaustive, including p>4L, and in particular `L≤d(p+e)/4<p³/4`. At 3361 (a hard prime) the **only** L is 2824080, with both splits `1680+1681`. All prime factors are residues (`1681=41²` and `1680|p−1`, p≡−1 mod 41). This instance belongs to the universal choice `L=(p²−1)/4`, `p=(p−1)/2+(p+1)/2`, for which the negative primes of L can only come from primes 3 mod 4 dividing p+1. Such a factor would itself give (★) by the u=1 test, so this universal choice cannot force a new case.

**Largest finite recurrent set (PROVED).** At a fixed p there is a *single largest* finite T⊆A satisfying `T⊆T+T`. By §6 all such T lie on the finite U grid. One can compute it without factoring U. Start with

    W = { p r/z mod 4 : 4/p=1/x+1/y−1/z,   r|gcd(x,y,z) }.

Close W under sums that are in A. Then peel by the §3 deletion test to stability. For the proof, choose lifts w as in §6 and order any candidate T by increasing w. For each `t=u+v` in T, either `w(t)≥w(u)+w(v)` so the two earlier atoms generate it, or the positive wrap m of §6 places t in W via `r=m`. Thus all of T is generated, and peeling retains it. Throughout, generated atoms belong to the U grid by addition, so no infinitary saturation assumption is needed. Equivalently, on scaling by U the only permitted nonzero residues w are those where w or `w/p mod 4U` divides U. This is a fixed-p method; the bound on U does not make saturation cheap.

**Pressure tests.** At p=73 there are 46 one-negative triples (order the positives), W generates 261 atoms, and the largest core has 89 atoms with conductor 6580080 and contains a crossing. But at p=3361 neither direction of a same-grid equivalence can be assumed. All 15 unordered ordinary triples have **empty** recurrent set on their own grid C. Two of them cannot even belong to the largest finite recurrent set together with all their steps: `(841,942210,91836266490)` and `(884,16978,1940143972)` have `C/gcd(C,U)=19,653` respectively (488 one-negative triples). The other direction, a primitive recurrent core implying a crossing on its own grid, already fails in §5. No claim about the full saturated core at 3361. Exploratory larger saturations exceeded the 1500-atom working cap; that is not emptiness.

Replay: `ulimit -v 900000; timeout 30 uv run --offline --no-project python -B scripts/z92_adverse_fixed.py`. Single-engine EVIDENCE. To enumerate `4/p=1/x+1/y±1/z`, take x the least positive denominator, hence x≤3p/4 or p/2 respectively. Put `k=4x−p, M=px`. The factors `ky−M` and `±kz−M` multiply to M² and the first is `±My/z`. Enumerate divisors, check integrality and order; this is also a direct check that no signed denominator was moved to a positive slot by reflection.

**Gap and next attack.** U is an upper envelope from signed solutions, not a way to turn them positive. The generation procedure still needs the actual sums, with the tied divisor test inside the grid. A prospective global proof must force a crossing at the supplied p, not just at a prescribed solution, on some closed set, or from the abstract size of the block. Does the largest finite recurrent set itself always contain a crossing? No (§9).

## 9. R1c: all signed roots still miss every crossing

**Counterexample to the largest-recurrent-set criterion (CERTIFIED: author C++, author Python, independent Opus label closure and class map, completeness checked in R1c review §A).** At p=3361 the universal finite recurrent set consists of **208 distinct classes**, with primitive conductor `C=2824080=(p²−1)/4`. The **entire** C-grid is the core: ordinary divisors D of C with pD modulo 4C, union of size `2τ(C)−τ(840)=208` (overlap occurs exactly at equal reduced denominators d with `4d|p−1`). Since `C=1680·41²` and `p≡1 mod 1680`, `p≡−1 mod 41²`, p is a unit square modulo 4C (at 2 use p≡1 mod 8; −1 is a square at 41). Thus T1 on the grid excludes every crossing (Dirichlet prime-square lift and `GEOM_LATTICE` Thms 1,3 as proved in R1c review §B); the direct sumset check suffices independently. This is the actual **maximum over all finite cores**, not a cutoff or one selected input closure. It rules out a universal argument requiring even one crossing whose three atoms can be split indefinitely in a finite pool. Not an obstruction to ES: §8 gives the 15 ordinary solutions at this very p.

**First replay.** Under `ulimit -v 900000` use `mkdir -p data/z92/adverse; timeout 30 g++ -std=c++17 -Wall -O3 scripts/z92_adverse_recur.cpp -o data/z92/adverse/recur` and `timeout 30 data/z92/adverse/recur 3361 2`. The positive pair enumeration of §8 extends to all three sign patterns: take x the least positive denominator, 1≤x≤3p/4; enumerate both signs of divisors of `(px)²` as `ky−px` with k=4x−p. The complementary divisor gives `kz−px`. Retain exact nonzero integers with the stated order (when only x is positive, order the other two by absolute value). There are 488 one-negative and 420 two-negative triples. For every common divisor r, dividing the absolute denominators by r gives a relation mod 4, respectively `p/(|z|/r)=p/(x/r)+p/(y/r)` or `p/(x/r)=p/(|y|/r)+p/(|z|/r)`. Conversely these exhaust every nonzero wrap by scaling (§6, using the other sign if needed). The same scaling with all signs positive exhausts all crossings, including nonprimitive ones.

Use denominator labels d literally, permitting more than one representative for a class. Start with the target denominators of both lists of nonzero wraps. Generate further labels by exact harmonic addition `d=ab/(a+b)` when integral. Every representative of any class in a finite recurrent set is generated: in a split, either we have a nonzero wrap, or a zero wrap with both child denominators strictly larger. The latter recursion terminates since each class has finitely many representatives (`p/d` positive and bounded by p; a fixed class admits only finitely many such values). Thus taking the maximal recurrent subset by peeling the unsupported targets of this finite list is exact. The implementation uses support counters with deletion propagation; output classes of the remaining labels are genuinely recurrent. At 3361: 1818 initial labels, 10706 generated, 54034 relations, 240 retained labels before identifying equivalent representatives. Of 38 positive presentations from the 15 triples and all common divisors, seven are generated, **zero** retained.

**Second replay.** `ulimit -v 900000; timeout 90 uv run --offline --no-project python -B scripts/z92_adverse_circle.py` (about 22 s). This uses the Python one-negative roots of §8 only, computes all direct rational pair sums **modulo 4** without listing two-negative solutions or separating their edges, and uses synchronous rather than counter peeling. For a reduced sum w/r modulo 4, test `w≡1,p mod 4r` since r is prime to p. A wrapped representative `p/r` for a sum below 4 has r<p/4, hence value ≥1/r>4/p, used to skip an expensive gcd on some small sums. The code prefers `1/r` over `p/r` at coincidences. Counts: 1529 roots, 10655 classes generated, 52240 successful unordered sums with repetition, 38 deletion rounds, 208 classes retained; direct disjointness of their sumset and their negative. As throughout, neither the finite census nor the signed controls supply an all-p solution.

## 10. Off the graph: a common arithmetic separator of all signed and positive possibilities

I tried instead to force or obstruct **all** triples through a single integer R, the actual signed sum of the three denominators. In contrast with the rank question on one cubic (`ES_CONNECTIONS_TODO.md` Z1712), this uses the entire range of sums and a small preimage theorem. No external novelty claim.

**Two-radix theorem (PROVED, elementary relative to the signed valuation lemma).** Given R there is at most **one unordered triple of each type**, signed and positive combined. Two elementary integer decoders cover *all* possibilities. Write χ only for the sign test of Bright–Loughran in `SIGNED_REFACTOR.md` §2 if an independent check is desired; this proof uses no sign-character approximation.

* Type II: write the denominators `x,pY,pZ` with x p-free. Then `2≤p/x=4−1/Y−1/Z≤6`, so x is the unique possible integer in `[p/6,p/2]` congruent to R modulo p. Put `k=4x−p`, `J=(R−x)/p`. The other two labels Y,Z have sum J and product `Jx/k`, so `k|J`. Conversely if `J≠0, k|J` and `J²−4Jx/k` is a nonnegative square, the integer roots give a solution. It is positive iff `k,J>0`.
* Type I: write the denominators `X,Y,pZ` with X,Y p-free. Here `4Z−1=pH` with `H≡3 mod 4` by clearing denominators. In the variable `S=4R−p`, H is the **unique nearest integer 3 mod 4 to S/p²** for a feasible triple. Indeed `S=p²H+4(X+Y)`. In the signed normalization §6 (also valid with three positive terms), take X=x the smaller positive p-free slot if both are positive. Then `x≤2p/3`: when both positive and Z positive use `4/p≤2/x+1/p`; when both positive and Z negative use `4/p<2/x`; if Y negative use `4/p<1/x+1/p`. From `|kt|≤pb+d` we get `|Y|≤(p+x)x/|4x−p|`. For `x<p/4` this is ≤`5p²/16`; for `x>p/4` it is ≤`10p²/27` as `4x−p≥3`. Thus `|X+Y|<p²/2`. This proves nearestness, excluding a tie. Now `Z=(pH+1)/4`, `u=R−pZ`. The remaining X,Y have sum u and product `uZ/H`, so `H|u`. Conversely if `u≠0, H|u` and `u²−4uZ/H` is a nonnegative square the roots give a solution (check p∤XY when requesting this type). It is positive iff `H,u>0`.

The converses follow by substitution and square parity; e.g. in I, `(1/X+1/Y)=H/Z`, and in II, `(1/Y+1/Z)=k/x`. The fixed-R assertion is not a uniqueness theorem across types. All bounds hold at the prescribed prime.

**Early kill of an overlap conjecture (EVIDENCE).** For Type II write `r=R mod p` in `[0,p)` and require `p/4<r≤p/2, R>r`; for I require `H>0,u>0` with H chosen as above. Requiring both tests even if only one type decodes is too strong on all primes 1 mod 24. At 577 (not in 𝔐) none of the 18 positive triples passes both, among 264 signed-or-positive triples. At 3361 exactly three of the 15 pass both, among 923. Replay `ulimit -v 900000; timeout 12 uv run --offline --no-project python -B scripts/z92_adverse_sums.py` enumerates via §9 and checks each decoder and injectivity separately. This does not refute an eventual or 𝔐-only overlap hypothesis. No finite menu of R is used.

**Proposed arithmetic attack, still missing a forcing step.** Define `u` and H for any R by the nearest rule when untied. In the overlap region where x also exists, the *same* S must pay `k | S` for II or `H | S` for I. These are exactly the respective divisibility tests since p∤k, H odd. In fact `u=x+p(J−Z)` and `H | x+p(J−Z)` tests I in the natural II coordinates. The two positive sectors `J,k>0` (x in its range) and `H,u>0` are known **before** testing either square. In their intersection, every integral point even with signs allowed is necessarily positive, so any disproof needs a hole on that entire intersection, plus the single-type fringes. Conversely ordinary signed supplies cannot be taken as inputs there: they lie outside by the theorem. A possible proof would have to force integrality with R free, e.g. by using the common factorization `(4X−p)(4Y−p)(4W−p)=p² S` with `X+Y+W=R` (by expansion, equivalent for nonzero denominators), rather than moving any individual signed point. The three gaps thus have the same sum and product as `−p,−p,S`; this baseline has zero denominators and is never admissible. I have no such integral-point theorem. B2 survives as the tied square conditions, and no pointwise lower bound follows from the sign separation. No claim that these arithmetic sectors supply a step failing at squares or a numerator-8 proof; the p-adic normalization and modulus 4 are hypotheses.

## 11. R2a. A sharp square-product window for integer multigrades

Let c,a,b all be positive 3 mod 4. Use only **positive** competing gaps U,V,W; the equal sum and equal product with `−p,−p,S` require `S=U+V+W+2p` and `UVW=p²S`. Since p is prime, one gap contains p² or two contain p. Set

    case    (U,V,W)       M²                                  M₀
    I       (p²c,a,b)     (ca−1)(cb−1)                       pc+1
    II      (pc,pa,b)     (ca−1)(cb−p)/p                     c+1.

In II require `p|ca−1` (automatic for an actual Type II triple: reducing `cab−b=p(a+c+2)` mod p uses p∤b). Require M² to be a **positive integer square** (positive root M). Then 4|M. Write `Δ=UVW/p²−S`. In I `M²−M₀²=cΔ`; in II `M²−M₀²=cΔ/p`. Equality therefore gives an ordinary integral solution, with denominators `(p+gap)/4`, and every solution occurs in a row. These are square-product conditions on *unrestricted* integer triples before imposing the target equality, not hypotheses that already require the sum or product to match.

**Threshold (PROVED).** It suffices that `|M−M₀| < √(8c+1)−1`. Indeed c divides `δ(δ+2)` for `δ=M−M₀`, as `M₀≡1 mod c`. Also 4|δ. Unless δ=0, `δ(δ+2)` is positive divisible by 8c. The signed inequality is `−1−√(8c+1) < δ < −1+√(8c+1)`. It cannot be relaxed even by admitting the upper endpoint in this test of an individual row.

**Sharpness simultaneously (PROVED rel. Dirichlet).** Choose positive t congruent to 5 mod 8, 2 mod 3, 1 mod 5 and 7, and 0 mod 11. Put `c=t(2t+1)`, `ρ=4t+1`, `E=3c−1`. Then `ρ²=8c+1`, `c≡7 mod 8`, `E≡4 mod 8`. Choose primes

    p≡1 mod 840,   p≡−ρ mod c,   pc≡−ρ mod E.

Indeed c is prime to 840, gcd(E,840)=4, gcd(E,c)=1. Any prime common to ρ,E divides 11 (use `8E=3ρ²−11`), excluded by t. The condition mod 4 on p is 1. Thus there are infinitely many arbitrarily large hard p for each such t. In I take `v=(pc+ρ)/E, a=3, b=(1+Ev²)/c`, integral since `v≡−ρ mod c`. Both a,b are 3 mod 4, M=pc+ρ. In II put `M=c+ρ, a=(1+pM)/c, b=(p+M)/c`, integral since `M≡ρ mod c`, and again a,b are 3 mod 4. In both, `δ=4t=√(8c+1)−1`. This constructs two genuine nonzero spills at arbitrary scales; it does not block other choices at those primes.

## 12. All three pair products: an automatic equality theorem

**PROVED, elementary.** Take case II of §11 with p∤b, and require the three positive integers

    D=(ca−1)/p,  E=cb−p,  F=ab−p

to have the same squarefree part; equivalently their pair products are all squares. This asks for a twisted Diophantine triple of integers, with no sum equality imposed. Then

    Δ=0   or   |Δ| > 3p²/2.

In particular **any such triple with abc≤p² works**, giving `4/p=4/[p(c+1)]+4/[p(a+1)]+4/(p+b)` with all three denominators after reducing by 4 integral. There is no rational clearing step. Every ordinary Type II solution supplies such a triple without the size restriction: use gaps `pc,pa,b`, `p∤b`. The first pair product DE is `(c+1)²` by §11, and similarly DF=`(a+1)²`; positivity follows from D>0.

*Proof.* Write `2h=Db−a−c`, so `Δ=2p(h−1)`. Since D is divisible by 4, h is odd. The three squares are

    DE=(c+h)²−(h²−1),  DF=(a+h)²−(h²−1),
    EF=(b+ph)²−p²(h²−1).

The case h=−1 is impossible: 4 divides √DE but not c−1. For |h|>1 put `K=h²−1`. We have c+h>0, since for h negative the alternative would give `(c+h)²<K`; similarly a+h>0. Then `c+h±√DE` are positive even factors of K. Their sum is ≤`2+K/2`; similarly for a. Thus `4b≤Db≤2+K/2`, giving `b≤(h²+3)/8`. Now `b+ph±√EF` are even factors of `p²K`, possibly negative, and cannot both be divisible by p since p∤b. One has magnitude ≥`2p²`. Therefore

    2p² < 2|b+ph| ≤ (h²+3)/4+2p|h|.

This precludes `|h|≤4p/5`, hence `|Δ|>3p²/2` at p≥73. For the stated small-volume criterion, `pa,pc<abc` by E,F>0 and `b<abc/(4p)` by D≥4. Thus `Δ=abc−p(a+c+2)−b` has magnitude below `abc+abc/(4p)+2p`. This proves the claim. In I the single square of §11 already gives either equality or `|Δ|=|δ|(M+M₀)/c>4p`; it does not give the p²-scale gap of II.

**What is missing.** One can first force `ac=1+4pe f²` by taking a factorization at a chosen positive e,f, but the other two tests then require `cb−p=4e d², ab−p=4e g²` for the *same* b. Even integer Pell solutions of `a d²−c g²=p(c−a)/(4e)` require the divisibility `c|p+4e d²` and size. An unbounded supply alone need never return to small volume. Indeed given a starting hit with ac nonsquare, write `D=4e f²,E=4e d²,F=4e g²` with e squarefree (4 divides each integer). The point `ad+g√(ac)` has norm `a p(c−a)/(4e)`. Multiply by powers of a positive Pell unit >1 congruent to 1 modulo ac in `ℤ[√(ac)]` (take a power by finiteness). This preserves the norm, integrality and `d′≡d mod c`, giving unbounded b′ with the three pair products square, but **all sufficiently large b′ miss the equality** since D is fixed. For example start at p=3361 with `(c,a,b)=(99,679,39)`; the starting solution is already known. The nonregular simultaneous examples in §11 use only **one** square in each row. Neither the small triple supply nor a global obstruction has been proved; this is a pointwise threshold theorem, not a standard-conjecture bridge.

**Early volume screen (EVIDENCE).** `ulimit -v 900000; timeout 12 uv run --offline --no-project python -B scripts/z92_adverse_multigrade.py` gives least `abc` of 710875, 250263, 2621619 at 577,1009,3361. At a Type II solution with denominators x,pY,pZ, one has `abc=S=4p(Y+Z)+4x−p`, with `0<4x−p<p` by §7. Thus `abc≤p²` is exactly `Y+Z<p/4` by integrality and p≡1 (4). This is an equivalent small-solution test, not stronger. By the theorem it suffices to enumerate actual hits to test for `abc≤p²`: with `p/4<x≤3p/4, b=4x−p`, enumerate divisors in `(by−x)(bz−x)=x²`, using the full denominators x,py,pz. Thus 577 (not hard) excludes universal small-volume supply over all primes 1 mod 24. The exact equality with small-volume triples is still subject to T1; the 3 mod 4 gap condition is not 7 mod 8. This does not claim the same minima at numeral 8 or for restricted lines like (★). No p-average or signed closure is involved.

## 13. R2b: natural Pell height, and an unconditional unequal supply

**Pressure (EVIDENCE).** No small-volume failure surfaced at the 20513 primes in 𝔐 up to 10⁷ (two engines: `scripts/z92_adverse_pressure.cpp` using the divisor enumeration of §12 and stopping at the first successful x per input; independent Opus ET-parametrisation scan, R2b review §E; no range extension sought). Replay with `mkdir -p data/z92/adverse; ulimit -v 900000; timeout 12 g++ -std=c++17 -Wall -O3 scripts/z92_adverse_pressure.cpp -o data/z92/adverse/pressure && timeout 30 data/z92/adverse/pressure`. The 577 issue concerns volume, not integrality of all the Pell candidates below.

**A short-height criterion (PROVED, elementary).** Keep a,b,c positive 3 mod 4, `3≤b<p`, `p|ac−1`, `E=cb−p>0, F=ab−p>0`. For the moment require only `EF=N²` with positive integer N; D need not be tested for square class. There is a unique **signed** n among ±N with `n≡b mod p`, since EF≡b² mod p. Put

    t=(n−b)/p,    D=(ac−1)/p,    h=(Db−a−c)/2.

Then `t≡1 mod 4`, and `t²≡1 mod 8b`. Indeed `n²=b²+2bph+p²` gives `2b(h−t)=p(t²−1)`; b is odd and t is odd. Hence either t=1, an actual Type II hit, or

    |t| ≥ √(8b+1),   N ≥ p√(8b+1)−b,   h=t+4pj,   j=(t²−1)/(8b)≥1.

The equivalence at t=1 follows from h=1 (or §12). If b is a prime power, `t≡±1 mod b`, so the least possible |t| other than 1 is **2b−1**, with t=2b−1, from the two CRT progressions modulo 4b. Here `N≥p(2b−1)+b` because the other nearest possibility has magnitude at least 2b+1 and b<p. Thus it suffices to reach below the first nonregular height; this includes *all* Type II solutions regardless of volume. For example `p=577, (x,Y,Z)=(147,14,294)` yields t=1 despite missing the volume cut. Requiring only EF square does not, by itself, unpin the tie: t=1 is exactly the missing sum equation.

**Actual supply at every p≡1 mod 24 (PROVED).** We can produce all three square products, a≠c, b<p, with no known ES solution as input. Take

    c=3,    b=(p+8)/3,    u=1+(p−1)b/4,    a=(8u²+p)/b.

Here a is integral since u≡1 mod b and b|p+8; both b and a are 3 mod 4. We have `a=4p−1+(p−1)²b/2` and

    D=(p+3)²/2=8((p+3)/4)²,   E=8,   F=8u².

The combined Pell height is `N=8u=b+p(2b−1)`. It reaches the first nonregular branch of the prime-power criterion **exactly** when b is a prime power (e.g. at 73, b=27). For composite b it does not rule out intervening nontrivial roots. This is an unconditional construction of integer twisted triples, **not** of the required height. The discriminant of the remaining Pell problem is pinned: with c,b fixed the other square `W²=DE` obeys `c N²−p b W²=E(b−pc)`. Its rational regular pair is always `N=b+p, W=c+1`, but the forced value `a=(1+p(c+1)²/E)/c` is `(1+2p)/3≡1 mod 4` here. Reducing the norm to that point misses the necessary residue. Also c=3 has positive character here whereas a true Type II gap c must be negative (`GEOM_LATTICE` Thm 3).

## 14. Admitting nonregular height: a second square forces a new triple

Here c is the label we keep along with b. Retain all §13 hypotheses, now requiring `DE=W²` too, as in §12. Let `(c/p)=−1`. **PROVED (elementary and quadratic reciprocity).** In addition to t=1 it suffices to find *any* such Pell point on a branch

    t=2kb+ε,    ε∈{−1,1},    k nonzero rational of reduced denominator r,
    c+1 ≤ |k|p,     r² E (2(c+1)+|k| E) < 2p−1.

This can allow |t| much larger than the first nonregular height. The conclusion need not use the original a: it replaces it integrally at the same b,c. This is a sufficient condition for ES(p), not just for a rational point on a Pell curve.

*Proof.* Put `A=2kp+kE+ε c+1`. Substituting t and `cb=p+E` into `W²=c²+2ch+1` gives

    W²=A²−kE(kE+2(ε c−1)).

We have `|A|≥|k|p`. The integer squares `(rW)²,(rA)²` differ by less than `|k|(2p−1)`. To apply the adjacent-square gap when |k| is large and r=1, note that **k is then an integer**, so `|k|(2p−1)≤2|rA|−1`. For r>1 write `|k|=j/r`, j≥1; then `2|rA|−1≥2jp−1>|k|(2p−1)`. Thus `kE=2(1−εc)`. Since r divides b (t odd), and `(b,E)=(b,p)=1`, k is integral. If ε=1 then k is even by `t≡1 mod 4`, impossible since 4|E but 8∤2(c−1). Hence ε=−1, k positive odd and `E=2m, mk=c+1`.

By reciprocity `(c/p)=(p/c)=(−2m/c)=−(2/c)`: every odd prime dividing m has Jacobi symbol +1 at c by `c≡−1` at that prime and `c≡3 mod 4`; when `c≡3 mod 8` the power of 2 in m is exactly two, and when `c≡7 mod 8` the supplement gives +1 anyway. So c≡7 mod 8 and 8|m. Put

    D₀=(c+1)²/E=m k²/2,       a₀=(1+pD₀)/c.

Here 4|D₀, and `p≡−E mod c` gives `c|1+pD₀`. Thus a₀ is a positive integer 3 mod 4. Since `D₀ E=(c+1)²`, §11 supplies the solution. In particular this argument uses the exact factor budget and a negative sign, not just independent local norm conditions.

**An honest conversion.** Take p=29401 (1 mod 840), c=23, b=1279, E=16, k=3, ε=−1. Then `(23/p)=−1`, t=7673, N=225595152, W=176432, D=1945515664 and a=2486961132055. These satisfy the two squares, with r=1 and price `16·96<2p−1`. The replacement is `a₀=46019`. The old a is not a solution at b,c. The new denominators are `(7670,176406,338258505)`.

This works unboundedly: take all sufficiently large primes `p≡1 mod 840, p≡7 mod 23`, with c,E,k unchanged and `b=(p+16)/23, t=6b−1, N=b+pt, W=6p+26`. Indeed 8|W, `W≡−1 mod 23`, so `D=W²/16` is a multiple of 4 and `a=(1+pD)/23` integral and 3 mod 4. The vanishing error identity gives `W²=(c+1)²+2c(h−1)` with `h=t+p(t²−1)/(2b)`, forcing `Db=a+c+2h` by expansion; thus `EF=N²`. These are genuine supplied **nonregular** integer triples on a progression (infinite by Dirichlet), with N of order p². The converted solution was already forced by the progression, not new ES coverage. This construction by itself cannot reach square-mimicking primes avoiding the progression (B1).

**The supply obstruction for this particular extension.** Every nonregular exit through this price test must satisfy `k=2(c+1)/E` odd at the *resulting* hit. Already at 3361 neither Type II solution has such a designation of c: the two possible b are 3,39, with c respectively 1159 or 33639, 99 or 679. Only `(3,1159)` has integral k, equal to 20. **CERTIFIED** at 3361 (author Python and independent Opus enumeration, R2b review §D): this excludes **all** nonregular input points on **every** branch for this particular rule, since its output is forced to have that odd k. Replay both examples with the §12 Python command (exact fractions). This does not obstruct the t=1 branch. The §13 universal supply therefore cannot be repaired merely by finding another point in this cheap range at every p. Even unbounded Pell-unit supply fails to control the real and congruence sizes simultaneously. No standard independent conjecture was identified supplying the missing height. The remaining tie includes `cb−p=E`, `p|ac−1` and the two actual square products; no claim that a small regulator or a soluble rational norm equation alone suffices.

## 15. R2c: mixed roots at the prescribed prime

**Question.** Can we produce the negative character, both integer squares, and an actual mixed root of unity from one construction without having the height-one triple first? Yes, at the blocking prime 3361, but on a different Pell orbit from the one needed. There is an exact arithmetic reason for this split. The following is for the full three-product case of §§12–14, not just EF. Fix `3≤b<p`, `c>0`, both 3 mod 4, `p∤c`, `E=bc−p>0`. We do not assume there is a positive crossing. Set `M=pbc`, `G=pc−b>0` and take integer points on

    c n²−p b W²=−EG.                                        (15)

**Budget (PROVED).** A point gives a twisted triple if `W≠0, W²≡1 mod c, 4E|W²`. In fact take `D=W²/E, a=(1+pD)/c`; this is integral 3 mod 4 since E≡−p mod c and 4|D. Equation (15) gives `n²=EF`, F=ab−p>0 (n cannot vanish since `n²≡b² mod p`). Thus §13 applies after choosing the sign n≡b mod p. Conversely all the triples satisfy these tests. The **actual** regular hit at b,c is equivalent to `4E|(c+1)²` by §§11–12. A rational conic parametrization that clears denominators without these tests would not do.

The norm-one action with `U²−M V²=1` is

    n′=U n+p b V W,    W′=c V n+U W.                         (16)

For **integral** U,V both budget tests are invariant. Indeed `W′²≡W² mod c`; also `4E|W²` implies `4E|n²` from (15), since `4|G` and `(c,4E)=1`. Thus n,W are both multiples of the least positive r with `4E|r²`, and the same holds after (16). Use the inverse for the converse. For the normalized root t with n=b+pt, (16) replaces t mod b by

    η t,  η=σ U mod b,  σ∈{1,−1},  σ U≡1 mod p.

This follows by normalizing the sign at p, then reducing n′ mod b. All integral norm-one units together give at most **two** root labels from a given label, not arbitrary signs at the prime powers of b: the group modulo ±1 is cyclic for nonsquare M by Pell theory and the multiplier has square 1. For square M integral units give only the identity action on labels. To descend to t=1 the starting root has to be in this two-element set from 1. That alone says nothing about the height or the correct orbit.

**Two elementary seeds, even allowing half-units (PROVED).** Before payment (15) always has `(n,W)=(b+σp,c+σ)` for σ=±1. Allow *all* units of norm 1 of `ℤ[(1+√M)/2]` (here M≡1 mod 4), including U=u/2,V=v/2 for odd u,v. For the plus seed the budget is met only if already paid, i.e. `4E|(c+1)²`. For the minus seed the integral units never pay. Half-integral units pay on that seed precisely when

    E≡4 mod 8,   E|(c−1)²,    u−pv≡2 mod 4.

Consequently at E>4 this last supply **cannot** support any regular crossing at the same b,c: the odd part of E would divide both `(c−1)²` and `(c+1)²`.

*Proof.* Integral units were handled above; `4E∤(c−1)²`. For a half-unit, `u²−M v²=4` implies M≡5 mod 8, hence E≡4 mod 8. Both transformed entries are integral and `W′²≡1 mod c` by (16) since 2 is a unit mod c. On the seed,

    2W′=(u+σ p v)(c+σ)+vE.

At every odd prime of E the first coefficient is a unit by `M≡p² mod E`. This gives the odd budget exactly. For σ=+ the right side is 4 mod 8, so W′ fails. For σ=−, W′ is divisible by 4 iff `u−pv≡2 mod 4`. The nonvanishing W′ follows from its congruence mod c. This proves the claims. In particular switching signs via a half-unit can produce genuine integer twisted triples, not just the two formal seeds, but not a repair of missing odd factors at a positive exit.

## 16. Two genuine mixed lifts, one with no possible return

**CERTIFIED (author Python and independent Opus continued-fraction/unit engine, R2c review §B).** Replay `ulimit -v 900000; timeout 12 uv run --offline --no-project python -B scripts/z92_adverse_mixed.py`. Keep p=3361. Both examples have `(c/p)=−1`. We use the first positive norm-one unit >1 in the indicated order, testing the convergents u/v of √M for `u²−M v²=1,4` and taking `(U,V)=(u,v)` or `(u/2,v/2)` respectively. This is exhaustive up to the reported first unit by Legendre's criterion (`|u/v−√M|≤4/(v²√M)<1/(2v²)`); equality 4 at a reduced convergent makes u,v odd. For either normalization the unit increases with v divided by its denominator; at the two stopping indices there is no earlier unit, and the script also checks the next convergent if a change to denominator 2 could lower this ratio. Two steps later the convergent denominator more than doubles. The mixed-lift identities themselves require no minimality.

* At b=39, c=99, E=500, M=12976821 the plus seed is already paid. Convergent index 47 (starting at 0) supplies an integral unit with U of 77 bits. Both signs of V give actual paid points with `t≡14 mod 39` (1 at 13, −1 at 3), with |t| of 74 and 78 bits. This is a genuine mixed label over a successful slot, **not** a way to discover success without paying first.
* At b=51, c=43031, E=2191220=`4·5·331²`, M=7375986741, take the **minus** seed. This uses no ordinary solution: for example `(c−1)²/E=845` and the input is recovered by the direct search `E|(p−b)², c=(p+E)/b`, testing the §15 conditions. Convergent 4065 supplies a half-unit with u of 7019 bits. The sign V<0 gives a paid point with |t| of 7023 bits and `t≡16 mod 51` (1 at 3, −1 at 17). V>0 fails the dyadic condition. All coordinates, including a and the three square products, are checked by integer arithmetic, with no bound truncation inferred as failure. **No regular candidate exists at this b,c**, since the odd part of E is >1. Neither a smaller unit nor a different mixed orientation can fix the plus budget here. The other slots at this p remain available.

Thus the desired negative sign and mixed splitting can genuinely occur together, including at a hard prime outside §14's conversion, but they do not solve the height problem. This also falsifies an inference from *existence* of coherent negative mixed data to an ordinary solution at the same pair.

## 17. Can nearest-unit reduction force the required height?

**A concrete sufficient condition, and its obstruction (PROVED, elementary and Pell theory).** Keep the assumptions of §15 with M nonsquare, and suppose an integral paid point on (15) is supplied, of arbitrary size, not necessarily from either seed. Let `U+V√M>1` be any integral Pell unit of norm one (V>0), and `T=p√(8b+1)−b`. A sufficient condition for the proposed reduction is

    EG (U−1) < 2 c T².                                        (17)

Then b,c pay for a genuine solution. But (17) itself requires **c≤27**. In particular on every prime 1 modulo `8·∏_{3≤ℓ≤27, ℓ prime}ℓ`, this strategy is dead even with a free supply of the paid twisted triples (infinitely many such primes by Dirichlet).

*Proof of sufficiency.* Write `(√c n, √(pb) W) = √(EG) (sinh z,cosh z)` after an overall choice of sign. Equation (16) with integral powers of the unit adds multiples of `L=log(U+V√M)` to z without losing payment. Move into `|z|≤L/2`. Thus `n²≤EG (U−1)/(2c)` by the half-angle identity. By (17) and §13, normalizing the sign at p, only t=1 is possible. This is a fixed-p orbit argument, not an equidistribution estimate.

*Proof of obstruction.* Since `G=pc−b>2pc/3` and `T²<9p² b`, (17) implies `U−1<27pb/E`. Now `M=p(p+E)` and `U≡ε mod p`, ε=±1. Put `U=p m+ε`. From U>pV and V≥1 we have m≥V. Equality forces `EV=2ε`, impossible as E≥4. Hence

    2≤m<27 b/E+2/p,      p(m−V)(m+V)=E V²−2ε m.

If E>p then `2−2/p<27(1+p/E)/c<54/c`, forcing c≤27 since p≥73. Otherwise

    1 ≤ m−V ≤ E m/(2p)+2/p < 27 b/(2p)+E/p²+2/p ≤ 27/c+3/p,

where `V²/(m+V)≤m/2` and `bc=p+E`. Again c≤27 as c≡3 mod 4. Every actual Type II hit has `(c/p)=−1` by `notes/z84/GEOM_LATTICE.md` Thm 3, while each such c is positive in character on the indicated progression.

**Scope.** The same proof with any fixed `T≤Kp√b` gives `c≪1+K²`, so a constant factor in this height criterion does not overcome the progression trap. This is *not* an impossibility theorem about Pell methods. An unusually well-centered orbit may beat the worst-case half-period bound; also the true first nontrivial root can be much larger than √b, e.g. at prime powers (§13). These two escapes need actual arithmetic supply, not just small units. The mixed sign classes in §16 do not guarantee either. At the positive 3361 slot b=39, `E=500`, the first unit already has U of 77 bits and fails (17) even if T is replaced by `25p+b` (the first mixed label t=25); the existing hit is centered much better than the regulator alone predicts. Thus the bounded-label failure is a B1 obstruction to this particular supply theorem, not to the underlying arithmetic statement. F1–F4 as in §4: signs of real crossings use primality and T1, the 4-adic residue tests do not imply numerator 8 or C-even positivity, and no composite or fixed-line result is asserted. No variable-p average enters; distinguishing the actually centered orbit retains the B2 divisibility `4E|(c+1)²`. No standard independent conjecture was found forcing that orbit or excluding every alternative at a single prime.
