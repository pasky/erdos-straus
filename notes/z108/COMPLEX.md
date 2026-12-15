# What an ES answer buys: a quadratic character, not the collision

## 0. Result

```
Result: ES forces a nonsquare over one universal reciprocity law and supplies the missing sign for FacRootMul → FacRoot (failure without that sign requires primitive J differing from squareness at a prime); bounded genus alone does not force eventual ES.
Label: PROVED §§1–3,6–7 relative to the indicated inputs; §§4–5 PROVED internally, one cross-lab review at logic level (QR75, Lang–Weil, Chebotarev); §9 PROVED rel. z75–76 and Pollack. Models with universal ES are CONDITIONAL on ES in ℕ, necessarily.
Scope: First-order arithmetic reductions and separations, and explicit standard bit-search reductions. No separation of bit complexity classes; no decision of ES in ℕ, IE₁ or Buss arithmetic.
Review: cross-model Opus (8bfe9acda:data/z108/xreview/REVIEW_COMPLEX_OPUS.md, target 4cfd75957 §§0–8 and script/data, ACCEPT WITH FIXES). Same reviewer’s addendum bc6ea638c:data/z108/xreview/REVIEW_COMPLEX_OPUS_R2.md verifies R1 fixes at dbc4f2829 and finds §9 at 6e4b3b828 correct rel. inputs; R2-1 and R2-2 applied. Independent second §9 audit pending.
Triage: RECORD (§9, row replacement); BARRIER-SCOPED §§1–8
STATUS delta: Replace the z76 row with “Unified QR + TS + Lag + Dirichlet + L(D) PID (z76 Opus-reviewed; strengthened z108, Opus-reviewed): one external IOpen PID with internal Dirichlet, Lag, L(D), FacRoot, full prime QR (both supplements) and universal TS has ES-failing primes in every interval (a,a+b), a≥1, b infinite, in every standard primitive unit-square class (so eventual ES fails). Yet every prime p≡1 (4) passes the bounded genus test: there are primes d<p and t and a positive integer u with p+d=4tu and −t square mod d (notes/z76/QR_TS_BCM.md; notes/z108/COMPLEX.md §9, PROVED rel. z75–76 and Pollack Thm 1).”
```

**Review map.** R1 (`4cfd75957`): see `data/z108/xreview/REVIEW_COMPLEX_OPUS.md` §§0,4. The reviewer re-derived the reductions, checked the use of QR75 in §3 and the pullback in §5, and independently replayed the finite checks. The verdict on §4 specifically was **plausible / no gap found** at the level of the logic, not an independent referee-depth verification of the geometric and prime-selection inputs. A second read of §4(a) is desirable. The report lists imported results taken as given (including QR75 itself); it did not cover subsequent edits, §9 or ADD. M1–M4 and S1–S5 addressed here. **R2 (`6e4b3b828`) adds §9 only** mathematically; it uses §1's language and the original z75–76 inputs, not the R1 modified characters or steering. No external priority claim.

The same reviewer's R2 addendum (`bc6ea638c`, §§1–4) checks the R1 amendments through `dbc4f2829` and §9 as at `6e4b3b828` (unchanged in `dbc4f2829`). It takes the z76 circle controls, Gaussian normalization, duplicated prefixes and compatibility of the extra line tests with the rotation isomorphism as given, as well as Shepherdson's criterion. It is not a second review of §4 or a review of ADD. The ordinary replay (`data/z108/xreview/REVIEW_COMPLEX_OPUS_R2_replay.{py,txt}`) tests the Pollack route to (GT) and `−1∈⟨t⟩ mod d` through `3·10⁵` (EVIDENCE); it does not test the nonstandard assertion. The explicit window corollary below and the row wording implement R2-1 and R2-2 after that review.

**R2 (§9, separate new result, PROVED rel. the specified z75–76 constructions and Pollack).** Bounded genus separates even with prime levels. One model with `B+F+N+TS` passes it globally, admits even prescribed small negative letters in the stated sense, and fails eventual ES in every standard primitive unit-square class. This statement does **not** assume standard ES.

**Screen before using parity.** The object sought is not an index on a selected divisor line (`Z62_PARITY.md` §1). Work with every positive solution, arbitrary replies, an explicit base and an independently defined arithmetic search. The nonresidue implication at primes alone is old (`HARDNESS_MAP.md` A2,A5). Its computational hardness is not the point: small nonresidues are available relative to Dirichlet GRH. Below the extraction works on arbitrary inputs **with a factor exit**, and the implication has strict logical content even over a base with a Jacobi calculus. The other direction tests a specific search which, on standard inputs, is factoring-equivalent under quadratic GRH. I do not identify arithmetical failure of its totality with a complexity separation.

| mandatory screen | outcome |
|---|---|
| F1 odd squares | The Jacobi-negative exit is impossible. A proper factor is extracted even from a mixed or scaled ES answer. No assertion of strict solutions at squares. |
| F2 numerator 8 / C-even | The sign implication, even where it extends, cannot produce a solution of either numerator. The new positive model uses `4uC−1`, not a mandated `8uC−1`; its infinite primes are not a standard threshold theorem. Nothing asserts `8/131` or `8/241`, nor C-even at any of the twelve zeros. |
| F3 composites | No prime promise in the decoder. Proper gcd, or one of two strict types with the *full* input as modulus. In the model all infinite composites have an infinite prime factor by external finite factorization. |
| F4 known zeros | No implication `ES ⇒ (★)` at standard primes. The arithmetic model plants `(★)` only at infinite primes. Each of the 14 and 38 restricted prime zeros and both other z58 lists is checked on a full triple (§8). |

`FRONTIER.md` §4: no estimate, covering theorem for standard primes, small-coordinate prediction, transport to ES, BM argument, or independence of shifts is used. At an infinite prime the steering below **chooses the model's residue map**; it cannot change the residues of a prescribed ordinary prime. §4.18 is essential: these external PIDs are deliberately below `IE₁`; they even fail a particular two-register path end. Compare `Z58_LOGIC.md` §§2–3, `notes/z105/CLOSURE.md` §§19–28 and `data/z105/xreview/PRIORITY.md`: local validity in a ring, induction there and polynomial-time algorithms on bit strings are different tests.

## 1. Statements

Use the signed presentation. Let `B₀` be discretely ordered rings with integer division and Bézout, with a sign function `J(a,n)` for positive odd `n`. Require the ordinary Jacobi **laws**, not nontriviality or existence of roots: values in `0,±1`, zero exactly on nonunits modulo `n`, dependence on `a mod n`, multiplicativity in both slots, `J(1,n)=1`, the two supplements for `−1,2`, and reciprocity on coprime odd positives. Include the familiar modulus law, for `t>0`, `d,n` positive odd:

```
         d ≡ ±n (4t)  ⇒  J(t,d)=J(t,n).                       (1)
```

It is harmless to **specify** this universal law rather than silently factor an arbitrary ring element into a power of two and an odd part. In the external PIDs below it follows factor by factor: for each odd prime `r|t`, reciprocity for `(r,d)` cancels the extra sign `J(−1,r)` under negation, and for `2|t` use `d≡±n (8)`. Irreducibles are prime by Bézout. No induction in the expanded language is assumed.

Use a common stronger comparison base `B`: `B₀` plus `IOpen` in the ring language, prime divisors for every `n>1`, Lagrange four squares, internal Dirichlet (arbitrarily large primes in every coprime progression), and unary `L(D)` for Boolean combinations of polynomial comparisons and polynomial divisibility tests with parameters (`notes/z75/IE1_ES.md` §1). The laws of `J` alone do **not** make it the output of an internally coded Euclidean algorithm in a nonstandard model. The intended standard expansion is ordinary Jacobi. No assumption of the correctness of a binary algorithm or of a list-coding scheme in `B`.

