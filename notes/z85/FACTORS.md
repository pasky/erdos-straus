## §0
Result: ES holds for **every** `n=m²−11`, `m≥4`, by a finite menu of polynomial identities in m on classes mod 40 (adjacent Type I windows in the hard case), although no finite polynomial menu can keep `k=o(m)` throughout this quadratic family.            Label: PROVED (elementary for existence; reciprocity for the menu bound and twist test, internal `MENU_STERILITY` Thm A for the Y10-S application); CONDITIONAL on Schinzel H only for §3's prime statement; CERTIFIED spot checks §5
Scope: Also infinitely many restricted quadratic pencils (§1), another thin-family result (cf. `notes/z80/PROTH_CORE.md` Thm 5), not ES in general. No infinitude of prime values claimed unconditionally. The polynomial lower bound is not a lower bound on the actual first hit. §4 concerns a conjecture in an old note, not a quoted master-file result.
Review: cross-model (`data/z85/xreview/REVIEW_FACTORS_OPUS.md`, Claude Opus, ACCEPT-WITH-FIXES on 9172231d0; fixes applied, explicit j=11 ET tuples added after review)
Triage: RECORD-minor (thin family); BARRIER-SCOPED (§2); METHOD-CX (§4)
STATUS delta: Optional clause in existing §1C bullet: “PROVED (elementary, Opus-reviewed; z85 `FACTORS` §1, cf. z80 `PROTH_CORE` Thm 5): `m²−11` for every `m≥4`; also `m²−a²−2` for `a≡3 (8)`, `m>0`, `m≡2 (4)`, `a²+1 | m`.”

# One parity bit between two actual divisor boxes

This is another example of polynomial identities on a thin family, not a general forcing mechanism. `notes/z80/PROTH_CORE.md` Thm 5 already gives quadratic pencils `k(z²−1)+1` with profinite unit-square limits; see also `MENU_STERILITY.md` Thms B–C for a thin family through a sterile point and `NEAR_SQUARE.md` §3 for escaping polynomial families below squares. The restriction in `FRONTIER.md` §4 item 16 applies here too. The carry below is a congruence split: both odd parts divide and `m mod 8` decides which window supplies the last factor 2. Compare the tests of `notes/z84/SUMPROD_EXPAND.md` §§1,4A and the distinction between direct hits and universal lifts in `notes/z84/BUDGET_MULTI.md` §3. The single-row decoding is classical (on the prime rows of A it is also a slot in `DEDEKIND_ES.md` §1, after reversal: `u=d`, `v=k`, `t=(h+1)/d`, `4|tv−1`). No external priority check.

## 1. Two factorizations and a carry (PROVED)

Write `x_k=(n+k)/4`. If `d | x_k` and `k | n+d`, with all variables positive integers, the divisors `n,d` of `nx_k` are opposite mod `k`. For `h=(n+d)/k` the triple is

    x_k, h x_k, h n x_k/d.                                      (1)

Indeed the last two reciprocals sum to `k/(nx_k)`. For a prime `n` and `x_k,h<n`, this is Type I.

**Carry rule.** Suppose `n≡1 (4)`. For each of two positive `k_i≡3 (4)` let `s_i` be odd positive with

    k_i | n+2s_i,       s_i | n+k_i.

If `k_1−k_2≡4 (8)`, one and only one of these rows gives (1) with `d=2s_i`. Indeed `s_i | x_{k_i}` on both rows. Their difference in x is odd, so precisely one of the two divisibilities doubles. This is not a claim that the other row has no hit of a different sort.

**Theorem A.** Let `a≡3 (8)` be an integer (either sign), `r=a²+1`, and let `m>0` satisfy `r|m`, `m≡2 (4)`. Put `n=m²−a²−2`. Then ES(n) holds, in fact with (1) as follows:

| `m mod 8` | `k` | `d` | `h` |
|---|---|---|---|
|2|`m−a`|2|`m+a`|
|6|`m+1`|`r`|`m−1`|

*Proof.* `|a|≥3`, `m≥r≥10`, `n≥m²−m−1>(m−1)²`. In particular `m=⌈√n⌉` and the displayed `k` are positive, below `n`, and `3 mod 4`; both `h` are positive and below `n`. Use the simultaneous exact factorizations

    n+2 = (m−a)(m+a),          n+r = (m+1)(m−1).

