# MINWIND — the minimum in the two-tape winding problem

## 0. Status

Result: The even period bound is attained exactly for Type II or a four-even-digit continuant; no finite list of rational formulas extracts ES denominators from every such continuant, even at prime values.
Label: PROVED (rel. `notes/z114/EISEN.md`, ET parametrization, Jacobi lemmas and Dirichlet as specified); EVIDENCE (finite tests).
Scope: One supplied word, not a search across representations or use of unbounded factor data. No proof of Type II, ES or eventual ES.
Review: none yet.
Triage: BARRIER-SCOPED
STATUS delta: none

Notation: `EISEN` means `notes/z114/EISEN.md`. Its Theorem 6.1 detects **full** Type II, `4abcd=a+b+pc` with `c=d_EISEN`, `d=D₀`. It does not impose `c=1` ((★)) or `d=1` (`S₁`, `II₁`). At 3361 the tuple `(5,34,1,5)` works although `II₁ ∪ I_q` misses. The target has no known prime zero (`STATUS.md` §1F). I use **negative** continuants throughout. K4 abbreviates a representation `p=K(2u,2v,2w,2t)` in positive integers, not a graph.

| Screen | Outcome |
|---|---|
| F1 odd squares | The winding character is trivial, hence no winding one. K4 also misses every odd square by §2. |
| F2 8/131, 8/241 | Even `d` is an additional condition for 8-Type-II; neither control has one. The portal geometry uses `p≡1 (4)` (only 241 of the two); the §2 splittings use `4`, not `8`. |
| F3 4545 | K4 holds, Type II fails; §2 gives an actual Type I-shaped solution. This does **not** refute K4 ⇒ ES. No prime-level flow picture at 4545 is assumed. |
| F4 restricted | All 14 `data/z58/screens/star_prime_zeros.txt` primes have K4 with `t=1`, paying Type II via §2. This does not hold for every prime: `t=1` forces the `a=1` or `b=1` line, which misses e.g. 193. |

## 1. What even attainment buys (PROVED rel. EISEN §§5–6,8,10,13)

This completes the z114 EISEN author's post-pin lead of 21:46 UTC. For `p≡1 (4)` prime use EISEN's `m=(p−1)/2`, `r=min ν(C)`, portals O,E with relative arcs α,β, and write `s₀` for one quarter the minimum total number of switches on the two tapes from O to E. Let `M⁺` denote the optimum in (12) restricted to `W₄`-even forms. Then

    M⁺ = m/(2 min(r,s₀)) − 1,      s₀ ∈ ℕ,      s₀=1 iff K4.

Thus the even attainment part of (13) is **Type II OR K4**, not the strict mixed bound.

Indeed, switch counts add at visits to the portals (the incoming and outgoing letters on each tape are forced); the cyclic count is `4ν`. Every circuit's winding is at least `min(r,s₀)` times its total visits to O,E: split at visits and use `W₄` symmetry and nonnegativity away from them. Sharpness follows either by a minimizing return to O (when `r≤s₀`) or by following a minimizing O→E path by its `W₄` translate. Thus `Ω−k(α+β)` is carried for nonnegative real `k` exactly up to `min(r,s₀)` by the shortest-path proof of EISEN Proposition 10.1. In the separation proof of (12) one may average any separating functional over `W₄`, since both the vector and cone are invariant. The normalized even functional evaluates to `m−2k(1+I(α))` on this vector, giving the formula.