Let `E` denote ordinary ES for all `n≥2`. In the next three problems `n>1` is odd, and a proper divisor `1<g<n` is always an allowed answer. Other answers are residues in `[0,n)`:

* `N`: give `b` with `J(b,n)=−1`.
* `F` (FacRoot): given `a` with `J(a,n)=1`, give a square root of `a` mod `n`.
* `M` (FacRootMul): given `a,b`, give a square root of **one** of `a,b,ab` mod `n`.

A letter also denotes totality with these guards. With `F`, signs at primes mean actual squareness: a square unit has positive sign already, and `F` realizes every positive sign. Then `N` is exactly the missing nontriviality of the unit squareclass group at every odd prime. Without `F` a negative sign still certifies nonsquareness, but there can be nonsquares of positive sign.

**Theorem.** The following implications have solution-preserving, fixed-call proofs even over `B₀`:

```
                         E ⇒ N,
               F ⇒ M,            M + N ⇒ F.                      (2)
```

In particular `B₀+E ⊢ (M ↔ F)`. There is also a **pure ring** strict implication (§2.1): with just one universal reciprocity obstruction and ordinary division and Bézout, ES implies non-surjectivity of signed-half squaring at odd primes `1 mod 4`; neither that obstruction plus nonsquare existence nor even full prime QR implies ES. The following failures hold even over `B`:

```
      M ⇏ F,        F ⇏ N,         F + N ⇏ E.                     (3)
```

**Scope of (3).** `M ⇏ F` uses **primitive** `J`: by (2) every `M∧¬F` model necessarily fails `N`. At the offending prime, all units have positive sign although some are nonsquares. This is not a separation with `J` interpreted by squareness at primes: under that interpretation `F` holds already (composites have a factor exit). By contrast, `F ⇏ N` holds even with that interpretation: at the exceptional prime every unit really is square. The first two failures can each be concentrated at just one prime `P≡1 (840)`; these models have `¬E(P)` as well. Conversely there are two models of `B` with ES at **every infinite input**, one failing `M` at a single prime `P≡1 (840)` and one satisfying `F+N`. Both fail a directed path-end principle `H` (§6). Consequently

```
          B+E ⊬ M    and    B+E+F+N ⊬ H
                iff ES is true in ℕ                              (4)
```

(with the iff valid for each assertion). The condition cannot be removed: if ES is false, any model with universal ES would have a solution at an ordinary counterexample; all three positive coordinates are then standard by the elementary bounds in §2. Thus (4) is a relative consistency calculation, **not** a proof of either nonprovability unconditionally. The unconditional infinite-input assertions use no ES assumption. In particular for each fixed ordinary cutoff the failures of `M` and `H` can occur **on an input above the cutoff already equipped with an ES solution**. No standard counterexample follows.

## 2. A factor-or-sign decoder on every input

**Credit.** The negative-character mechanism and odd-square exclusion are classical, not a discovery here. See K. Yamamoto (1965), §2 Lemma 4 and Thm 2 (nonempty coverings have negative character; their union misses squares, `sources/o101/yamamoto-1965-kyushu.pdf`), and Elsholtz–Tao, Prop. 1.6 and its §4 proof (strict Type I and II at odd squares, crediting Schinzel and Yamamoto; `sources/elsholtz-tao-1107.1010.pdf`). Compare the composite sign argument of `LOGIC_SPLIT_SQUARE_TEST.md` and the unrestricted prime extraction of `HARDNESS_MAP.md` A2. Our use is the explicit factor exit and the size and formal strength of the certificate over the stated base, not priority for the sign identity.

**Proof of (2).** For sorted positive solutions `x≤y≤z`, `x≤3n/4`, `y≤2nx/(4x−n)≤2nx` and `z≤nxy` by clearing positive denominators. These inequalities are valid in discretely ordered rings and give `O(log n)` bits over ℕ. For `n≡3 (4)` take `b=n−1`. For `n≡1 (4)` take gcds of all three denominators with `n`. A proper gcd exits. Otherwise each denominator is a unit mod `n` or a multiple of `n`. Not all are units by the equation; not all are multiples since `4>3`. The following two calculations do **not** treat a composite as prime or assume anything about gcds *after* dividing out `n`.

**Two multiples.** Write the triple as `(x,nY,nZ)`. Put `Y=ga, Z=gb` with `g>0` and `a,b` coprime. Then

```
          d g ab = x(a+b),      d=4x−n>0,     (x,d)=1.
```

Thus `ab|x`, `d|a+b`, and `a` is a unit modulo `d`. Now `d≡3 (4)`, `d≡−n (4ab)` and `ab≡−a² (d)`. Hence `J(ab,n)=J(ab,d)=−1`.

**One multiple.** Write `(x,y,nZ)` with `x=ga,y=gb`, `a,b` coprime. Then

```
      (4Z−1) g ab = nZ(a+b).
```

As `ab` is coprime to `n(a+b)`, write `Z=abc`. Cancelling gives `c|g`, say `g=ck` and `(4abc−1)k=n(a+b)`. Put `d=4x−n>0`, `d'=4y−n>0`. Directly

```
       dd'=n²+4ck²,     d≡3 (4),     d≡−n (4c),     (2ckn,d)=1.
```

So `−c` is the square of `n/(2k)` modulo `d` (modular inverse), and `J(c,n)=J(c,d)=−1`. Only division, gcd, Bézout cancellation, residues and the indicated sign laws entered. In particular one may return the sign witness **without evaluating any sign**. The extra bookkeeping over the classical sign argument is the fixed-call factor exit on arbitrary odd inputs; no claim that an arbitrary p-free denominator is negative.

For `F ⇒ M` (Jeřábek, arXiv:1207.5220v3, Lemma 3.2(i)), first dispose of nonunits by gcd or the root of zero. Of three units `a,b,ab` some sign is positive. For `M+N ⇒ F`, given `J(a,n)=1` obtain a proper divisor or a `b` with negative sign; a root of `b` or `ab` is impossible. This is Jeřábek's WeakFacRoot trick (same lemma and the observation after Lemma 3.11). Thus `E` turns an `F` query into **one** call to ES at the same `n`, then at most **one** `M` query, all branches valid for arbitrary replies.

Equivalently the second oracle may be a collision for **Jeřábek's square-ratio map** (arXiv:1207.5220v3, Thm 3.5; also see the predecessors credited there). We omit his branch returning `t` on nonunits, so allow zero in the range and handle the trivial small case separately:

```
       (i,t) ↦ c_i t² mod n,    c=(1,a,b),   1≤t≤(n−1)/2.         (5)
```

For `n≥5` there are `3(n−1)/2>n` inputs, and the ratio is bounded away from 1. A nonunit `t` yields a factor. Same-tag collisions of distinct units yield a factor by `gcd(t−t',n)` (both `t+t'` and `|t−t'|` are strictly between 0 and `n`). Across tags the coefficient ratio is square, so with signs `+,+,−` only the first two tags can collide, giving the desired root by division. At `3` use the ordinary table. Conversely with arbitrary unit coefficients this collision task and `M` have the same **totality** over `B₀` if the collision task allows a factor exit: a root of one of `a,b,ab` gives a square ratio and folding a unit into its signed half gives the collision. We do not need an inference from failure of an abstract class axiom. In the model failing `M`, (5) with `a=−1,b=2` is an actual arithmetic injection at a prime (here those coefficients have **positive** signs; the collision map itself does not require the sign promise).

### 2.1. Remove even the sign symbol from the nonsquare implication

Take just discretely ordered rings with division and Bézout. Add **one universal ring sentence** `K`: for `n>1`, `n≡1 (4)`, `d,t>0`, `d≡3 (4)`, `d≡−n (4t)`, `(d,t)=1`, the following cannot both hold:

```
              r² ≡ −t (d),             s² ≡ t (n).                (K)
```

This is literally universal after universally quantifying the purported roots, congruence quotients and Bézout coefficients. It is true over ℤ and follows from `B₀`: the first congruence gives `J(t,d)=−1`, hence `J(t,n)=−1`, excluding the second. It says nothing about which primes or signs exist.

For every `n>1`, `n≡1 (4)`, a single ES answer **without K** already produces a factor or `d,t,r` satisfying all the first-side tests. Take `x` smallest; it is not a multiple of `n`, since `x≤3n/4`. In the two-multiple case take `t=ab`, `r=a`; in the one-multiple case take `t=c`, `r≡n/(2k) (d)`. Reduce `0≤r<d` by division. In both cases `t|x` and `d=4x−n`, so `t≤3n/4`, `d≤2n`. The modular inverse and gcd computations are available without `J`. Thus with `K`, at each prime `p≡1 (4)` ES forces a unit outside the range of

```
               [1,(p−1)/2] → [1,p−1],        x ↦ x² mod p.
```

The designated missing unit is `t mod p`. This is a non-surjectivity statement, not an assertion that range avoidance for arbitrary circuits is TFNP. The modulus-`d` certificate verifies it in this particular family.

This consequence is **strict and nonvacuous over the ring base plus K**, even if strengthened by the ring-only part of `B`. Forget `J` in §3's first model: every unit at `P` is actually square (a root can be reduced and folded into the signed half), though `K` holds. In the third model every odd prime has a missing unit and `K` holds, but `E(P)` fails. Thus the positive implication does not rest on a primitive function picking nonresidues or even labelling them. `K` alone is not being promoted to a new reciprocity theorem.

### 2.2. Exactly where the certificate loses information

Without the numerical cutoffs on `d,t`, this first-side search (or a proper factor) on `n≡1 (4)` is equivalent to `N` there over `B+F`: from a negative `t` choose by internal Dirichlet a prime `d≡−n (4t)`. Then `J(−t,d)=1` and `F` supplies the root. This is only an existence argument, with no bound from the internal Dirichlet axiom. With cutoffs the comparison is different:

* At an ordinary prime `p≡1 (4)`, for a fixed `d<p`, `d≡3 (4)`, the first-side condition is **exactly** the successful genus test at `d` of `notes/z81/GAP_ES.md` §1. Indeed `t|(p+d)/4=x` and `−t` is square mod `d`. In the elementary 2-group of unit squareclasses modulo `d`, this says that `−1` is in the span of the prime factors of `x`: choose exponent 0 or 1 for each selected factor. All are units. The same algebra works through `d≤2p` with `(p,d)=1`. This is not the budgeted divisor test. In particular short first-side certificates already exist for all such ordinary primes by the all-size part of z81 Thm B (rel. Pollack Thm 1 for the all-size assertion). No new lower-tail bound or standard equivalence with ES.
* Even **finding** such a certificate with `d≤2n` or a factor is deterministic polynomial time on standard inputs relative to quadratic GRH, without assuming ES. For large nonsquare `n`, Jeřábek Thm 2.5 gives `t≪log² n` with sign not `+1` for the nonprincipal Jacobi character. A nonunit gives a factor for large `n`; otherwise Linnik in the reduced class `−n mod 4t` gives a prime `d≤(log n)^{O(1)}`, hence a root by the preceding calculation. Perfect squares are immediate. For an algorithm not needing the constants, try successive doubling bounds simultaneously on trial factors, `t,d,r`, retaining `d≤2n`; for each bound use brute-force loops and the direct tests. On the finitely many remaining inputs, composite splitting or the prime result just cited guarantees termination. This is a polynomial bit-time conclusion, not a practical exponent. Thus replacing the reciprocal identity by just the missing-unit certificate would discard precisely the arithmetic still needed.

## 3. Separating the three searches: the all-squares option

**Inputs to the model arguments.** Use the internally reviewed construction of `notes/z75/BCM4_QR.md` §§2–5 (denote it QR75), with the Dirichlet lines of `notes/z75/BCM4_PUSH2.md` §5. In particular we rely on its Brauer residue extension lemma (purity, étale comparison, Hochschild–Serre, degree-two norm residue and ordinary Hilbert reciprocity), its tower and order lemmas, and its marked-tree lift. No TS circle, Gaussian permanence in root steps or BCM iteration. Here are the features used and the modifications, to distinguish a free choice from one forbidden by reciprocity.

Start over `ℚ[P]`, `P` positive infinite. Finite stages `A` are geometrically integral affine factorial ℚ-algebras with only scalar units and standard-bounded elements exactly ℚ. Free lines (including ordered floor approximants), coprime rows `uU+vV=1`, primitive Dirichlet lines `Q=a+mY`, and rank-four spheres `ΣX_i²=s` for positive infinite targets preserve old prime elements. The optional root step at a prime `q` is

```
              x²=q y+a,       ā ≠ 0 nonsquare in κ_q=Frac(A/q).
```

It preserves `q` and extends its residue field to `κ_q(√ā)(y)`, killing precisely the old class of `ā` and its span. At any other old prime the extension is rational. Spheres have geometrically integral fibres even at zero. Thus at every old prime classes are preserved except for the indicated kernel. Form the **whole** countable, finitely branching take/skip tree before choosing characters. Fair scheduling includes all associates, numerators, rows, approximation, free lines for new characters, and the sphere and Dirichlet tasks. Mark each node compatibly by embeddings of its field into every `ℚ_l`, unit almost everywhere for each fixed nonzero function, with the lift conditions in §4. Use the arithmetic pullback integral at every mark, after selecting the path.

With additive sign bits (`1` means negative) the functional in QR75 is

```
       Σ_l inv₂ α_l + inv₂ α_real = Σ_q χ_q(∂_q α),    α∈Br(Frac A)[2].   (R)
```

On an extension, *arbitrary extensions on old vertical primes* that kill the necessary kernel can be prescribed; the residual functional extends on the new horizontal primes by QR75 §2. This does **not** give arbitrary characters on the newly born divisors. Along the actual path take eligible root steps only at positive everywhere-unit pivots and when the old bit on `ā` is zero. At special free lines make the new variable negative at every old prime where nontriviality is wanted (independent modulo squares by the variable valuation). Fairness realizes the entire kernel by square roots, since numerator `bc` handles residue `b/c`. The arithmetic pullback is an external PID; every upper prime has a unique positive associate that is a unit at every ordinary mark. Its residue field is the union of the stage residue fields: localize the final prime quotient, already a field, at ordinary integers. Standard primes have the usual finite fields. By QR75 §5 the prime bits satisfy reciprocity and both supplements. They define `J` by **external finite** factorization of the modulus, taking value zero on nonunits. Prime-square invariance, the prime laws, the mod-4 and mod-8 tables and multiplication give all `B₀` laws, including (1). The PID satisfies `L(D)` by `notes/z75/IE1_ES.md` Thm 1.

For (3) retain the original **square-unit** marks on `P` everywhere, with `P≡1 (840)`. At the first stage `κ_P=ℚ`, and `χ_P=0` is **forced**: apply (R) to `(r,P)` for any `r∈ℚ*`. Every ordinary `P`-mark is a square and `P` is positive at the real order, so the sole residue bit `χ_P(r)` is zero. At every later extension insist `χ_P=0` on the entire new residue field. This is allowed on the vertical divisor and kills every required kernel. Omit the free-line negative prescription **only at P**. At the other primes retain the full QR75 scheduling.