The first odd-part obligation is empty. The second holds because `n+m+1=m(m+1)−r` is a multiple of `r` and `r/2` is odd. The difference in the two x values is `(1+a)/4`, odd. Since `n≡1 (8)`, the winner has `k≡7 (8)`, giving the table. Both windows are coprime to `n`: `gcd(m−a,n)=gcd(m−a,2)=1`, `gcd(m+1,n)=gcd(m+1,r)=1`. No sharing of prime factors of `x_k` is used. ∎

The larger `k` is at most `m+√(m−1)`. To recognize the family there is no search: test if `m²−n−2` is a square with one root `3 mod 8`, then test the two conditions on `m`. The actual costs of extending this approach to all primes are visible here: an arbitrary input need not have this square difference, let alone the odd-part divisibility.

**Theorem B.** Every `n=m²−11`, integer `m≥4`, satisfies ES. This existence assertion is also Lean-checked (`lean/ES/ES/BelowEleven.lean`, `ESBelowEleven.belowEleven`, axioms `propext, Classical.choice, Quot.sound`; not the menu lower bound, prime claims or twist test). If `n` is a prime in the Mordell classes, then **one of the consecutive integers**

    x_{m−3} = (m²+m−14)/4,          x_{m+1} = x_{m−3}+1

works, with `d=2` and `d=10` respectively. The same holds whenever `m≡10 (20)`, regardless of primality.

*Proof.* If `m` is odd, `n` is even, so scale ES(2); if `5|n`, scale ES(5). Here `4/2=1+1/2+1/2` and `4/5=1/2+1/4+1/20`, and a multiple is handled by multiplying the three denominators by the same integer. For `4|m`, `n≡5 (8)`, so `x_3` is even and `x_3,nx_3,nx_3/2` work. Now `m≡2 (4)` and `n≡1 (8)`. Modulo 5, `n=m²−1` is 0, 3 or 4. In case 3 use `k=(n+2)/5≡7 (8)` and (1) with `d=2`, since `x_k` is even. In case 4 we have `5|m`, so use A at `a=3`. Only this last case is possible for a Mordell prime (`1 mod 8`, square unit mod 5). ∎

Thus B is a finite menu of polynomial triples in m on residue classes mod 40, including the scaling branches. On `m≡10,30 (40)` respectively the selected windows are `m−3,m+1`. The following examples show only that neither of these two windows by itself works throughout both classes: `8089=90²−11` and `260089=510²−11` are both primes `529 mod 840`; they require opposite choices **even allowing the entire `D(nx)` in the rival window** (§5). The prime at 8089 hits at 87, misses at 91; the prime at 260089 misses at 507, hits at 511. No claim that these are the first hits.

**Why not a finite ET cover in n?** Each fixed `a` gives a quadratic pencil `m=r(2t+1)`, `t≥0`, irreducible since `a²+2` lies strictly between consecutive squares. Each pencil has a profinite limit at which `n` is a unit square at every prime. At 2 all the values are `1 mod 8`. At odd `ℓ|r`, `−1` is a square and `n≡−1`. At other odd primes, `m` is freely variable. For `ℓ≥5` choose `w` nonzero mod `ℓ` with `w²≠a²+2`, and set `m=(w+(a²+2)/w)/2` in the field; the difference of the two terms, halved, gives a nonzero square root of `n`. At 3, `a²+2` is 0 or 2, so the same choice works. Lift the unit squares by Hensel and use CRT. Hence no finite union of congruence rows excluding odd squares covers the pencil (as for ET polynomial rows in `n`, `MENU_STERILITY.md` Thm A, linear case). No such restriction applies to identities in `m` itself. For the main pencil there is a stronger distinction.

## 2. A moving gap is necessary for polynomial menus (PROVED)

**Theorem C.** On `m≡10 (20)`, `n=m²−11`, no finite menu of triples of rational-coefficient polynomials **in m**, giving positive integral ES denominators on their respective arithmetic progressions for all sufficiently large arguments, can cover with `k=4 min(x,y,z)−n=o(m)`. Even with arbitrary row selection, on an entire subprogression any such finite menu needs `k≥c m` for some menu-dependent `c>0`, or fails. Thus the growth order in B is optimal in this sense. This does **not** concern the order of the true minimum gap `g(p)`.

*Proof.* Use the following profinite `m_*`, component by component:

    m_2 = 2 or 6,     m_5 = 0,      m_ℓ = 6 at every other odd prime.

