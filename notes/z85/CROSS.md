## §0
Result: For `N(m,s)=(4^m−1)2^s+1`, ES holds on nine entire horizontal rows including all even `4≤s≤18`, and on two-variable domains in both directions, in particular **every `m=2+15st`**, `s,t≥0`. Label: PROVED (A elementary relative to the z75 explicit triples; B computer-assisted relative to §2's named positive rules and direct triples).
Scope: `m≥1,s≥0`. No assumption that N is prime, no assertion about infinitude of prime values. Not all exponents for infinitely many fixed m. Not general ES.
Review: cross-model (Claude Opus, `data/z85/xreview/REVIEW_CROSS_OPUS.md`, ACCEPT-WITH-FIXES on ac19ffd9f; text fixes applied, official replay and independent sampled checks).
Triage: HEADLINE (thin families)
STATUS delta: Proposed §1C: “For `N=(4^m−1)2^s+1`, all m at `s=4,6,8,9,10,12,14,16,18`; the two-variable wedges of z85 `CROSS` A,B include all `m=2+15st` and all `s=s₀+2Hmt` for the tabled rows and periods (`t≥0`).”

# Crossing two exponent directions

The starting point is z75 `CONJS_GEN.md` §1 (one `Φ₆` giving a divisor of `N(2,s)+14`) and z77 `PROOF_S_WILD.md` §1 (products of cyclotomic factors). Instead of a fixed multiplier, make the extracted divisor **periodic in the other parameter**. The crucial choice is to strip *all* unused odd factors, not just those dividing the auxiliary conductor. This gives a period depending only on the **2-adic valuation** of the first parameter. It can be paid while both parameters go to infinity. In the reverse direction, replace the word by a pair of divisors, using factors on **either** side of the congruence. This puts a whole row in reach at small degrees. No equidistribution or size-of-generated-group heuristic is used.

## 1. Varying the multiplier (PROVED)

**A.** Let `m=2+15t`, `t≥0`. For **every** `s≥0` we have ES at `n=N(m,s)`, with only the following possible omissions:

    s>0, 30|s, v₂(s)>v₂(t),                       v₂(0)=∞.

In particular `m=2+15st′` works for all `s,t′≥0`; divisibility by the entire s is far from necessary. For `t=2^b`, `b≥0`, the only omissions are positive multiples of `30·2^b=2(m−2)`. These are omissions from the guarantee, not counterexamples.

*Proof.* `s=0` is even N, by scaling ES(2). The following finite rows apply whenever `30∤s`, and also when `30|s`, `v₂(s)=1` and t is even. Each right-hand side is a solved class, by the explicit `cls_*` triples or divisor rows of `lean/ES/ES/Proth15.lean` lines 27–158; for the first two see `cls_7_3, cls_7_5`. Only those existing triples, not the new assertion, are formalized.

| condition on s (take first applicable) | n |
|---|---|
| `1,2 mod 3` respectively | `3,5 mod 7` |
| `1,2 mod 5` respectively | `0,30 mod 31` |
| `4 mod 5` | `241 mod 248` |
| `3,5 mod 10` respectively | `0,8 mod 11` |
| `18 mod 30` | `79 mod 99` |
| `10 mod 20` and t even | `109 mod 164` |

Indeed `4^m≡16` at the odd parts of the indicated moduli, since the orders of 4 divide 15 except at 41, where the order is 10. The last row uses even t. The powers of two in 248 and 164 are harmless since those s are at least 4 and 10 respectively. If the first four rows fail and `30∤s`, then `3|s` and `s≡8 mod 10`, giving row five. This is just a transfer of fixed classes.

Now suppose `60|s`, `s>0`, `v=v₂(s)≤v₂(t)`. Set

    r = 2^v if v odd, 5·2^v if v even;   X=2^r;    A=X²−X+1.

Then `r≥4`, `r≡2 mod 3`, `3r|s` with odd quotient, and **`3r|m−2`**. Thus `A|2^s+1` and `A|4^(m−2)−1` since `A|2^(3r)+1`. It follows that

    n+14 ≡ N(2,s)+14 = 15(2^s+1) ≡ 0 mod A.

We have `A≡6 mod 7`, `A≡1 mod 8`. With `V=(n+14)/A`, one gets `V≡−n mod 7` and `V≡−n mod 8`. Hence `D=(n+V)/56` is a positive integer and the triple `ADn,14D,14AD` works by `56AD=(A+1)n+14`. This pays the actual moving-modulus cost even when `v` tends to infinity. ∎

The diagonal family `m=2+15st′` for **each** fixed `t′≥1` has a square-unit point in its tail closure: let s tend to infinity through multiples of all prescribed odd-modulus orders of 2. At every such odd part n tends to 16, and at 2 it tends to 1. Thus no finite covering by ET classes of n and fixed prime-divisor classes, even after an initial segment (rel. `EXPONENT_COVERING.md` Thm 1.4, square-unit part). This is not a statement about formulas using the parameters.

## 2. Varying the shift (PROVED, computer-assisted rel. Mordell, `DEDEKIND_ES.md` Thm 4.5, `Z64_SDEEPF.md` Thm 2.1, z77 §2 and z80 Thms 3,13)

**B.** Take any row below. For **every** `m≥1` and `s≥s₀` satisfying

    2H | s−s₀,      2^(v₂(m)+2) | s−s₀,

we have ES at `N(m,s)`. This includes the whole row `s=s₀`, and for example `s=s₀+2Hmt`, `t≥0`, since `4|H`. For each such fixed t the tail closure as m varies again meets the unit squares: take m divisible by all prescribed odd-modulus orders. Then `N→1` at odd places; at 2 it tends to `1−2^s₀` if `t=0`, otherwise 1, each a 2-adic unit square. The same noncovering conclusion applies. This is the reverse direction to the all-s results in `notes/z80/PROTH_CORE.md`; no claim of external priority.

| s₀ | e | H | rows |
|---:|---:|---:|---:|
|4|9|10810800|64|
|6|15|27720|56|
|8|315|91891800|90|
|9|105|27720|47|
|10|105|10810800|61|
|12|315|27720|74|
|14|1155|131037706800|202|
|16|315|27720|38|
|18|315|91891800|97|

*Proof.* For `m≤30` use the already proved all-s results (`PROTH_CORE` Thms 3,13 and predecessors). The following certificate covers `m≥31`. Each file `data/z85/cross/<s₀>.json` is a list of rules `[P,j,kind,...]` applying on `m≡j mod P`, where `P|H`. Coverage is checked by the exact CRT tree of `scripts/z80_proth_check.py:coverage`: sieve the small base `gcd(H,55440)` then at a surviving node `a mod b` discard incompatible rows, stop on a containing row or split into all lifts modulo `bℓ` for a prime `ℓ` dividing a remaining `P/gcd(P,b)`. Every path increases b through divisors of H. Success requires covering every leaf.

**X, the moving row (`e|m`).** Take `h=s₀+1`, `f=2^h−1`, `r=2^(1+v₂(m))`, `X=2^r`. Then `2m/(re)` is odd integral. Put `F_d=Φ_{2d}(X)` for `d|e`. Their product is `X^e+1 | 4^m+1`. At the original shift,

    x₀=(N(m,s₀)+f)/4 = 2^(s₀−2)(4^m+1).

A mask `[b,I,J]` gives two positive divisors

    D=2^max(b,0) ∏_{d∈I} F_d,       E=2^max(−b,0) ∏_{d∈J} F_d.

The checker visits the entire doubling orbit `r mod h` starting at 2, not just a bounded prefix. For each value it checks `|b|≤s₀−2`, the distinct indices, and **`D+E≡0 mod f`**. It evaluates `F_d` by dividing `X^d+1` by the earlier `F_c, c|d, c<d` modulo f. These divisions are legal: h odd or twice odd, r even, so X has odd order at each prime of f; units are also checked directly. No factorization of the evaluated cyclotomics is assumed.

Crucially the same D,E divide `x=(N(m,s)+f)/4`. Indeed `2re | s−s₀` by the two conditions of B (`e` odd, `e|H`), so `X^e+1 | 2^(s−s₀)−1`. This gives the odd divisibilities since `4(x−x₀)=(4^m−1)2^s₀(2^(s−s₀)−1)`; the power of 2 is automatic. With `L=(D+E)/f`, the denominators are `x, Lnx/D, Lnx/E`, where `n=N(m,s)`. This is a genuine pair of divisors of one prescribed x. Allowing signed exponents in **the ratio of positive divisors** is not a signed Egyptian fraction.

**Fixed rows.** These are the z77 `PROOF_S_WILD.md` §2 rules, with a different coding of K. The checker verifies each predicate at `s=s₀` and the least `m≥31` on that row, reducing n modulo the actual modulus M. It checks `M|2^(s₀+2m)(4^P−1)`, hence constancy in that class. For transfer it checks `v₂(M)≤s₀` and `2^(2P)≡1` at the odd part: hence the same n residues apply at s. In detail:

* M: outside the unit squares mod 840 (Mordell and scaling). D: `q|n`, `M=q`, with ES(q) checked by exact direct multiplication.
* II: `4ab|f+1`, `f|bn+a`, `M=f`. With `d=(f+1)/(4ab)`, `c=(n+4a²d)/f`, `B=(n+c)/(4ad)`, the triple is `aBd,abdn,Bbdn` (z77 §2).
* W: `A|n+u`, `u|A+1`, `M=8A`, giving `n=tuv−u−v` with `t=(A+1)/u`, `v=(n+u)/A`, `u,t,v≥2`. Check `8|(n+t)tuv` and at least one of `u,t,v,A,tv−1` divisible by 4, using the lower bound on n for size. Apply `Z64_SDEEPF.md` Thm 2.1 and `DEDEKIND_ES.md` Thm 4.5 as in z77.
* K: `f≡3 mod 4`, `x=(n+f)/4`; encode a divisor of `nx` by `[d,i,b]`, `d|x`, `i,b∈{0,1}`, meaning `n^i` times either d or `x/d` according to b. Use `M=4 lcm(f,d₁ f^b₁,d₂ f^b₂)` so the divided values are frozen mod f when needed. Check `f|D+E` for the two encoded divisors and use the same triple as X. ∎

**Replay.** From the root with assertions on:

    ulimit -v 1500000
    timeout 60 uv run --offline --no-project python -B scripts/z85_cross.py

The script also checks A's fixed residues on the period and multiplies out sample moving triples through `v=9`. Discovery for B was by ternary meet-in-the-middle on `Φ` residues, fixed congruences and refinement of surviving exponents at smooth periods, not used as proof. The actual row lists and their universal checker are the proof objects.

## 3. Falsifiers and remaining gap

|screen|scope|
|---|---|
|F1 odd squares|`s=2m+2` is an actual square. For A with `m≡2 mod 15` it has `s≡6 mod 30` (fixed divisor 31). In B these squares occur for unbounded m at each even `s₀`: put `a=s₀/2−1`, take `m≡a mod 2H` (so `v₂(m)=v₂(a)`). Necessarily `m≡a mod H`, with B's dyadic test still required. For `m≥31` the certificates cover that class by M at `s₀=4,10,16`, and by D with `q=31,127,23,8191,131071` at `s₀=6,8,12,14,18` respectively. In no case does e divide a. No good-word assertion at a square.|
|F2 numerator 8|The triples use 4. In B, `x` and its available powers of two are computed after division by 4, not 8. No all-numerator statement, no `8/131,8/241`, no claim on the C-even line.|
|F3 composites|Scaling at M and D is allowed, and all displayed identities at n are direct. No strict-type inheritance at 4545 or the eight `Z₇` controls.|
|F4 restricted zeros|There is no uniform `(★)` or Type A assertion, e.g. at 409 or 193. X uses the full divisor-pair window, not the `c=1` line.|

Assessment: `s=0,1,2` already work for every m by evenness, `3 mod 4`, `5 mod 8` respectively. The table leaves `s=3,5,7,11,13,15,17` untreated as whole rows below 19. Neither proof averages or uses local information to assert that a divisor exists. The cost is a special exponent relation to force factors literally. A still leaves `s=30·2^(v₂(t))` for `t>0` and B does not cover an arbitrary shift. Even all pairs `(m,s)` here would not by themselves imply ES.