* Keep the root schedule at `P` for all nonsquares. Then every unit mod `P` is square. This gives `F` but not `N`. There is even no actual modular nonsquare there. In particular this failure of `N` is not just a failure to label one.
* Instead carry a second linear functional `ψ_P` on just this vertical squareclass group, initially zero, **not used in (R)**. On fresh lines extend it giving the free variable bit 1. At `P` take the eligible root steps only when `ψ_P(ā)=0`. It extends at every step by the same kernel computation and ordinary vector-space extension. Fairness now makes the actual unit group modulo squares at `P` have order two, detected by `ψ_P`, while `χ_P` stays zero. Thus `M` holds everywhere (at a prime, among three classes `a,b,ab` one is square; composites allow a factor). But `F` fails at `P` on a `ψ_P`-negative residue, which is `J`-positive. Every prime other than `P` passes `F,N`.
* With the unmodified QR75 choices, `F+N` holds and `E(P)` fails by its positive reciprocal descent to the square-marked polynomial obstruction. This last result is old. It gives the third separation. In the two modified models `¬E(P)` follows already from §2.

At composites, a proper factor exists by definition in these comparisons, **not** by a bit algorithm for factoring. The second model separates a primitive Jacobi **law** from the claim that its kernel consists exactly of squares. If one makes the latter a base axiom (`F`), the first and third models still give a strict implication from ES to actual nontriviality, in a context where there are at most two unit squareclasses at any odd prime.

## 4. Steering lemma for the opposite direction

Here the square-unit condition on `P` is **removed**. The replacement is what makes the converse test about universal ES, rather than a single easy input. Compare `ADD.md` §§3–5 at `f648c888b` (independent overlap). The same one-place adjustment of content by a split prime in a prescribed class is there, also varying `u` to avoid shift collisions. ADD works with a single smooth rational tower, settling columns online and avoiding forbidden sums, with square marks and simultaneous tuple tests. This proof handles the whole four-square and branching root diagram before choosing characters; it has no forbidden sums or tuple claim. Neither argument invokes the other. The new §9 does not steer content at all.

**Lemma.** On the entire preassigned QR75 tree with Dirichlet lines there are compatible ordinary marks with the original integrality conditions and finite valuation support, with `P` everywhere a unit, `P≡1 (840)`, such that on **every path**, every positive normalized upper prime `p` has

```
     p ≡ −u (d),     d ≡ −1 (4u),                                (6)
```

for some ordinary integer `u≥1` and ordinary prime `d`. One can take `u=1` except possibly on Dirichlet lines and the seed. The congruence is in the arithmetic pullback. The marks are chosen before the character decisions. No claim of square marks outside the prescribed finite congruence.

**Labels.** As in QR75 §4 fix the order at every node and compatible real closures **before** assigning marks. Enumerate irreducibles modulo rational associates at their first birth nodes, taking one positive representative `f` each. There are countably many. Distinct births on the same path cannot become associates (old primes and scalar units persist; contractions to old fields are exact). View the seed as a line over ℚ. For `P` or a Dirichlet output `Q=a+mY` use that very representative, called a line label. A different prime born in such a polynomial extension counts as a non-line label. An irreducible new at a node cannot divide a nonzero old element, by persistence and old factoriality. At each ordinary place assign an embedding on the **whole tree**, agreeing on common ancestors. Once assigned, never change that place.

The local requirements everywhere are: `P` a unit, prescribed near 1 at `2,3,5,7`; for a Dirichlet task `Y` integral, `Q` a unit if `a,m` are integral there with at least one a unit; sphere coordinates integral if the evaluated target is integral; on an optional root edge take `x` integral and `y` integral if `q` is a unit and `a` integral. A free line or row needs only a field lift. All these conditions can be imposed down a tail starting at an arbitrary parent embedding: for Dirichlet avoid at most one residue, for a root edge take a generic integral `x`, for a sphere use the four-square local lifting lemma (`LOGIC_LAGRANGE_PID.md`, “Local lifting, including 2”). At a sphere the nonzero target in `ℚ_l` permits a small smooth characteristic-zero neighbourhood; the integral image of four squares contains `ℤ_l` by compactness and ordinary Lagrange. Generic lifts avoid countably many proper algebraic conditions. Different children can be lifted separately.

**Ordinary good places.** For any finite prefix tree and finite lists of protected labels, all sufficiently large `l` admit embeddings making all prefix generators integral, all protected labels units, and every prefix Dirichlet output a unit. Indeed take the joint diagram of the finite tree, adding the children in parent-before-child order over the corresponding ancestor coordinates. On dense opens invert row pivots, root pivots and sphere targets. Each generic fibre is geometrically integral (lines or smooth four-variable quadrics), and the combined open dominates each node; remove also the zeros of the finite unit tests, including `P`. This gives a smooth geometrically integral nonempty open over ℚ, as in QR75 §4 without its auxiliary square cover. Spread out and use Lang–Weil, then lift at a smooth point. Here and below a generic lift in a residue ball gives field embeddings: on an analytic coordinate ball over `ℚ_l` avoid countably many proper algebraic zero sets by Baire. The projections must be dominant for the *characteristic-zero* ambient chart; the specialized residue point itself need not be generic. Continue by the tail rule. The threshold may depend on the whole finite request.

Two special variants of the finite-prefix operation are needed:

**(a) One content place at a non-line birth `f`.** Require `v_l(f)=1` while every already protected label and every line label in the prefix stays a unit. There is a fixed finite Galois number field `L/ℚ` such that this works at every sufficiently large `l` splitting completely in `L`.

**(a1) A smooth closed point on `f=0`.** Work in an algebraically closed characteristic-zero field of infinite transcendence degree. Up to the parent of the birth choose generic coordinates. At birth embed `Frac(A/(f))` over that parent field, possible by the nondivisibility of old elements. For every descendant use the generic field of its quotient by `f`, extending the parent choice; permanence gives the required injections. For every other child outside the subtree use its full generic field over its parent. In these instructions the birth node itself uses the quotient rather than the full field. All choices are possible inside the same large field by extending embeddings, with **no** demand for linear disjointness of special fibres in different children. The kernel at each node is exactly `(f)` in the affected subtree and zero elsewhere. Thus no distinct protected or line label vanishes. At the generic height-one divisor of the birth the ambient ring is smooth and `f` is a local parameter: the UFD is normal, the ground field is perfect, and the reduced prime divisor is generically smooth. At that node the parent is generic and the birth edge is smooth there. Later projections are smooth at the selected points: a surviving pivot for each row, a nonzero coordinate on the sphere even if the target vanishes (the rank-four zero fibre is integral and generically nonzero), and at a root whose pivot vanishes the derivative `2x` is nonzero since the numerator was nonzero modulo that pivot. This last case cannot simply be handled by inverting all root pivots. It includes hypothetical branches that will later be skipped. Other root edges are line charts. Consequently the joint ambient diagram is smooth there with `df≠0`, by smooth base change and composition (one may build the path to the birth first).

These open conditions on `f=0` have a closed point over a number field; take `L` containing its normal closure.

**(a2) Hensel and generic lifting.** Spread this point and the smoothness and unit tests after deleting finitely many primes. At any remaining split `l` the reduced point is rational; smooth lifting with `f` as one parameter permits `f≡l mod l²`. Choose a generic lift inside this **open** ball, not on the exact fibre `f=l`. For dominance here the smooth edge charts on the ambient product suffice: projection along each edge is open locally and dominant on its integral parent chart; equivalently the neighbourhood meets the generic open with all pivots and targets inverted, where the joint diagram has a unique dominating component. More explicitly one may restrict every edge to its relative smooth locus; the resulting diagram is smooth over the root, and in parent-before-child order each step has geometrically integral generic fibre with open image. Its smooth total space is integral (all components dominate the integral base, and the generic fibre is integral). Thus the smooth neighbourhood is on that component.