Both choices at 2 are in the closure of the progression. The values of `n` are unit squares everywhere (`25` away from 2 and 5, `−11≡4 mod 5`, and `1 mod 8` at 2).

Fix `k>0`, `k≡3 (4)`, and write `ε(b)=(b/k)` (Jacobi symbol). Close enough to `m_*` we have `gcd(n,k)=1`, `ε(n)=ε(x_k)=+1`. For any **fixed finite** list of primes, by approaching `m_*` also at those primes, every listed `ℓ` that divides `n x_k` must have `ε(ℓ)=+1`. Indeed it cannot divide `n`; at odd `ℓ|x_k` use `ε(ℓ)=(−k/ℓ)=(n/ℓ)=+1`, and at 2 use `k≡7 (8)` if `x_k` is even. This is the character transfer of `SUMPROD_EXPAND` §2. All proximity requirements here and below are finite congruences.

In addition, **each nonconstant irreducible polynomial factor** of `n x_k` can be normalized to a polynomial integral-valued on the progression with positive leading coefficient and `ε=+1` on this neighbourhood. For `n` and irreducible `x_k` this was just seen. A split requires `11−k` to be a nonnegative square, so there are only:

* `k=7`: `x_7=(m/2−1)(m/2+1)`; the factors are 2 and 4 mod 7 at the chosen point;
* `k=11`: `x_{11}=(m/2)²`; `m/2≡3 mod 11` is a square.

In all cases the normalized factors, including multiplicities, multiply to **exactly** `nx_k`, with no residual rational scalar. Thus if `ℓ∤nx_k` they are all ℓ-adic units at this argument.

Now consider a constant-gap row, sorting the polynomials once for large m. It has `x=x_k` identically and

    (ky−nx)(kz−nx) = (nx)²

identically by the ES equation on its infinite progression. Both left factors are positive there. Unique factorization in `ℚ[m]` writes `ky−nx` as a positive rational constant times a product, with multiplicity, of the normalized factors above. Include every prime in that constant in the fixed list. At a large admissible m sufficiently close to `m_*`, a prime in this constant must divide `nx`: otherwise the normalized factors are units at that prime and the positive integer `ky−nx` is also a unit there by the product identity, impossible. Thus the constant too is a unit of sign `+1` mod `k`. This contradicts `ky−nx≡−nx` since `ε(−1)=−1`. The argument needs no primality of `n`.

Intersect the finitely many neighbourhoods for constant rows. Every remaining valid row has eventually positive nonconstant polynomial gap, hence gap at least `c m` for a common positive c. ∎

## 3. Actual early windows on these pencils (CONDITIONAL only here)

A miss at positive k means no ES solution with least denominator `x_k=(p+k)/4`. We exclude even a solution with that denominator in any slot, by ruling out opposite divisors of `p x_k` modulo k (`SUMPROD_EXPAND` Lemma 2).

**Theorem D (Schinzel H).** For every fixed `K≥11`, in **each** branch `m≡10 (20)`, `m≡2` or `6 (8)`, there are infinitely many primes `p=m²−11` in the Mordell classes for which every `k≤K`, `k≡3 (4)` misses, yet the adjacent-window rule B works. In particular both pencils have unbounded finite `g(p)` under H. This is not deduced just from noncoverage by polynomial templates.

*Proof.* Form the list of distinct irreducibles from §2 for all these `k`: `n`, the irreducible quadratics `x_k`, and the three linears `m/2, m/2±1`. They are pairwise nonassociate over `ℚ`. Take a finite set S of all primes through a bound exceeding `K`, 11 and twice the list length. At each prime of S choose `m` sufficiently close to `m_*` to ensure all signs in §2, `m≡10 (20)` and the selected mod-8 branch, but not a local zero of any listed polynomial (nonzero polynomials have finitely many roots). In particular `n` is a unit throughout S. Pass to a still smaller progression `m=b+Lt` by CRT, `L` supported exactly on S, fixing all valuations of all listed polynomials at S. Take the exponents in L large enough that for each polynomial `P` the polynomial

    P(b+Lt) / ∏_{ℓ∈S} ℓ^{v_ℓ(P(b))}

