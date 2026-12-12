## §0
Result: For p prime 1 mod 24 even one ES solution forces a whole reciprocal block and its negative into the same strong component in a directed link modulo 4 (§2). Label: PROVED (elementary)
Scope: Pointwise structural implication, not a proof of connectivity, no disproof of ordinary ES.
Review: none
Triage: NULL
STATUS delta: none

## 1. What a disproof would have to separate

Keep p prime, 1 mod 24. Use the group of rationals modulo 4ℤ and the positive step set

    A = {p/d : d≥1} = {p/d : p∤d} ∪ {1/d : d≥1}.

An element is a class, not its positive representative. An equation a+b+c=0 with a,b,c∈A gives 4m=p/d₁+p/d₂+p/d₃ with m≥1, hence an ordinary ES solution with denominators m dᵢ. Conversely use m=1. There are no loops or opposite pairs: scaling an opposite pair would give a two-term decomposition of 4/p, impossible by `(4x−p)(4y−p)=p²` (both positive, 3 mod 4). This uses both types at once. Failure is a global orientation constraint on **all** translates of these steps. In particular take the link with vertices A and −A and directed edges u→v iff v−u∈A. Failure forbids every step from A to −A. The reverse steps are *not* forbidden.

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

**Test R (open).** If `0∉V+V+V`, must every t in this largest T vanish modulo every odd prime `q|L` with `(p/q)=−1`? This asks about the **top** q-adic layer. A positive answer would rule out a closed T using the full denominator at q. Conversely, producing such a T at even one L at a given p would then force an actual solution at that p. Neither part is proved. In this direction full use of the ambient divisor grid, including steps outside the recurrent set, seems important.

**Early kill of the intrinsic version.** At p=577, L=140, q=5 the following T′ works (coordinates mod 560):

    1 2 4 5 7 10 14 17 20 28 34 35 68 85 119 170 238 340 476.

It contains 1, `(577/5)=−1`, every entry is a sum of two entries, but no three sum to zero. This is *not* an R counterexample: restoring 70 and 140 gives the largest T, with `14+70+476=560`. For comparison at p=409, L=20 (image 9), the largest T contains 1, has size ten, and all of V avoids zero triples, but `(409/5)=1`. Exact checks by `scripts/z92_adverse.py` (single engine). This is a divisibility constraint, not a local move from one existing solution to another.

**EVIDENCE.** At `L≤1200`, run a over *all* units mod 4L compatible with `1 mod 24` with at least one such negative q. Of 231181 pairs `(L,a)`, 210768 had no zero triple and of these 308 had nonempty T. No R violation. Replay `ulimit -v 900000; timeout 30 uv run --offline --no-project python -B scripts/z92_adverse.py`. This screen is for falsifying a proposed implication, not an ES census.

**Proposed next attack.** A way to build a closed T is to generate divisors of L starting at 1, adding two available integers when the sum divides L. If p and its inverse mod 4L are each sums of two generated divisors, take the generated list and its p-multiple. Both roots 1 and p then have decompositions as well. At 577 above use `17=7+10`, `33=5+28`, `17·33=561`. Attack R first on these simultaneous splits, then ask for supply or a proof that such split data cannot reach a prescribed negative prime. No assertion that this is typical. Enlarging L so that its divisors generate well does **not** preserve either residue identity.

## 4. Screens and gap (checkpoint)

| Screen | Outcome |
|---|---|
| F1 odd squares | No negative q on unit grids. The full A at an odd square tests ordinary ES there, not the vanishing typed counts (T1). |
| F2 numerator 8 | The directed link would be modulo 8, not 4. Even at 241 the move using `1+p/J=4+1/J` fails. No C-even positivity; the script checks only the block identities at the six in-scope R₈ controls. |
| F3 composites | Primality in the opposite-pair exclusion. No inference on the 285 composites in `data/z58/screens` or on strict Type II at 4545. |
| F4 line zeros | All witnesses are eligible; no restriction to (★) or 𝔊*. Block parameters checked at 14 and 30 in-scope controls respectively. Both examples of §3 are (★) zeros. |

B1–6: p fixed; no finite congruence menu, positivity reflection, denominator relaxation, count estimate or averaging over primes. The tie remains: e.g. the difference `−p/y−p/x` being a step requires the *exact* reciprocal class `p/z` modulo 4. A high-multiplicity reachability statistic has a fixed-p dichotomy, but a separation argument must show that **every** path between the components is blocked. Positive-density or spectral estimates blind to one edge cannot force a crossing. First follow-up: test whether unlabelled link geometry and the two parallel reciprocal chains can impose a stronger obstruction or defeat the cut without checking every cross difference.