There is no circular choice of a normalized root pivot. The finitely many associates `f/c′` already occurring as pivots in this prefix vanish on the special divisor; exclude primes of the numerators and denominators of these fixed rational `c′`. Their lifts are nonunits at `l`, and the prefix presentation gives integral `y` anyway. The later normalized pivot `f/(cl)` of the induction below is an `l`-unit, not among these prefix pivots. Root tasks for it and other associates outside the prefix use the tail rule: for integral numerator and unit pivot, integral `x` gives integral `y`. This proves (a).

**(b) One residue place at a line birth `f`.** For a given positive rational `c`, require `f≡−cu mod d` with `d≡−1 mod 4u`. One may choose an ordinary positive `u` and then use arbitrarily large such `d`, preserving all the same unit tests including `f`. Use `f` as free parameter at its birth: `P` itself or `Y=(f−a)/m` on `m≠0`. Over `ℚ(f)` the dense joint open of the ordinary good-place operation is geometrically integral: the earlier nodes remain generic after adjoining this independent parameter, the indicated substitution eliminates the chosen line coordinate, and the remaining charts have geometrically integral generic fibres. Spreading over the parameter line therefore leaves a nonempty smooth geometrically integral fibre with all unit tests off finitely many values. Choose `u` avoiding those at `−cu`. For all sufficiently large `d` Lang–Weil gives the required residue point on this fibre, and Dirichlet allows `d≡−1 mod 4u`. Lift **in the ambient diagram** as above. Fixing `u=1` without checking earlier tests here could collide with a previously protected factor of `f+c`.

**Induction on labels.** Preassign the small places `2,3,5,7` by the local rules. Maintain a finite assigned set and a finite list already serviced, with an ordinary good-place threshold for protecting that list on the unassigned tail (all primes below it have been assigned). To service `f`, enlarge the finite prefix to contain its node and the old list. Compute an existence threshold for good places protecting also `f`. Assign all remaining primes below this threshold, and the next unassigned prime, using the *old* protection; on tail nodes the local rules still hold. Now set

```
                  c = ∏_{l already assigned} l^{v_l(f)} ∈ ℚ_{>0}.
```

For a line birth use (b). The final normalized prime will be `p=f/c`. For another birth fix `L` from (a) first. Take an unassigned sufficiently large `d≡3 (4)` unramified in `L`; at `d` use an ordinary good assignment protecting `f` as well. Let `r` be the nonzero residue of `f/c` there. Take a further unassigned sufficiently large prime `l` splitting in `L` with `l≡−r (d)`. Indeed `L∩ℚ(ζ_d)=ℚ` since every nontrivial subextension on the cyclotomic side ramifies at `d`; use Chebotarev in the compositum with identity on `L`. Use (a) at `l`. The final normalized prime will be `p=f/(cl)`, so its residue at `d` is `−1`. In both cases add `f` to the protected list (all *future* places give valuation zero). The finite exceptional set for `f` has been fully fixed before passing to the next task. This also explains why the sign prescription uses the **content-adjusted** residue rather than the raw generator.

Every ordinary place is eventually assigned. Every fixed nonzero field element is a quotient of products of finitely many labels and rational constants on its path, so has valuation zero almost everywhere. All needed lifts are simultaneous and do not depend on unknown future character decisions. If `p+u` is divisible by `d` at that mark, `(p+u)/d` is in the upper algebra and integral at every mark. This proves (6) in the arithmetic ring.

## 5. Realizing the positive ES side

Use §4 and select the actual path with (R) just as in QR75. Here **no** special initial bit at `P` is requested. In both versions put nontriviality lines at every old prime. In one version take all the usual kernel-root tasks. In the other skip all root tasks at `P` (including its associates), retaining those at every other prime. The extension proof of (R) is unaffected: a skipped task adds no field, and when a root step is taken its pivot functional kills the kernel. Losing the square cover of the seed changes the forced initial bits, not the extension lemma. Ordinary marks of normalized upper primes are units by definition, which is all QR75 §5 uses to compute reciprocity and the supplements.

For clarity, the rational union is factorial by persistence and Bézout by the row tasks. In the arithmetic pullback each normalized prime stays prime (division by it preserves integrality), and ordinary primes are prime by reduction to `𝔽_l`. Every nonzero element factors into normalized upper primes and an ordinary integer, since the remaining scalar is rational integral everywhere. After removing the gcd of a pair, its upper Bézout row can be corrected by a rational multiple of the syzygy: at each of the finitely many places of nonintegrality one pair entry is a unit, giving an integral local row; approximate the corresponding local correction parameters modulo `ℤ_l` by one rational integral elsewhere. This proves arithmetic Bézout and hence external PID by minimizing external factor length in an ideal. The same scalar approximation on a bounded-distance floor approximant gives `IOpen` by Shepherdson's criterion. The Dirichlet prime `a+mY` for coprime final arithmetic inputs has unit values everywhere, so needs **no** content change and `Y` is integral. Positive infinite arithmetic sphere targets have integral witnesses at all places. The rest of `B` follows as in §3. These are the z73–75 pullback arguments, not a local-global inference for ES.

For every infinite prime, (6) gives an actual `(★)` witness

```
              C=(d+1)/(4u),     v=(p+u)/d,     p=4uvC−u−v.
```

Thus `(uvC,pvC,puC)` solves ES. For example when `u=1` and `p≡1 (4)`, the §2.1 certificate from this triple is just `t=v`, `d_ext=4vC−p=v+1`, `r=1`: the square congruence is immediate, and it is `K` that makes it certify a missing residue at `p`. Every positive infinite element has some infinite prime factor by external finite factorization, so scale this triple. For bounded inputs the ring is exactly the ordinary integers. This proves the asserted result on all infinite inputs, and universal `E` **if and only if** ordinary ES holds.

With all root tasks, `F+N` follows as before. With tasks omitted at `P`, the field modulo `P` is regular over `ℚ` in the sense that it acquires no algebraic constants there: it starts at `ℚ`, free lines and rows at the prime are rational extensions, root steps at other pivots likewise, and each sphere fibre is geometrically integral even for zero target. Relative algebraic closure persists in the union. Neither `−1`, `2` nor `−2` has a square root in this field. Since `P` is prime, **no** reply to `M(P,−1,2)` exists. The other primes still pass `F` and `M`. This is a failure of a pure ring search, not just of the extra sign predicate. It also refutes an unguarded inference from any ES triple plus the base to the existence of the collision in (5), even with constants `a=−1,b=2` and `P≡1 (840)`.

## 6. A directed endpoint, also local search

Here is a separate comparison with PPAD and PLS, using `notes/z75/IE1_ES.md` §2. For `h≥3` take the valid vertices

```
       1≤x≤h,  0≤y≤h,  x²−2y²=1,
       S(x,y)=(3x+4y,2x+3y),     T(x,y)=(3x−4y,3y−2x).
```

Keep the forward edge when `S` stays in the box. The origin of the line is `(1,0)`. Every other valid vertex has `y≥2` (no square equals 3), so `3y≥2x` and `3x>4y`, `x<2y`. Thus `T` stays valid, decreases `x` and inverts `S`. These are open ring calculations. Every non-initial vertex has a predecessor, the initial vertex has a successor, and the only other endpoints are exactly the answers to

```
        H(h):  valid (x,y) with 3x+4y>h.
```

The predicate has a usual End-of-Line encoding (relabel the initial vertex zero; use fixed points for absent edges, both maps identity on invalid strings). It is also a PLS search: use cost `h−x` and advance while possible; invalid states have strictly higher cost and reset to `(1,0)`. In ordinary bit complexity this particular instance family is **in FP**, since `x` more than doubles on each advance. Its relevance is the difference between a local transition calculus and the existence of an endpoint, not plausible PPAD-hardness.