has integral coefficients and is constant nonzero modulo each `ℓ∈S` (clear the possible powers of 2 in the coefficients first). The removed prime factors all have positive sign at every window using P. The normalized polynomials remain irreducible, with positive leading coefficients; outside S their product is not identically zero as a function mod any prime, since the total degree is smaller than the prime and the leading coefficients are units. Thus H applies. Take t sufficiently large that every prime value exceeds every element of S. The factor removed from `n` is 1. At the resulting large primes every remaining prime factor of each `x_k` has positive sign, since **each** P already had positive sign and its stripped part is now a single prime. The factor `p` has positive sign too. Hence every divisor of `p x_k` has positive sign and no pair is opposite; this excludes every split by `SUMPROD_EXPAND` Lemma 2. CRT at 2,3,5,7 gives `p≡529 (840)`. B supplies the indicated later hit. ∎

The two exceptional split polynomials are why a simultaneous-primality argument directly on all `x_k` would be invalid. Compare the varying-centre prefix in `SUMPROD_EXPAND` Prop D, which needs only Dickson. Here the centre itself is a prescribed quadratic and the moving hit is forced without the hypothesis.

## 4. How to select a shift below the square (PROVED)

For orientation, `NEAR_SQUARE.md` Thm 3.4 uses local unit squares of `m−√j` to bar polynomial covers for `n=m²−j`. The larger twisted obstruction of `MENU_STERILITY.md` Thm A gives the following elementary selection test. It suggested looking at 11 rather than just trying small offsets. **Absence** of this obstruction is not an existence proof; §1 does that separately.

**Lemma.** Let `j>0` be nonsquare. The twisted obstruction `Ster(m²−j)` of `MENU_STERILITY` is nonempty iff there is a positive squarefree integer `d` with these properties (`e_ℓ=v_ℓ(j)`):

1. Every odd prime of d has odd `e_ℓ`. For `ℓ=3,5` not dividing j require `j≠d² mod ℓ`.
2. If j is odd require `j≡3 (4)` and d odd. If j is even require `e_2≥3` and `v₂(d)` congruent to `1` or `e_2−1` mod 2.

*Proof.* Put `F=ℚ(√j)`. In the definition of Ster, `γ` is totally positive and `γ(m−√j)` is locally square everywhere finite, with `m²−j` a unit everywhere. Thus `Nγ` has even valuation at every rational prime and is a positive rational square `z²`. Since `(γ+z)²=γ(Tr γ+2z)`, we can take γ positive rational modulo global squares in F. Take some positive squarefree d representing `2/γ` modulo rational squares for this choice of rational γ. Its class can change by j when the representative of γ changes, since `ℚ^×∩F^{×2}=ℚ^{×2}∪jℚ^{×2}` (expand a square). Locally the condition is precisely

    w∈d ℚ_ℓ^{×2},     m=(w+j/w)/2 integral,    (w−j/w)/2 a unit.

Indeed in `(A+B√j)²=γ(m−√j)` we have `2AB=−γ`, `w=2A²/γ`; conversely `m−√j=(w−√j)²/(2w)` gives the claim, also in split algebras. For `w∈d ℚ_ℓ^{×2}` the scalar `γ/(2w)` is a rational local square. If one instead starts with this scalar in `j ℚ_ℓ^{×2}`, swapping `w↔j/w` makes it a rational local square without changing m or the unit condition. For sufficiency choose `γ=2/d`. At odd ℓ the two numbers `w,j/w` must be integral with unit difference. If `e_ℓ>0`, the valuations are 0 and `e_ℓ` in either order. If `e_ℓ=0` we need a unit w with `w²≠j mod ℓ`, possible for `ℓ≥7` by varying a fourth power, and exactly the displayed test at 3 and 5. At 2 the numbers are integral with difference of valuation one, since they are `m` plus and minus a unit. For odd j they are odd, requiring and sufficing that `j≡3 (4)`; otherwise one has valuation 1 and the other strictly larger. The valuation choices are independent: scale d locally by even powers of ℓ and, for the unit choices, by squares of local units. The resulting `m²−j` at 2 is automatically `1 mod 8`. ∎

**Untwisted test.** For every nonsquare `j≡2,3 (4)`, `Z_K⁺` is empty: removing square factors from j only removes an odd square, so the quadratic integer basis gives `O_F⊗ℤ₂=ℤ₂[√j]`. The coefficient of `√j` in any integral square is even, unlike that of `m−√j`.