For the integrality and the decoder let `L=[[1,0],[1,1]]`, `R=Lᵀ`, `F=L²`, `G=R⁻²` (EISEN's A,B). As in EISEN §13 the two word matrices obey `D X = Y D′`, where `D=diag(p,1)`, `D′=diag(1,p)`, and the sign is fixed by the diagonal entries mod 4. Here `X` consists of `i` positive `F,G` run pairs, `Y` of `j` negative `G,F` run pairs. Neither is empty. The signs of their bottom-right entries are `(−1)^i` and `(−1)^{j−1}` by the negative continuant recurrence (all digits ≥2). Since `X₂₂=pY₂₂`, `i+j` is odd; `2i+2j−2` is a positive multiple of four. For four switches there are only the cases `(1,2),(2,1)`. Write

    q=4uv−1,  h=4vw−1,  s=4wt−1,  A=ht−v=vs−t,  B=hu−w=wq−u,
    P=qs−4ut=4uA−s=4tB−q,       hP+1=4AB.                         (1)

For `(1,2)` one has `Y=G⁻ᵘ F⁻ᵛ G⁻ʷ F⁻ᵗ=[[P,−2B],[2A,−h]]`, hence `P=p`, `X=F^A G^B`. For `(2,1)`, `X=Fᵘ Gᵛ Fʷ Gᵗ=[[−h,2A],[−2B,P]]`, `Y=G^(−A) F^(−B)` and again `P=p`. Conversely either pair with `P=p` gives the required path: in the charts `U S` and `(DUD⁻¹) S` for E of EISEN §13, `X(US)⁻¹∈Θ` (its D-conjugate is `Y((DUD⁻¹)S)⁻¹`). Join a generic point of O upstairs to a generic point of that translate of E by a geodesic. As in EISEN §10 its two itineraries are the reduced words `X,Y`, so all crossings are directed and none is common. This proves the claimed equivalence.

## 2. Three exact tests at a supplied K4 (PROVED; finite miss EVIDENCE)

`P/(2A)=[[2u,2v,2w,2t]]`, with inverse denominator `2B`. By `DEDEKIND_ES.md` Cor. 4.1,

    2(2A/P) ≡ P+1−P·(2(u+v+w+t)−12)−2A−2B ≡ P+5  (mod 8)

using Jacobi notation. This is negative at `P≡1 (8)` and positive at `5 (8)`. At a hard prime we have length **four**, not the length three required in Theorem 4.5 there.

Say `(N,k)` pays if `ab|N`, `k|a+b` for some positive `a,b`. Set `c=(a+b)/k`, `d=N/(ab)`. By `CONDITIONAL_ES.md` Lemma 1.2 and (1), the following tests suffice:

| `(N,k)` | output denominators | simple sufficient condition |
|---|---|---|
| `(uA,s)` | II: `abd, Pacd, Pbcd` | `t|uv` |
| `(tB,q)` | II, same | `u|wt` |
| `(AB,h)` | I: `Pabd, acd, bcd` | `v|t(u+w)` or `w|u(v+t)` |

Indeed if `A≡−r mod k`, `r|A C` and `(r,k)=1`, take `g=gcd(r,A)`, `a=A/g`, `b=r/g` so `ab|AC` and `k|a+b`. Use `(C,r,k)=(u,t,s),(B,v,h)` and their reversals. In the first case `A≡−v (t)`; in the second `A≡−t (v)`, `B≡−u−w (v)`. In particular `4545=K(56,2,4,12)` pays I via `A=41,B=194,h=7` (`a=41,b=1,c=6,d=194`).

Even testing *all* splittings at those three places need not work on a given word. At `87721≡361 (840)`, `(u,v,w,t)=(4,9,11,14)` gives misses at `(22084,615),(21966,143),(8662449,395)` (trial division, one engine). This is not a miss for all K4 words at that prime.

## 3. No finite rational extraction from K4 (PROVED rel. ET, Jacobi lemmas and Dirichlet)

**Theorem.** Fix any finite list of triples of rational functions over ℚ of `u,v,w,t`, and any `M≥1`. For arbitrarily large prime values `p=P≡1 mod M` there are supplied K4 words at which **none** of the triples gives positive integral denominators solving ES. The digits can all be taken arbitrarily large. This allows arbitrary selection among the triples, not a search for a different word or for divisors depending on the input.

The issue is not lack of an odd character: `2A` already gives it. We have to show the nonconstant units on `P=0` cannot serve as ET witnesses, unlike the zero-fibre criterion in `NORMFORM_CUBIC.md` §3 where units are constant from the outset.

**Unit calculation.** Put `R=ℚ[u,v,w,t]`. Since `A=vs−t`, the ideal `(A,s)` is the unit ideal (`4wt−s=1`), and A is irreducible by linearity in v. Thus `P=4uA−s` is irreducible and

    R/(P) = ℚ[v,w,t,A⁻¹],       A⁻¹=4B.

Units are rational constants times powers of A. The least total degree of a representative of `λ A^j` is `3|j|`: for negative j use `(4B)^{−j}`. The leading monomial of this representative omits u or t, whereas the leading form of any nonzero multiple of P contains both. In particular any polynomial of degree ≤4 representing a nonconstant unit has, up to reversing the word, the form

    H = λ A + κ P,    λ,κ∈ℚ,   λ≠0.                                  (2)

Here `H+1` is irreducible. If κ vanishes use linearity in v (the coefficients `λs,1−λt` are coprime); otherwise use linearity in u (A is coprime to `1−κs`). Also H cannot divide `P+z` for any rational constant z. For κ nonzero compare degree and the A term; otherwise `P≡−s (A)` and s is nonconstant of smaller degree than A.

**Type II.** For nonzero polynomial ET coordinates `4abcd=a+b+cP`, suppose `deg a≤deg b`. We have `deg(abd)≤4`: otherwise `c(4abd−P)=a+b` forces `a,c,d` constant, and `(4acd−1)b=a+cP` contradicts the degree. Hence `deg c≤deg b` by the same identity provided `a+b≠0` (required at a positive solution). The smaller-degree witness `f=4acd−1` has degree ≤4 and is a unit mod P since `f(4bcd−1)=1+4c²dP`. If its class were nonconstant, (2) and the irreducibility of `f+1` would make all but one of `a,c,d` constant. Modulo f each of the three is then a nonzero constant, so `f|a+cP` would give `f|P+z`, impossible. Thus f is congruent to a nonzero rational constant mod P.

**Type I.** For `4abcd=P(a+b)+c`, assume `P∤c`, `deg a≤deg b`, `a+b≠0`. Then `e=(4abd−1)/P` is polynomial, `ce=a+b`, so `a,b,d` are units mod P. Suppose d represents a nonconstant unit. Comparing degrees in `ce=a+b` gives `deg(acd)≤4`. By (2), a has degree ≤1 and hence is constant by the unit calculation. Also `deg c≤1`. Put `f=4acd−P`; then `fb=aP+c`, `fe=4a²d+1`.

* For c constant, `f=4acλA+(4acκ−1)P` cannot divide `aP+c` by (2).
* For c linear nonconstant, `κ=0`, hence `f≡s (A)`. But `4a²λA+1` is irreducible. Neither a constant nor a constant multiple of this irreducible is s modulo A, a contradiction.

Thus d too represents a nonzero rational constant.

**Direct polynomial denominators.** Consider a polynomial triple satisfying the ES identity in `Frac R` and capable of a positive integral specialization at a sufficiently large prime `P=p`. Exclude primes dividing fixed rational denominators of coefficients throughout. By the P-valuation of the identity, P divides at least one denominator polynomial. Not all three (on specialization the sum would be at most `3/p`). With one, its valuation is exactly one. With two, their valuations coincide if either exceeds one; in that case specialization is impossible since `4/p−4/(p+3)>2/p²` for `p≡1 (4)` and every denominator exceeds `p/4`.

Strip one P from each of the indicated polynomials. For every other irreducible the maximum valuation occurs at least twice by the reciprocal-sum identity. Thus the stripped triple in any order factors as `abd,acd,bcd` over R: give the common minimum multiplicity to d and the excess to the shared factor of the maximal pair. Rational unit factors can be distributed freely (e.g. for multipliers `x,y,z` on the triple, multiply `a,b,c,d` by `1/z,1/y,1/x,xyz`). Order so `abd` is the exceptional denominator after stripping (the only one stripped in I, the only one not stripped in II). We get exactly the identities above, and P divides none of the coordinates. At a positive specialization the three pair products times d are positive, so `a+b≠0`.

In II the two stripped denominators specialize to `Y/p,Z/p`, with Y and Z divisible by p; the third cannot be divisible by p. By ET's prime parametrization and `NEAR_SQUARE.md` Lemma 1.3, `4Y/p−1` and `4Z/p−1` are both nonresidues. One is f above. In I, `4abd=1+Pe`, so `abd` specializes to a p-unit. Neither `acd` nor `bcd` is divisible by p on specialization: otherwise c would vanish mod p and all three original denominators would be divisible by p. The product of the three stripped values has square class d since it is `d·(abcd)²`. This agrees with the square class of the *integral* ET d by the same product identity; it is a nonresidue by `NEAR_SQUARE.md` Lemma 1.1. We need not assume our polynomial factors specialize to integers. In either case the nonresidue is congruent to a fixed nonzero rational constant mod p. Taking `p≡1` modulo a suitable multiple of 8 and all primes in these constants and clearing denominators makes every such constant a square by reciprocity. This defeats all the polynomial identities at once.

**Rational functions and prime realization.** Enlarge M as just indicated. For any nonpolynomial coordinate write it in lowest terms over R, clearing numerical denominators. If an irreducible denominator factor H is not associated to P, force `H=0` and the numerator and P nonzero modulo a fresh prime ℓ not dividing M. Indeed specialize all but one variable so H remains nonconstant and coprime to the numerator times P (preserve a nonzero resultant in a variable on which H depends). A nonconstant integral polynomial has prime divisors outside every finite set by Schur's elementary lemma; avoid primes dividing that specialized resultant. This gives the required residue tuple. Use separate primes for separate obstructions. If the denominator has only P as a nonconstant factor, require that the numerator evaluated at `u=s/(4A)` be nonzero. This is a nonempty Zariski open condition on `v,w,t` since P does not divide the numerator.

Combine the fresh-prime conditions by CRT with all variables zero mod M (so `P≡1 mod M`). Choose large positive `v,w,t` in these classes meeting the finitely many open conditions and keeping nonidentity triples nonidentities in u (avoid vanishing of one coefficient each). This is possible by Zariski density of the product of progressions. Now `P=4Au−s` along the prescribed progression for u takes arbitrarily large primes by Dirichlet: it is prime to the imposed modulus and `gcd(4A,s)=1` by (1). For sufficiently large such primes all numerator evaluations at `s/(4A)` required above remain nonzero mod p, so the corresponding rational coordinates are nonintegral. The nonidentities have only finitely many exceptional u. This proves the theorem.

## 4. Replay

```
ulimit -v 900000
timeout 30 uv run --offline --no-project python -B scripts/z115_minwind_k4.py | diff -u data/z115/minwind/k4.txt -
```

The script tests `ab|N` by direct divisor pairs and reconstructs solutions in rational arithmetic. The unordered II census at small controls uses `k=(a+b)/c≤ab+1≤abd+1`, hence `3k≤p+4`. Only one K4 representation per (★) zero is needed.