In both §5 models `x²−2y²=1` has only ordinary solutions. Indeed base change the upper tower to `k=ℚ(√2)`; its units stay constant. At a line, row, or root step the generic fibre over the extended old field is a polynomial line. At a four-square step total degree on the generic fibre is additive by the integral graded cone of rank four. Thus units and their inverses are constant on the generic fibre. The intersection with the old extended field is the previous algebra: polynomial and monic normal forms, the two row charts, and at a root step `y=(x²−a)/q` with the even/odd normal form prove this before extension; use coefficients in `1,√2` after extension (geometric integrality). Applied to the unit `x+√2y` this forces `x,y∈ℚ` and then integral as ordinary numbers. This argument needs neither Gaussian factoriality nor persistence of a root pivot after this base change. Hence `H` fails at every infinite `h`, proving (4). In particular standard validity of a path presentation does not put its endpoint in a given nonstandard ring.

Conversely `H` does not yield ES over **`IOpen+Bézout`**: the `IW₂` model with `¬ES(P)` in `notes/z80/IE1_SPLIT.md` §§2–6,9 separates the two. Indeed `IW₂` gives `x∈[h+1,7(h+2)]` with the Pell equation. Since the inverse at `x>1` reduces `x` by at least a factor of three, at most three inverse steps reach `x≤h`; the first crossing gives `H(h)`. This is not the common base `B`, nor a simultaneous reverse model for `H+F+N`. The two directional controls in §§3,5 concern **all** the corresponding inputs in the indicated models.

## 7. Bit complexity: what transfers and what does not

Use ordinary polynomial-time search reductions (the decoder must work on **every** valid reply). On standard binary inputs, the three problems of §1 are Jeřábek's [*Integer factoring and modular square roots*, arXiv:1207.5220v3](https://arxiv.org/abs/1207.5220v3), Def. 3.1 and Lemma 3.11, with the trivial `n=1` case removed. The following comparisons use that text, §§2–4 (also `HARDNESS_MAP.md` A5–A8):

* `F` is in PPA (Thm 3.4); `M` is in PPA and PWPP, hence also PPP (Lemma 3.2 and Thm 3.5). (5) uses his square-ratio collision reduction. Under the paper's quadratic GRH, Factoring, `M`, WeakFacRoot and `F` are many-one equivalent (Thm 3.8). This is a conditional comparison on **ordinary** inputs, not an appeal to GRH inside the models. In particular (3) does not preclude the known GRH-relative bit reduction `F ≤ M`.
* `N` is in PPA (Lemma 3.11); for nonsquare odd `n`, finding a Jacobi-negative residue **without** a factor exit is in PPA as well (Thm 3.12). The latter reduces by a polynomial number of adaptive calls to arbitrary ES answers via §2: refine a product list for `n` by every returned split, and whenever two distinct entries share a proper gcd, split them by that gcd (if one divides the other split just the larger). Keep one negative witness for each unchanged certified entry. Length strictly increases on splits and is at most `log₂ n`; only linearly many newly created entries ever require calls. At the end distinct entries are coprime; select one with odd multiplicity and lift its negative witness there, using `1` at the other prime-to-it blocks, by CRT. This refinement is Jeřábek's, not a new factoring algorithm. No ES totality is used to verify any reply transformation. Given ordinary ES, this gives a Turing reduction, and the factor-allowed `N` has the stronger one-query reduction with unchanged modulus. The latter is not just promised-prime QNR. Neither extraction finds an arbitrary split on demand. In particular no claimed `Factoring ≤ ES`.
* `B+E` eliminates the sign call from `F ≤ M+N`, but gives no `M` answer. In the bit model small-character bounds already supply that sign or a factor relative to quadratic GRH (a perfect square is trivial); see the same paper, Thms 2.5 and 3.8 and the Dirichlet GRH status in `STATUS.md` §1B. Thus the absence of an internal endpoint or collision is not a bit lower bound. Conversely none of the arithmetical axioms of `B` says that an arbitrary bit circuit computes a total map in that ring. A standard reduction allowed to call unrelated FP routines, use long bounded recursions or a full TFNP class is **not** refuted by these models.

**Guard removal in the bit model.** There is no need to identify polynomial-time primality with a supplied split. Let `G(n)` allow a proper factor or an actual ES triple (`n≥2`). Then for each of PPA, PPAD and PLS,

```
           E-search belongs to the class  iff  G-search does.        (7)
```

Ordinary solvability at primes is equivalent to ES by scaling. More constructively, if a `G` reply splits `n`, continue on the smaller factor and finally scale any triple back. The next input is at most the square root, so at most `1+⌈log₂ log₂ n⌉` calls suffice. This is a Turing reduction, **not** a many-one reduction to one `G` input. The Turing-closure argument is standard, **not new**: in particular `FP^PPA=PPA` is Buss–Johnson, as cited in Jeřábek Thm 2.1 (that displayed theorem is specifically for PPA). We give the direct endpoint and local-search compilations to specify the use of closure in (7), not as new closure theorems.

For PPA or PPAD take a circuit graph for a `G` query, with a distinguished degree-one vertex and degree at most two, in PPAD with distinguished source and indegree/outdegree at most one. A nondistinguished endpoint decodes to a valid answer. Use reciprocal edges only, retaining the usual source convention. Create a fresh copy indexed by the **full transcript of previous endpoints** for each continuation. When a nondistinguished endpoint decodes to a split, connect it to the distinguished endpoint of its child. In the directed case orient the child normally if the parent endpoint is a sink, reverse it if the parent endpoint is a source, using the parent's orientation in the assembled graph. Thus the two endpoints disappear, no degree bound breaks, and the sole distinguished endpoint remaining is the root's. The checks are local in polynomial bit time: scan the transcript, verify each endpoint and its decoding and compute orientations in order; an invalid transcript gives isolated vertices. The child knows its exact parent vertex; different parent endpoints never share a child. Every remaining nondistinguished endpoint scales a genuine answer. Standard endpoint graph presentations may also start from predecessor/successor circuits by deleting inconsistent arcs: a new nontrivial endpoint witnesses a failed reciprocal check; for PPA one can use the equivalent distinguished-leaf presentation directly. For PLS represent a state by the verified sequence of previous local optima leading to splits and the current search state. Use descending equal-sized cost blocks by remaining call depth, larger than every query cost range, advancing to the next start when the current local optimum decodes to a split. Invalid transcripts reset from above all blocks. The only final local optima give triples. For fixed polynomial reductions all block and transcript lengths are polynomial in the original **bit length**. The reverse directions just ignore the factor option. No analogous adaptive-closure assertion for PPP is used.

**Proof complexity.** A `U` proof of ES in the sense of z105 would in particular yield a bit-PLS reduction on ordinary integers: specialize its one fixed code, compute each neighbor test in polynomial bit time, and use the explicit cost on the box. For input bit length `b` the state and cost have `O(b)` bits. Even the arithmetic circuits for evaluating one move are fixed-size in the *number of arithmetic operations*. This implication is one-way: running descent can cost `2^{O(b)}`, and a general bit-PLS reduction supplies neither such a code nor universal ring validity. The `T¹₂` witnessing comparison in `data/z105/xreview/PRIORITY.md` and `Z58_LOGIC.md` §3 is separate. A proof merely that a positive triple is short, or even an FP algorithm under the assumption of standard truth, gives no such universal induction proof.

## 8. Checks and limits

```
ulimit -v 900000
timeout 90 uv run --offline --no-project python -B scripts/z108_complex.py
```