**At j=11 (PROVED).** The twisted test also fails: d can only be 1 or 11, both failing at 5. In fact the reverse inclusion of Y10-S holds here. There is no integer point `m²=12`, and every profinite m with `n=m²−11` a unit and `n≡1 (4)` lies in the closure of a polynomial family in the **six-coordinate** sense of `NEAR_SQUARE.md` §2. Indeed m is even and `5∤n`, so neither scaling branch of B is needed. Use its classes mod 40:

* For `4|m` take Type II `(a,b,c,d,e,f)=(1,2,1,D,3,4D−1)` with `D=(n+3)/8`. Then `8D=n+3`, `ce=3` and `3(4D−1)=n+4D`.
* Otherwise write `q` for the divisor called d in (1). For `n≡3 (5)` use `(q,k,h)=(2,(n+2)/5,5)`; for `n≡4 (5)` use the two rows of A at `a=3`. Take Type I

      (a,b,c,d,e,f) = (1,h,q,(n+k)/(4q),(h+1)/q,k).

  Here `q|x_k` by B and `q|h+1` since the three quotients `(h+1)/q` are `3,(m+4)/2,m/10` respectively. The identity `kh=n+q` gives `4acd=n+f`, `bf=n+c`, `ce=1+b`, `ef=4d+1`, `4abd=ne+1` and `f(4bcd−n)=n²+4c²d` by substitution.

All coordinates are rational polynomials, with the identities holding polynomially and positive integer values for all large m in their classes. This proves coverage without assuming prime values or inferring ET parameters from a scaled ES triple.

**At j=23 (PROVED rel. `MENU_STERILITY.md` Thm A, internal, R251/R252 repairs).** Here d=1 works, giving a **counterexample to the literal Conjecture Y10-S** in `NEAR_SQUARE.md` §3 (not to its proved inclusion or the later twisted theorem). Explicitly take `m_*=12` everywhere except `m_{11}=39/8`. These correspond to `w=1,4` respectively: `m²−23` is `121` away from 11 and `49/64` at 11, hence a unit square everywhere. With `γ=2` the twisted test passes, so by `MENU_STERILITY` Thm A no Type I/II polynomial family has class closure containing this point. It is not an integer, and it is not in the untwisted `Z_K⁺`: at 2, `12−√23` cannot be a unit square since `O_F⊗ℤ₂=ℤ₂[√23]` and the coefficient of `√23` in any integral square is even. No master file quotes Y10-S; the stronger obstruction itself was already in `MENU_STERILITY`.

## 5. Checks and limits

* **F1 odd squares.** A lies strictly between consecutive squares. More intrinsically in coprime square windows the two-layer set `{1,n}D(x)` has only positive Jacobi signs by §2's reciprocity calculation; (1) cannot occur. This is not a statement about scaled composite solutions.
* **F2 numerator 8.** The carry decides exactly one extra factor 2. At 8 the odd-x window disappears and halving the other x may lose the required divisor: at `260089`, `65150/2` is not divisible by 10. No implication for 8 at 11,17,131,241 or for the even-C line.
* **F3 composites.** A and B use no primality; the scaled cases of B are not strict-type claims. Neither family includes 4545, the eight `Z₇` controls or 17401609.
* **F4.** Neither family includes any of the fourteen (★) prime zeros, the four PC misses or the hard-prime panel in the script. In particular this is no account of the 127 record. The two positive controls in §1 are actual primes, not proxy counts.

**Replay (CERTIFIED finite scope, one same-lane Python check, replayed by Opus, no independent engine).** From the repository root:

    ulimit -v 1000000
    timeout 60 uv run --offline --no-project python -B scripts/z85_factors.py

Checks the triples by exact fractions for 2,600 signed-a cases and the unscaled B branches for `4≤m<10004`; direct divisor enumeration of both rival boxes and trial-division primality at the two §1 examples; panel membership by integer square roots. The proofs do not use a census.

**Remaining screens (Assessment).** No pooling of private primes, signed moves, coset covering, invariant across numerators, BM sufficiency, nonstandard transfer, relaxation or average-to-pointwise inference. The tie remains: at arbitrary p there is no supply theorem even for the paired divisibilities of the carry rule. B1 is escaped here by recovering a square root on a thin family; C prevents replacing its growing windows by a finite polynomial menu of smaller order. Neither C nor D obstructs nonpolynomial selection of slowly growing gaps. ES remains open.