`data/z108/complex/check.txt`: one lane, standard library only, **EVIDENCE**. Exhaust all sorted triples for odd `3≤n≤501` via `(ky−nx)(kz−nx)=(nx)²` for `k=4x−n>0`. Among inputs `1 mod 4` there were 1,057 type-I exits, 518 type-II exits and 13,327 factor exits. One answer per z58 screen entry (not disjoint lists), and all collisions in (5) with the sign promises for odd `5≤n≤57`, including 36,588 unit same-tag and 24,261 nonunit collisions. Opus reproduced the author script's output byte for byte and separately checked the decoder for all `n≡1 (4)` from 5 through 1001, plus selected other finite tests (`8bfe9acda`, report §3 and `data/z108/xreview/REVIEW_COMPLEX_OPUS_replay.{py,txt}`). This is not an independent rerun of every enumeration or a test of a nonstandard model.

**What remains.** (2)–(4) rule out an equivalence **in these bases** with the named searches; they are not independence from bounded arithmetic. A stronger possible reverse direction would have to bypass, for example, the model with ES at every infinite input (universal ES if true in ℕ) and `J`-signs but the explicit collision absent at one prime. A bit reduction could bypass it; forcing such a reduction to be correct only by the listed ring laws cannot. In the other direction the full arithmetic square-root and nonresidue supplies coexist with an ES-failing prime. Neither direction has replaced the actual tied divisor condition by a standard TFNP principle.

## 9. R2: bounded genus, even with a prescribed negative letter

**Scope.** The contribution is the joint package of clauses 1–3, including global (GT) and the prescribed-letter levels. Clause 1 alone is the earlier interval result in the weaker line/row base (`LOGIC_PID_INTERVAL_AUDIT.md`); the underlying full-QR/TS model construction is z76. Neither interval placement nor the original PID or character construction is claimed new.

**Theorem (PROVED relative to QR75 §§2–5, `notes/z75/BCM4_PUSH2.md` §5, `notes/z76/QR_TS_BCM.md` §§1–3 for the simultaneous TS, `LOGIC_PID_INTERVAL_AUDIT.md` §§1–3 for the interval precedent, and Pollack Thm 1).** There is **one** countable external PID satisfying `B+F+N` and TS (two squares at all primes `1 mod 4`) with all these properties:

1. In every interval `(a,a+b)` with `a≥1` and `b` positive infinite, and in every ordinary primitive unit-square class `r mod M`, there is an ES-failing infinite prime `P` of that class. In particular **eventual ES fails**.
2. **Every** prime `p≡1 (4)` passes the bounded genus search, strengthened to

```
    d,t primes,   0<d<p,   p+d=4tu,   u>0,    r²≡−t (d).        (GT)
```

   For an infinite `p`, inside **every** `(l,l+h)⊆(0,p)` with nonnegative ring endpoint `l` and positive infinite length `h`, `d` may be taken there and `t,u` both infinite primes. Indeed `h < t³ < 8h` is possible. There is also the following prescribed-letter version.
3. For any infinite prime `p≡1 (4)` and any given positive `t` with `J(t,p)=−1`, in every such interval with `h/t` infinite we can take a prime `d` there, an infinite prime `u` and the indicated root, with this very `t` (primality of `t` not required). For the selected level, put `x=(p+d)/4`. **No finite product of the positive prime factors of `px` and ordinary positive primes, with arbitrary signed ordinary integer exponents, is `−1 mod d`.** In particular **no ES triple at `p` has `x` as a denominator**. The externally generated group misses `−1`, while `−1` is in the image of the letters modulo squares. It is not a statement about powers with exponents coded by nonstandard integers. When `t` is prime, `t,u` at this level are multiplicatively independent mod `d` for standard exponents.

The intervals in 1 and 2–3 are externally quantified over ring endpoints with the stated growth, not assertions about prime gaps in ℕ. In 2 and 3, `d` is chosen as part of the output. We do **not** prescribe `d` in addition to `t`. To make (GT) a polynomially balanced search on ordinary binary inputs `n≡1 (4)`, `n>1`, allow a proper factor as usual and reduce the root; primality checks there are polynomial time. This formulation is a stronger test than the output of the ES decoder in §2.1: that decoder **does not** claim primality of either `d` or `t`.

### 9.1. The two extra line operations

Use the square-marked construction of §3 with **nontrivial** characters and full kernel-root scheduling, not §4's changed seed. Initially ignore TS. Insert the following free polynomial edges as additional fair labels, acting on the ordered rational stages. All intervals and positivity tests are in that order. Free variables put at a desired position have the form `L+Wz` in an ordered extension, with `L,W` in the old real closure, `W` positive infinite and `1<z<2` of fresh transcendental residue over its natural residue field. Only the free variable is adjoined to the algebra. The leading coefficient of any nonconstant old-ring polynomial of degree `j` after substitution is `lc·W^j` in `z`, infinite since nonzero old algebra elements are not infinitesimal. Normalize by the largest coefficient magnitude; fresh residue prevents cancellation. Thus the variable is transcendental over the old field and the bounded subring stays ℚ, even for centres involving division. This is the interval argument of `LOGIC_PID_INTERVAL_AUDIT.md` §1. The line itself has all the usual algebraic permanence and vertical extension properties. Schedule the following, including repeated labels after new parameters become available:

* **Square-mark lines.** At every eligible `a,b` in a stage and every indicated standard class, insert `P=a+√b z` and require that `P` be a square unit at every ordinary mark, in the chosen class at the divisors of `M`. The order puts it strictly in the interval. This is not a square root in the ordered algebra. Do not prescribe its new horizontal character.
* **Negative-letter lines.** At every old positive upper prime `p` and every positive infinite `h` in a stage, insert `t=h^{1/3}z`, requiring `t` a unit at every mark. Extend the old vertical bit by `χ_p(t)=1` at that step; this is free by the `t`-valuation in `κ_p(t)` and QR75 §2. In particular `t` is an arithmetic prime, negative in character at a normalized `p`. No prescription that its own character be arbitrary is made.
* **Level lines.** For every old positive upper prime `p`, every old positive `t` coprime to `p` in the stage, and every `l≥0`, `h>0`, `l+h≤p`, `h/t` infinite, insert

```
           u=(p+l)/(4t) + √(h/t) z,            d=4tu−p.
```

   Now `l<d=l+4√(ht)z<l+h`. Both `u` and `d` are positive infinite. `u` is a free prime; `d` is a primitive linear polynomial in `u` over the old UFD, hence prime. They are nonassociate. Require `u` to be a unit at all marks, and `d` a unit wherever `p` is a unit and `t` integral. This is a polynomial extension, not localization at `t`. For arithmetic inputs as in 3 all these unit requirements apply.

The last two operations may be separate even in case 2: choose `t` from the first and subsequently ask for `u` at the same `p,l,h`. They remain eligible (`h/t` infinite). There is no need to identify the normalized associate in advance: run the requests for **all** eligible associates. At final arithmetic inputs every common finite stage containing them sees the required upper primality and coprimality. Indeed a nonstandard arithmetic prime is a normalized upper prime, and the final factorization and permanence preclude a proper earlier factorization; `J(t,p)=−1` excludes `p|t`. If both are already in the arithmetic ring, division by a normalized upper prime preserves integrality. The tests of order, size and primality for the *task list* use no later mark choices.

**Simultaneous marks.** Repeat QR75 §4's finite, branching prefix diagrams. At each new square-mark line use a fresh auxiliary parameter `Z`, mapping to `P=Z²` with `Z≠0`, instead of the free parameter `P`. This is a dominant parametrization of a free line, not base change by a square root of an existing function. Take old opens and invert all requested unit tests including `t` on a negative-letter line and `u,d` on a level line. Each is a nonzero function on the new generic line. Each projection to the child remains dominant; the rest of the finite joint diagram has geometrically integral generic fibres on dense opens as in QR75. For each fixed finite prefix include in its finite exceptional set the primes of the finitely many prescribed moduli there, so they are treated before the corresponding constraint by a **shorter** prefix and its tail. Thus the lengths can still grow off finite sets. At a tail choose a transcendental lift in the required square-unit cylinder for `P` (ordinary unit squares at every prime power of `M` suffice, including at 2). For `t` take a generic unit. For `u` choose a unit: at any odd place where `p` is a unit and `t` integral, at most one nonzero residue for `u` is forbidden, and at 2 none is forbidden. At a nonintegral `t` or nonunit `p` only the `u` requirement applies. Thus the choices work also on hypothetical branches at unnormalized inputs. Genericity, finite support and integrality follow by the same prefix and tail proof as in §3. Only afterwards choose the path. Prescriptions on old bits at fresh lines are allowed for the already chosen marks by (R). Subsequent steps preserve old bits.

**Including TS in the same model.** Alternatively use the full QR+TS construction of `notes/z76/QR_TS_BCM.md` §§1–3 from the start, with these same extra labels. Here and only here we also rely on its circle control lemma, Gaussian normalization, and uniform duplicated finite-prefix argument, not on the BCM chapters. A free line is polynomial after Gaussian extension and preserves both factoriality and the units; no Gaussian primality assumption on `d` is needed. The extra lines use the ordinary vertical freedom at line steps, not at a circle. The finite prefix duplication for circle histories is unchanged: insert the indicated lines, or free auxiliary `Z` for a square mark, above each relevant local copy. Every copy has the nonzero unit tests on a dense open. The isomorphism over the algebraic closure absorbing the circle rotations by square roots on the auxiliary torus variables fixes all node coordinates, so the additional tests and all downstream expressions correspond under that isomorphism. The same uniform good-prime argument therefore applies. Tail choices work over **each** already chosen local parent, since they only need the one local valuation test just given. On actual circle steps the z76 functional correction extends old characters and cannot alter the chosen bit on an old class. Its skip for the Gaussian-killed class is discharged by TS as in that source. This gives `B+F+N+TS`; if omitting the z76 inputs all the claims except TS follow already by QR75.

### 9.2. Why simultaneous success and failure are possible

**Failure at every marked line.** Given a hypothetical positive triple at a marked `P`, first descend through the finitely many later edges to `A[P]`, where `A` is the stage just before its birth. Then view each earlier edge `A₀→A₁` over the independent indeterminate `P`, that is, `A₀[P]→A₁[P]`. This reorders only the algebra, not the order on the field. The positive reciprocal descent applies unchanged with generic base field `Frac(A₀)(P)`: lines, rows and root edges have polynomial generic fibre; spheres and TS circles have additive degree by their integral graded cones (the two-variable quadratic stays irreducible over this **ordered** field). In each case taking the degree valuation at infinity leaves precisely the reciprocals of constant-fibre denominators. They already sum to `4/P`, hence positivity in the original order excludes all omitted terms. Contraction to `A₀[P]` follows coefficientwise from `A₁∩Frac(A₀)=A₀`, since a polynomial in the transcendental `P` over `Frac(A₁)` lying in `Frac(A₀)(P)` has all coefficients in `Frac(A₀)`. See `LOGIC_LAGRANGE_PID.md` and QR75 §3 for the unextended fibre proofs. We therefore end at `ℚ[P]`. At its own square-unit marks integrality then implies polynomial solvability on a primitive ordinary square class. This is impossible by `LOGIC_SPLIT_SQUARE_TEST.md` (CRT odd-square specialization avoiding the nonzero constant terms and the strict-type obstruction). No simultaneous specialization of other marks, sphere points or inequalities defining the interval is involved. Fairness and the definition of the arithmetic pullback give clause 1.

**Genus.** At an infinite `p≡1 (4)`, use the level line for the chosen or supplied negative `t`. Its `d` is a normalized arithmetic prime, `d≡3 (4)`, `d≡−p (4t)`. By (1), `J(t,d)=−1`, hence `J(−t,d)=1`. By `F` this gives a root at `d`. For ordinary `p`, Pollack Thm 1 (`sources/pollack_jnt2018_least_nonresidue_mod4.pdf`, p. 1) gives a prime `d<p`, `d≡3 (4)`, with `(d/p)=−1`. By reciprocity `x=(p+d)/4` has `(x/d)=−1`. Choose a prime factor `t` of `x` of negative symbol at `d`. Then `−t` is square mod `d` as required. This proves clause 2 including small inputs (where `u=1` is allowed).

**The budget miss is algebraic.** At the line `u`, the old fraction field embeds in the residue fraction field at `d` by substitution `u=p/(4t)`. This embedding persists: old rational-side primes stay prime and their residue fields inject under every later edge, and the final arithmetic quotient at the normalized `d` identifies with the corresponding upper quotient. Every prime factor of `t` in the arithmetic PID belongs to the old upper algebra: factor in that UFD, then normalize by rational scalars and include possible ordinary primes. Each positive factor, `p`, `u` and every ordinary positive prime has positive image in the **old ordered field** under this substitution. In particular `2` is allowed whether or not `2|px`. No ordinary finite product with signed exponents can equal `−1` there; injection preserves this even though the larger residue field need not be orderable. If `t` is prime, the relation `t^a u^b=1` for ordinary signed exponents gives `t^{a−b}(p/4)^b=1` in the old field. The `p`-valuation gives `b=0`, then `a=0`. This proves the group assertion in clause 3. The analogue with an externally generated group in a finite prime field would be false: there a nonsquare already generates a subgroup containing `−1` when `d≡3 (4)`.

**Window corollary (R2-1).** Since `0<x<p`, any ES triple containing `x` would have one of the two shapes in §2, with `x` a unit mod `p`. With two multiples, `ab|x` and `a/b≡−1 (d)` since `d|a+b`. With one multiple, take `x=ack` in that notation. Then `dd′=p²+4ck²` gives `p²/(4ck²)≡−1 (d)` with `c,k|x`. Both are forbidden products: the external PID gives ordinary finite factorizations, and the second product can use `2` even when `x` is odd. This excludes just that selected denominator, not other levels.

### 9.3. Short quantitative schemes and limits

* For a large enough fixed ordinary integer `L`, the following **prescribed-input** search is total both in ℕ and in this model: given a prime `p≡1 (4)` above a fixed ordinary threshold and `t>0`, `J(t,p)=−1`, `t^L≤p`, produce prime `d<p` and the other witnesses of clause 3 (no primality of `u` or budget miss required). In ℕ take the least prime `d≡−p (4t)` by Linnik, `d≪ (4t)^{L₀}` for an absolute `L₀<L`, and use quadratic reciprocity. In the model use `(0,p)` at infinite primes. As usual one may allow a proper factor of the input instead of testing primality. The universal implication from this supply to eventual ES fails over `B+F+N+TS`.
* Relative to quadratic GRH, for **each** fixed ordinary `j≥1`, there is an ordinary threshold beyond which clause 2 with `t^j,d^j < p` (no condition on `u` except positivity) holds both in ℕ and the model. In ℕ use a prime negative `t≪log²p` by Jeřábek Thm 2.5 and factorization, then Linnik as above. At infinite primes use `h=⌊p^{1/(2j)}⌋`, available by `IOpen`, and the cube-root height rule inside `(0,h)`. The model statements hold simultaneously for every standard `j`; there is no internal exponentiation or effective coding conclusion.
* F1–F4 as in §0: (GT) on a prime does not demand a sign at a square; on composites allow a proper factor. It is weaker in the relevant respect than full payment even at a fixed **4** window. No inference to `8`, C-even, or a zero-free restricted line. This is an obstruction over a specified arithmetic base, not an ordinary disproof. There is no BCM, no `IE₁` and no logarithmic-height assertion inside this PID.
