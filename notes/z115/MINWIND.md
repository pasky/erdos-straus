# MINWIND — the minimum in the two-tape winding problem

## 0. Status

Result: Winding one is not forced. At every prime `p≡1 (4)` there is an odd winding `≪p^{1/5}` in the actual based positive cone (§8; constants not evaluated); the unordered Type II triple `(X,pY,pZ)` is unique given `N=Y+Z` (§§6–7). No arithmetic progression forces unbased winding one from a finite menu of large trace parameters (§10).
Label: PROVED (rel. `notes/z114/EISEN.md`, ET parametrization, Jacobi lemmas and Dirichlet as specified; §8 uses congruence expansion and the EISEN §11 finite IFS check; §§9–10 use Chebotarev and class field theory, §9 quantitative clause uses Lean-checked Dedekind ERH; §10 uses classical genus theory, the class number formula and Siegel's L-value theorem, not GRH); EVIDENCE (finite tests).
Scope: §3 excludes finite rational extraction only from an adversarially supplied K4, not a search across words or unbounded factor data. §5 meetings are restricted Type II events, not forcing. §10 concerns unbased traces only: a based trace has `N>√p` anyway. No proof of Type II, ES or eventual ES.
Review: cross-model RMINWIND #3–4 read §§1–3,5 (2d5e601b2, cb47a0b98) and replayed the finite payments and 1889 splice; #8–9 read §§6–7 (c5de43869, 271329a70) and checked the packet examples and trace tests; #13 read §8 at 280eaeb41 (minor fixes applied); #15 accepted §9 at 75b688eba; #19 accepted §10 with fixes at a52edd755; #20 accepted the two-character argument plus Siegel replacing GRH at 456f6277d.
Triage: RECORD (§8 relaxation, repository only, cross-lab review by reading, no external priority claim); BARRIER-SCOPED (§§3,7,9–10); NULL (§5); METHOD-CX (§6).
STATUS delta: none

Notation: `EISEN` means `notes/z114/EISEN.md`. Its Theorem 6.1 detects **full** Type II, `4abcd=a+b+pc` with `c=d_EISEN`, `d=D₀`. It does not impose `c=1` ((★)) or `d=1` (`S₁`, `II₁`). At 3361 the tuple `(5,34,1,5)` works although `II₁ ∪ I_q` misses. The target has no known prime zero (`STATUS.md` §1F). I use **negative** continuants throughout. K4 abbreviates a representation `p=K(2u,2v,2w,2t)` in positive integers, not a graph.

| Screen | Outcome |
|---|---|
| F1 odd squares | The winding character is trivial, hence no winding one. K4 also misses every odd square by §2. |
| F2 8/131, 8/241 | Even `d` is an additional condition for 8-Type-II; neither control has one. The portal geometry uses `p≡1 (4)` (only 241 of the two); the §2 splittings use `4`, not `8`. |
| F3 4545 | K4 holds, Type II fails; §2 gives an actual Type I-shaped solution. This does **not** refute K4 ⇒ ES. The §6 uniqueness conclusion itself holds at 4545; no prime-level flow picture there is assumed. |
| F4 restricted | All 14 `data/z58/screens/star_prime_zeros.txt` primes have K4 with `t=1`, paying Type II via §2. This does not hold for every prime: `t=1` forces the `a=1` or `b=1` line, which misses e.g. 193 (`B1_LINE.md`; `STATUS.md` §1F). |

## 1. What even attainment buys (PROVED rel. EISEN §§5–6,8,10,13)

This completes the z114 EISEN author's post-pin lead of 21:46 UTC. For `p≡1 (4)` prime use EISEN's `m=(p−1)/2`, `r=min ν(C)`, portals O,E with relative arcs α,β, and write `s₀` for one quarter the minimum total number of switches on the two tapes from O to E. Let `M⁺` denote the optimum in (12) restricted to `W₄`-even forms. Then

    M⁺ = m/(2 min(r,s₀)) − 1,      s₀ ∈ ℕ,      s₀=1 iff K4.

Thus the even attainment part of (13) is **Type II OR K4**, not the strict mixed bound. The distinction is important: at `p≡5 (8)` K4 is automatic via `((p+3)/8,1,1,1)`. RMINWIND #3 also reports K4 with `v=1` throughout the primes `1 mod 4` to `10⁸` (reviewer-only sieve, EVIDENCE here). Thus in that tested range only the rank condition remains in (13). Neither observation proves even attainment universally.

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
timeout 30 uv run --offline --no-project python -B scripts/z115_minwind_splice.py | diff -u data/z115/minwind/splice.txt -
timeout 30 uv run --offline --no-project python -B scripts/z115_minwind_trace.py | diff -u data/z115/minwind/trace.txt -
timeout 30 uv run --offline --no-project python -B scripts/z114_eisen_theta.py | diff -u data/z114/eisen/theta.txt -
```

The first script tests `ab|N` by direct divisor pairs and reconstructs solutions in rational arithmetic. The unordered II census at small controls uses `k=(a+b)/c≤ab+1≤abd+1`, hence `3k≤p+4`. Only one K4 representation per (★) zero is needed. The splice replay checks integer matrices for six anchored examples and one wrapped one, not a reconstruction of the tessellations. The trace replay covers the examples of §§6–7. The fourth command replays the prior EISEN computation including the finite IFS check used in §8; it does not test the expansion argument. §§9–10 are proofs by reading.

## 5. All meetings between minimal-cost cross legs (PROVED rel. EISEN §§5–6,8,10,13)

**Meeting theorem.** For a prime `p≡1 (4)`, some four-switch directed leg O→E and some four-switch leg E→O have a dual vertex in common other than the portals **iff** one of the following holds:

* **Anchor:** some Type II tuple `4abcd=a+b+pc` has `a | (p−1)/4` (either outer letter may be chosen as a).
* **Double divisor:** for some `q=4n−1`, `H=(p+q)/4`, there are `u,T | n` with `H≡−uT mod q`, and H has divisors in **both** classes `u,−u mod q`.

All variables are positive integers. The result includes meetings not detected by strict unwrapped interval interlacing. In either case the legs can be chosen to meet inside a region where the two translated imaginary axes cross. No assumption of transverse intersection of the original paths is needed. I do not have a proof that a meeting always exists.

**Arithmetic.** A contact `u,T|n`, `H≡−uT mod q` already gives Type II: put `a=gcd(u,T)`, `d=uT/a²`, `c=n/(ad)`, `b=(pc+a)/q`. Indeed `ad=lcm(u,T)`, `4acd=q+1`, and `p≡−4uT` gives `pc≡−a mod q`. Conversely take `u=ad,T=a,q=4acd−1` from any tuple. If `T|H` (or `u|H`), then `a|(p−1)/4=H−n`; conversely the anchor ensures `T|H`. With `T|H` write `H/T=wq−u`, so `p=K(2u,2v,2w,2T)` where `v=n/u`. This is a K4 word with last digit parameter dividing the product of the first two. Conversely (1) shows every such K4 gives that contact. Reversing, the anchor is equivalent to K4 with `u|wt`.

For the double divisor choose `U|H` congruent to u and `B|H` congruent to −u modulo q. Thus `t=H/B≡T`, `C=H/U≡−T` mod q. Equivalently there are **two** K4 words

    P₁=(u,v,w,t),      P₂=(U,V,W,T),      4uv−1=q=4WT−1,     U≡u mod q.       (3)

Indeed use `v=n/u, W=n/T, w=(B+u)/q, V=(C+T)/q` and (1) in both directions. This gives another payment: `U/g,B/g` with `g=gcd(U,B)` have product dividing H and sum divisible by q, hence `(H,q)` pays II by §2. Thus the same q occurs as `4acd−1` of a contact and as `(a+b)/c` of a possibly different tuple. At 1889 take `(3,1,2,25),(25,2,1,3)` in (3); `q=11`, `H=475`, `U=25,B=19`. The tuples `(3,172,1,1)` and `(25,19,4,1)` realize the two roles. Here `U>q`, `t>q`; it is not being asserted that no other contact anchors at 1889.

**Cuts.** Use letters F,G as in §1. Denote the two complete tapes of the first leg by `X,Y` and those of the second by `X′,Y′`. Their starting chart matrices are now denoted `Δ=diag(p,1)` and `Δ′=diag(1,p)` to free the letter D. At a meeting let `x,y` and `x′,y′` be the prefix matrices. Then

    M=y⁻¹ Δ x = (y′)⁻¹ Δ′ x′,      Δ′ x′ x⁻¹ Δ⁻¹ = y′ y⁻¹.                 (4)

Indeed if a quadrangle of each tessellation contains an interior point, its relative matrix (mapping the standard f chart to the standard g chart) is invariant under the simultaneous deck identification by Θ. There is no sign ambiguity as all diagonal entries are 1 mod 4. Conversely equal relative matrices with overlapping standard quadrangles specify the same dual vertex: the two f chart matrices differ on the left by an element of `Γ(2)` whose Δ-conjugate is the corresponding g chart change, thus integral. For sufficiency below the overlap follows from M taking some point of the imaginary axis to that axis: for `M=[[a,b],[c,d]]`, solve `ac y₀²+bd=0`, `y₀>0`. Each leg can then be realized in the dual graph through this vertex by generic geodesic segments to and from it. Indeed on each projection the prefix and remaining suffix are the reduced itineraries as in §1; using interior points in the indicated quadrangles guarantees those itineraries, hence directedness.

Splice at this vertex, first prefix with second suffix and vice versa. The returns to O and E are nonempty. They each have winding one, since the total is two by additivity on cycles and each has positive integral winding. The visits cannot be intermediate visits to a portal, by the four-switch lower bound per leg. Thus **each spliced tape has exactly three runs** with forced beginning and ending letters. This also follows from EISEN §6 and symmetry. It is the restriction on allowed cuts used below.

We can take the first leg to have short f tape. To exchange f and g take the inverse chart change (projectively `p M⁻¹`), conjugated by `[[0,1],[1,0]]`: this exchanges `F,G` with `G⁻¹,F⁻¹` respectively and fixes both portal matrices, preserving (4) and the three-run condition. We may also reverse both legs, exchanging their roles, reversing all words without changing signs (invert and conjugate by `diag(−1,1)`, reflecting the picture). This exchanges first and last runs. In (1) applied to the second word write `Q,H₂,S,C,D` for `q,h,s,A,B` respectively. The first leg is

    X=F^A G^B,       Y=G⁻ᵘ F⁻ᵛ G⁻ʷ F⁻ᵗ.

The second goes in the opposite direction and uses exchanged letters by `W₄`.

**Mixed case (opposite short tapes).** Write

    X′=G^U F^V G^W F^T,        Y′=F^(−C) G^(−D).

On f we can assume `x=F^i`, `x′=G^U F^j` with `0≤i≤A, 0≤j≤V`. To see this, if the cut is before the first switch of X, the remaining X′ suffix joined to it must leave exactly one G-run surrounded by F's, and the other splice must give GFG: the cut in X′ is in the second run, endpoints allowed. When exactly at the switch it can also be in the third run. The latter case and cuts after that switch reduce by reversal (exchanging the portal names by `W₄` after reversing if needed so the short f tape is first). On g the same run check allows an early cut pair `y=G⁻ᵘ F^(−l), y′=F^(−J)` or a late one `y=G⁻ᵘ F⁻ᵛ G^(−l), y′=F^(−C) G^(−J)`.

* Early: the upper row of `y′ y⁻¹` is `(1,−2u)`. In (4) the left matrix has rows `((1+4U(i−j))/p,−2U)`, `(−2(i−j),p)`. Thus `U=u` and `p=1+4u(i−j)` imply `u|wt` by (1).
* Late: put `k=J−l`. Now `y′ y⁻¹=F^(−C) G^(−k) F^v G^u`, with top row `(1+4vk,−2(u+kq))`. Hence `U=u+kq` and the bottom-right equality is `p=4CU−q`, giving `q=S`. This is (3); U may exceed q.

Conversely for `u|wt` take the same digits on both legs, `r=(p−1)/(4u)=A−wt/u` and

    (x,y)=(F^r,G⁻ᵘ),      (x′,y′)=(G^u,F^(−r)),      M=[[1,−2u],[2r,1]].

Here `0<r<A`, (4) holds, and M gives the axis crossing above. In (3), `U=u+kq` with `k≥0` since `1≤u<q`. If k vanishes then `u|H` gives the anchor. Otherwise take `L=1+4vk, r=LC−v` and

    (x,y)=(F^r,G⁻ᵘ F⁻ᵛ),   (x′,y′)=(G^U,F^(−C) G^(−k)),   M=[[1−4kC,−2u],[2C,−q]].

Indeed `4Ur=Lp−1`, `0<r<A` as `C≥q−T>v` and `A−r=t(w+k)/U`. Also `0<k<D` since `D≥U`. This too satisfies (4) and gives an interior axis crossing. Both displayed M differ from the portal matrices.

**Same short tape.** Now `X′=G^C F^D`, `Y′=F^(−U) G^(−V) F^(−W) G^(−T)`. The three-run condition forces both f cuts strictly inside their first runs or both strictly inside their last; reverse to the first, `x=F^i,x′=G^j` with `0<i<A,0<j<C`. The two four-run g tapes have six switches together, the splices only four. Both cuts must be at switches, with equal index 1, 2 or 3 (otherwise the two new run counts differ). The left side of (4) is `[[ (1+4ij)/p,−2j],[−2i,p]]`.

1. First switches: the bottom-right entry on the right is `1+4uU`, giving the anchor as before.
2. Second switches: multiplication gives `p=qQ+4uU`, `i=U+vQ`, `j=u+Vq`. Hence `A−i=(s−Q)/(4u)=(t+U)/q=U(V+w)/B` and symmetrically `C−j=u(v+W)/D`. Both are positive integers, so

       B D ≤ uU(V+w)(v+W) ≤ 4uU vV wW ≤ B D.

   The last inequality uses `B=4uvw−u−w≥2uvw` and similarly D. Equality forces all of `u,v,w,U,V,W` to equal 1, hence `p=13`, which has an anchor.
3. Third switches: `p=4BD+qQ`, `i=hD+vQ`, `j=H₂ B+Vq`. Thus `A−i=(Q+1)/(4B)=UV/B` by `h q−4vB=1`, and `C−j=uv/D`. Their product is less than one, impossible.

This exhausts the cuts. The theorem does not show that either arithmetic event must occur. The anchor contains the full Type A line, not merely one of its congruence classes. It rescues the three exceptional primes of that line via `u|wt` at `(2,1,1,10)`, `(2,4,1,22)`, `(14,1,1,406)` respectively (`splice.txt`). Thus a meeting exists at every prime `1 mod 4` through `2·10¹¹` relative to the Type A census in `STATUS.md` §1F, not by a new census. I have no forcing argument from the factorization of `p−1`: both events require the tied residue `H≡−uT mod q` with divisors of `(q+1)/4`. No such event holds at 4545.

## 6. Removing the base cell: a two-eigenline rigidity theorem (PROVED rel. EISEN §§5–6,8,10)

At prime `p≡1 (4)` a directed dual circuit of winding one **anywhere**, not necessarily visiting O, exists iff

    p+k=4Cxy,       k | (x+y)²                                     (5)

for some positive integers `C,x,y,k`. Type II would require `k | x+y`. The extra square is a real loss, even among representatives of a fixed cyclic shape at a prime. In fact write

    k=D r²,    x+y=gD r,     L=CD,    N=g²L,
    p=4gCD r x−D r²−4C x².                                         (6)

We do not insist D be squarefree: to pass from (5) take its squarefree kernel, and conversely every (6) gives (5). All variables are positive integers; automatically `r` is odd and `D≡3 (4)`. Call (6) reduced if `x≤y` and `r≤2gCx`.

**Rigidity.** At each fixed pair `(g,L)` there is **at most one** reduced `(D,C,r,x)`. Every packet with these parameters reduces to it by the moves

    x ↦ gD r−x,           r ↦ 4gCx−r.                               (7)

There is a winding-one return at O with these cyclic parameters iff that reduced packet exists and has `r=1`. This is a statement about *existence within the parameter pair*, not that all its circuits hit O. For a fixed split, (6) is representation of p by `[−D,4gCD,−4C]` of discriminant `16L(N−1)` (RMINWIND #10); the two-eigenline argument treats **all** splits `L=CD` at once. Representation need not give the required small r. Neither the existence of a reduced packet for some pair nor the occurrence of `r=1` is proved uniformly.

**From cyclic words to (6).** On a directed circuit both images in the two free groups are nonempty (injectivity). A pure power in one would force a parabolic in the other. A mixed alternating cyclic word is parabolic only if all its runs have exponent of absolute value 1, by the nonnegative lift calculation of EISEN §6 (otherwise there are both L and R letters in that calculation). Its fixed cusp then has color 1, not the fixed color of a pure power; the relative matrix is identity mod 2 with odd determinant, preserving colors. Two pure powers cannot have opposite signs of parabolic translation under positive-determinant conjugation. Thus both are mixed. By the cyclic switch formula in EISEN §10, at winding one each has one run of each letter. The parabolic mixed case on both sides is impossible too: the two unit-run products are conjugate to inverse parabolics, not to one another by an orientation-preserving map.

Cyclically conjugate the two words independently, choosing

    X=F^a G^b,       Y=G^(−B) F^(−A),       M X=Y M.

The relative matrix M is integral of determinant p and identity mod 2: it starts as a relative chart at a point of the circuit and is multiplied by integral chart changes on the two sides. After the independent rotations it need **not** describe an overlapping pair of quadrangles. Traces give `ab=AB`. Write

    a=g h j,    A=g h m,    b=g v m,    B=g v j,
    (j,m)=(h,v)=1,      D=jm,      C=hv.

Indeed first remove `gcd(a,A)` and then use the product equality. With M denoted `[[i,s],[t,l]]`, multiplication gives `a l=−A i`, `t=2A i+(a/B)s`. Thus up to overall sign

    M = [[j r, −2v x],[2h y, −m r]],    y=gD r−x,    r>0.

Here `i≠0` by oddness, `v|s` by integrality and `s/v` is even since h,v are coprime and both off-diagonals even. The determinant forces `xy>0`, hence positivity; it gives (6).

Conversely for any (6) use `j=h=1,m=D,v=C` and those matrices. M belongs projectively to the double coset of Δ by `Γ(2)`: its row lattice has index p, so is the row lattice of `Δγ` for some `γ∈Γ(2)` by transitivity mod p, and the left change of basis is then in `Γ(2)` by reduction mod 2. Thus the equation realizes a loop on the surface, since conjugating X by γ gives an element of Θ. Take the closed geodesic in this class. Its itineraries on the two tapes are the cyclically reduced words up to cyclic shift: the axis projects to a bi-infinite reduced path in each quadrangle tree (a geodesic cannot cross a slit twice), invariant by the corresponding hyperbolic, hence its translation axis in the tree. Resolve simultaneous crossings generically. All crossings are directed and none common, so we obtain an unbased directed circuit of winding one. Here `N=g²CD≥3` automatically since `D≡3 (4)`, ensuring hyperbolicity.

**Reduction.** The two moves exchange positive roots (the products are `(p+D r²)/(4C)` and `(p+4C x²)/D`, respectively). Decreasing either coordinate until impossible terminates at a reduced packet. At such a point put `α=√D r`, `β=2√C x` and `μ=√N`. Then `1/μ≤α/β≤μ`, so

    p=2μ αβ−α²−β² ≥ (μ−1/μ)αβ = 2gLrx(1−1/N) > gLrx.

In particular `p>gL`, `0<r,x,y<p`. Also `x≠y`, since equality would give `p=D(N−1)r²`, composite. This reduction is analogous to `notes/z84/CAP_TO_ZERO.md` §1, but the cyclic parameters and prime uniqueness below are needed here.

**Where primality acts.** With the converse choice of indices every solution at fixed `(g,L)` intertwines the **same** `X=F^g G^(gL)` with `Y=G^(−gC) F^(−gD)`. The kernel of M mod p is an eigenline of X. A reduced solution and its x-exchange already use both possible lines: their slopes `r/(2Cx), r/(2Cy)` are distinct modulo p by the bounds, and X is nonscalar mod p. Thus two reduced solutions have the same kernel after possibly exchanging x with y in one. Their matrices M₁,M₂ then satisfy `M₂ M₁⁻¹∈Γ(2)` (the adjugate columns are in the common kernel mod p, and use reduction mod 2). In the free group the two cyclic Y words must be conjugate. Hence `C,D` coincide, and the change of basis centralizes Y. Its projective class is a power of Y: in the free-group tree a commuting element translates the same axis, the translation subgroup is cyclic by freeness, and Y cannot be a proper power since it has just one cyclic run of each letter.

Finally multiplication of M on the left by `−Y` gives exactly the r-exchange followed by the x-exchange in (7). Thus the reduced solutions lie in one exchange orbit. That orbit has only one reduced member: from a reduced point neither exchange lowers a coordinate, and after one strict increase the other exchange strictly increases as well (its root sum increases and the coordinate being changed has not changed since its preceding comparison). Repeat along the alternating word, ignoring any initial equality moves. This proves uniqueness. This step genuinely differs at composites: `p=285,g=1,D=3,C=1` has reduced `(r,x)=(7,9),(11,6)`, both with primitive matrices.

**Reading the base condition.** For a return at O, write `X₀=F^u G^b F^w`, `Y₀=G^(−s) F^(−A) G^(−t)`. Rotating into the above cyclic conventions gives `a=u+w,B=s+t` and relative matrix `G^(−t) Δ F^(−w)` (conjugate the two words by `F^w` and `G^(−t)`, respectively). Its bottom-right entry is 1. Thus `m r=1`. Conversely for `r=1` choose `j=D,m=1,h=1,v=C` in the cyclic formulas. In ET coordinates `(x,y,g,C)` is a Type II tuple; explicitly use `X₀=F^y G^(gC) F^x`, `Y₀=G^(−Cx) F^(−g) G^(−Cy)` by EISEN (7), with cyclic `a=gD,b=gC,A=g,B=gCD`. The minimum r in the orbit cannot increase under decreasing moves, so rigidity gives the claimed iff.

For example at **3361**, `(g,L,D,C,r,x)=(1,155,31,5,3,2)` is reduced. Within that parameter pair there is winding one but no way to base it at O, even allowing both eigenlines and all admissible splittings. At 4545 the numerical (6) has `(1,91,7,13,7,2)` with a primitive M; Type II is absent. In fact 4545 **also** has at most one reduced packet per pair `(g,L)`; all eight reduced packets have `r>1` (one engine in `trace.txt` plus RMINWIND #8). Thus the prime-only argument for uniqueness does not separate this control. The finite packet enumeration uses `gCD r x<p` (the same reduction inequality without primality), solving the quadratic in x at fixed `g,C,D,r`.

## 7. Trace rigidity and the direction of the power obstruction (PROVED rel. §6 and ET)

Use the cyclic trace parameter `N=g²CD` of §6 (actual SL₂ trace `2−4N`), and its unit

    λ_N = 2N−1+2√(N(N−1)).

Call N present if it admits unbased winding one, and paid if it admits a return at O. At a prime `p≡1 (4)`:

1. At each N there is **at most one** reduced packet with C and D squarefree. Every present N has one, and is nonsquare. It pays iff `r|g` in that packet. In particular there is at most one unordered Type II solution `(X,pY,pZ)` with given `Y+Z=N`.
2. If `λ_{N′}=λ_N^j`, `j>1` integral, then presence of N′ implies presence of N but **excludes** payment at N. Thus raising the trace unit to a strict power can never generate a second packet above a paying trace, even without the base mark.

The direction matters. The stronger assertion “one paid trace per real quadratic field” is **false**, even on `p≡1 (840)` (example below). Compare `notes/z92/ADVERSE.md` §9 (sum of **all three** denominators) and `notes/z113/HSUPPLY.md` §§1–3 (related real units but a different period: at a coprime `(x,y)` payment with `r=1`, theirs is `4C²g²xy=N+p C g²`, not N). No priority claim.

**Proof of 1.** At a reduced packet, `(C,D)=1` by (6) and `p>gCD`. Write `C=C₀ i²,D=D₀ j²` with squarefree kernels. Replace

    (g,C,D,r,x,y) → (gij,C₀,D₀,jr,ix,iy).

This preserves (6), reduction and N, and `C₀D₀` is now the squarefree kernel of N. This kernel is greater than 1 because `D₀≡3 (4)`. Now g too is prescribed by N, so apply §6. The three numbers

    X=Cxy,    Y=Cgx/r,    Z=Cgy/r

are invariant under the replacement; `Y+Z=N`. When `r=1` these give exactly the Type II denominators after multiplying Y,Z by p. Conversely any such solution is obtained from an ET tuple in that way (`x,y,g,C` in place of `a,b,c,d`), reduced after sorting x,y. Consequently a paid N requires `r|g` after replacement. And when `r|g` in the canonical packet, replacing `(D,g,r)` by `(Dr²,g/r,1)` gives a payment. This proves uniqueness of the denominators as well as the test. For instance N=155 at 3361 cannot pay **at any splitting**.

**Proof of 2.** Set `t=arcosh √N`, so `λ_N=exp(2t)`. Then `N′=cosh²(jt)` is a square for j even (the double-angle recurrence gives integral `cosh(2it)`), which is excluded by 1. For `j=2h+1` write

    K=cosh(jt)/cosh t,   H=sinh(jt)/sinh t,
    A_i=cosh(2it),       U_i=sinh(2it)/sinh(2t).

Here `A_i,U_i` are integers by powering `λ_N`, and `K=A_h+2(N−1)U_h`, `H=A_h+2N U_h` are odd. Thus `N′=NK²`, `N′−1=(N−1)H²`. Take the canonical packet at N′ with parameters `C,D,gK,r′,x′,y′`; put `R=Hr′, s=y′−x′`. Completing the square gives

    p = D(N−1)R²−C s².                                               (8)

The same C,D and g give a packet at N with `r=R`, `x=(gDR−s)/2`, `y=(gDR+s)/2`: the parity follows from odd K,H, and `|s|<gDR` from (8). This proves presence. Its reduction has the same C,D,g by (7), so assume toward contradiction that the reduced lower packet `(r,x,y)` has `r|g`.

For any lower packet use the signed real coordinate z defined by

    √(D(N−1)) r=√p cosh z,    √C (y−x)=√p sinh z.

In this coordinate the x-exchange is negation and the r-exchange followed by x-exchange is translation by `−2t`, by substitution in (7). For the reduced packet `0≤z<t`: indeed `r≤2gCx` is `tanh z≤√((N−1)/N)`, with equality impossible since `r=2gCx` would be even. Likewise the reduced upper packet has coordinate in `[0,jt)`, which by (8) is the coordinate of the packet with `r=R` downstairs. It follows that

    R = r_i = √(p/(D(N−1))) cosh(z+2it),      |i|≤h.

For `|i|<h` this is impossible: `r_i≤r λ_N^{h−1} < λ_N^h ≤ H` since `r≤g≤√N<λ_N` and `H=∑_{l=−h}^h λ_N^l`. At the endpoints

    r_h = rH−4gCx U_h,       r_{−h} = rH−4gCy U_h.

But `(H,4gC U_h)=1`: H is odd, `gC|N`, and `A_h²−4N(N−1)U_h²=1`. So `H|R` would force H to divide x or y, both positive and at most `gDr≤g²D≤N<H`. This proves 2.

**Incomparable exponents (EVIDENCE, exact single-engine check and explicit identities).** At `p=1209542881` prime, `p≡1 (840)`, there are two payments:

| `X` | `Y` | `Z` | `N=Y+Z` | `λ_N` |
|---:|---:|---:|---:|---|
|302386014|321678|1286897|1608575|`λ₄₇³`|
|302385732|6434483|55640591724|55647026207|`λ₄₇⁵`|

`trace.txt` uses trial division for primality, direct cross multiplication for `4/p=1/X+1/(pY)+1/(pZ)` and powers the unit as integer pairs. By 2, trace 47 itself is present and unpaid. The power argument is a restriction on transfer, not a way to supply a paying trace.

## 8. Expansion away from near-coincident cusp directions (PROVED rel. EISEN §§5–6,8,10–12 and their inputs)

**Theorem.** For prime `p≡1 mod 4` there is an actual paired-positive return at O of odd winding `≪p^{1/5}`. More generally the exponent is `1−δ` if one uses a fixed finite separated bounded-digit even HJ construction as in EISEN §11 Step 3 with cylinder exponent δ (sum of minimum derivatives to power δ greater than one). Here we just use its verified `δ=4/5`. This is not a family of exponents tending to zero: even the sum of *supremum* derivatives of the blocks `φ₁^{j−1}∘φ_k`, `j≥1,k≥2`, is `∑ (2j(k−1)+1)⁻² ≤ ζ(2)²/4 < 1`.

The obstacle in EISEN §§11–12 is paying for extremely small changes of height at a comparison edge. Merely requiring both charts to be in compact sets does **not** make the changes uniformly large: an endpoint of one slit may be very close in direction to an endpoint of the other. We restrict the comparison graph away from such alignments, prove it still expands *even on small subsets*, and put many cheap forward and backward anchors in the retained graph. All compact sets, thresholds and walk lengths below are absolute (for the chosen finite construction); the constants are not effective here.

### 8.1. A core in the Schreier graph

Use `Γ=Γ(2)/±`, with the usual diagonal `1 mod 4` lifts, and the χ double cover of EISEN §11. The f quadrangle labels are `Θ⁺\Γ`, with `Θ⁺=ker(χ|Θ)`. To a label attach the unimodular **row** lattice

    Λ(γ) = p^(−1/2) ℤ² Δ γ,          Δ=diag(p,1).

It is well defined since `ΔΘ⁺Δ⁻¹` is integral. Right steps act on lattices by right multiplication. Use a lazy step on `F,F⁻¹,G,G⁻¹` (probability 1/8 each, otherwise idle), and write w for a walk of length l. Use Euclidean lengths. Here are uniform estimates needed to fix l.

* For some `c>0`, a fixed nonzero row v grows by at least `exp(cl)` under w with probability tending uniformly to 1. In fact for a unit row `(x,y)` the product of squared lengths under the four non-idle steps is `25−256z+1024z²≥9`, `z=x²y²`. Thus the conditional log increment has uniformly positive expectation and bounded absolute value (`≤log 3`). The assertion follows by the bounded differences martingale inequality. For complex rows use the larger of the real and imaginary parts, reducing c. The same growth assertion holds for `Z↦w⁻¹ Z w` on real traceless matrices: identify Z with the binary quadratic `det(t,Zt)` for column t. Its transform is the quadratic at wt. Factor into two complex linear forms; each row grows with high probability. Norm of their product is comparable to the product of norms by compactness on the two unit spheres and absence of zero divisors.
* On rational unoriented row directions take distance to the cycle in the corresponding Schreier graph. Indeed each orbit is a quotient of the free Cayley tree by the cyclic stabilizer of a cusp (primitive integral row line); the quotient is one cycle, possibly a loop, with trees attached. There are three orbits by reduction mod 2. Denote the union of balls of radius l about these cycles by `B_l`. From outside `B_l` the probability of landing inside it after l steps tends uniformly to 0: the distance has increment +1 with probability 3/8, −1 with probability 1/8, 0 otherwise, since one cannot meet the cycle during the walk. The same holds with any larger radius. Directions perpendicular to the four standard quadrangle vertices are in `B_l` for l large.
* The l-step walk on f labels has norm on mean-zero functions ≤1/8 for l sufficiently large, by uniform congruence expansion as in EISEN §11 Step 4 (Bourgain–Gamburd, *Annals* 2008, on the Cayley graphs of `SL₂(𝔽_p)` for the given fixed free Zariski dense generators; the χ-cover Schreier graph is a quotient since `Θ⁺` contains the kernel mod p; laziness removes the negative spectrum).

Fix l sufficiently large for all three statements, with each growth or direction failure probability `≤1/100`. Fix an integer `B` with `Bc>log 3`. We now construct a set S of f labels. First choose η small, `η²3^l<1`. Later we take η small enough to include the anchors in §8.2, and choose a large fixed length R based on η and the compact comparison paths in §8.3. We impose:

1. The shortest nonzero row of Λ has length `≥η`.
2. Λ avoids small open neighborhoods of a finite invariant set of lattices specified below.
3. For each primitive row v of Λ of length `≤R` and each direction in `B_l` with unit representative z,

       |det(v,z)| · ‖v‖^B ≥ ε.                                      (9)

Here ε is fixed sufficiently small **after** the neighborhoods in 2. We prove that, from **each** label in S, the endpoint still belongs to S with probability at least `7/8`.

Failure of 1 requires an initial primitive row of length `<3^l η` that shrinks to length `<η`. To ensure uniqueness up to sign of this candidate, take η smaller still at the outset so `(3^l η)²<1`. Then two independent candidates contradict integral covolume. Use the row growth estimate.

For 2 consider the compact space of lattices satisfying 1 (Mahler compactness). Among those, the lattices having at least three distinct directions in `B_{2l}` represented **exactly** by rows of length `≤3^l R` form a finite set and are rational up to scaling. Indeed use bounded unimodular bases with bounded inverses by compactness. The three rows then have bounded integer coordinates, leaving finitely many choices of triples. A projective transformation carrying these directions to the prescribed three rational directions is unique and rational; determinant one fixes the scale up to sign. Each such lattice has finite Γ orbit: after scaling it is an integral lattice of fixed index. Include the whole finite union of these orbits in 2.

At each lattice `Λ₀` in that union use neighborhoods `Λ₀ exp Z`, `‖Z‖<ρ`, for traceless Z. These are local coordinates by discreteness of the stabilizer. Take ρ so small that all neighborhoods pulled back by any l-step word lie in disjoint coordinate patches about the corresponding initial centers (patches disjoint for **distinct** centers). If an allowed initial Λ can land in a neighborhood, there is thus just one possible initial center `Λ₀`, with Λ written `Λ₀ exp Z`, `‖Z‖≥ρ`. On shrinking ρ the endpoint test is exactly `‖w⁻¹ Z w‖<ρ` at `Λ₀ w`: this follows from conjugating the exponential and uniqueness on the fixed patches, since only finitely many words are involved. Use the adjoint growth estimate.

Finally failure of 3 at an endpoint satisfying 1 involves an initial pair `(v,z₀)` with `‖v‖≤3^l R`, `z₀` the line of `z w⁻¹` in `B_{2l}`, and

    |det(v,z₀)| ≤ 3^l ε η^(−B)

using a unit representative. Uniformly on the compact set left by 1,2 there are at most **two** such pairs up to signs for small enough ε. Otherwise pass to a limit using bounded bases and constant integer coordinates: a primitive vector on a fixed line is unique up to sign, and we would have three exact directions, excluded by 2. For each possible pair with `z₀` outside `B_l` use the direction estimate. For `z₀` inside, growth of v implies `‖v‖≤R` if `‖v w‖≤R`, and

    |det(vw,z)| ‖vw‖^B ≥ 3^(−l) exp(Bcl) |det(v,z₀)| ‖v‖^B ≥ ε,

since z is the normalization of `z₀ w`. Thus failure needs a growth exception. The union bound proves the stated retention.

Consequently for any `J⊂S` of size at most half S, the mass of walks **from J to S∖J** is at least `|J|/4`, giving each starting label mass 1. Indeed the mass returning to J is ≤`(1/2+1/8)|J|` by the mean-zero bound, and at most `|J|/8` leaves S. No assumption on equidistribution of small subsets of the lattice labels is used.

### 8.2. The anchors survive

Take the bounded-digit limit points x of EISEN §11 Step 3, in a compact subinterval of `(0,1)` and with the HJ 2-runs uniformly bounded. They are uniformly badly approximable: `|b x−a|≥c₀/|b|` for integers `b≠0,a`. For instance, converting a negative CF with digits `d_i` for `1/x` to a regular one gives `d₁−1,1,d₂−2,1,d₃−2,1,…` by direct substitution, deleting zeros by combining their neighbors. The run bound gives bounded regular digits, so use the elementary continued-fraction best-approximation inequality.

Let `i₀` be nearest to `px/2`. The lattices at `F^{i₀}` consist of rows

    ((p a+2i₀ b)/√p, b/√p),           a,b integral.

They stay in a compact set and **no limiting lattice as p→∞ has a nonzero horizontal row**. Indeed a bounded nonzero row with `b=o(√p)` would have `b≠0` and `|a+b x|≪1/√p`, impossible. This also excludes shortest length tending to zero. The same holds for the reflected labels `F^{−i₀}` and after any bounded shifts by F.

Put `J₀=2|B_l|+1`. For the forward anchors allow shifts `i₀+j`, `0≤j≤J₀`, and for backward ones their negatives. Choose η small enough for all shifts to pass 1 with room to spare. Whatever finite R is subsequently used, ρ may be chosen so that for all large p every such lattice passes 2, by the no-horizontal property (every lattice in the finite union has a horizontal row). And for sufficiently small ε at least **one** shift per anchor passes 3 as well. Otherwise take a converging sequence with `p→∞, ε→0`. The initial limiting lattice has at most two rational directions altogether, since three would make it rational up to scaling. None is horizontal, hence each hits `B_l` under at most `|B_l|` shifts (the F orbit is injective). Yet failure at every shift gives an exact hit at every shift by compactness of the bounded rows, impossible.

Here is why the shifts can actually be made by directed paths. Use `w₀=−1/z` on the upper half-plane as in EISEN §11 Step 3 (g coordinate `w₀/p`). First travel high horizontally to `Re w₀=−p x`, then vertically down, with only `O(log p)` switches by that step. We may stop at some height between H and `2H`, H a sufficiently large **constant**, and travel left a further `2j` horizontally without hitting any g slit. This uses only f letters F. To justify the clearance, in g coordinates the vertical geodesics at real part `−x` and heights `t≤1` stay in a fixed compact subset modulo `Γ(2)` by bad approximation: `t/|c(−x+it)+d|²` is uniformly bounded for primitive integral `(c,d)`. On any segment of log-length `log 2` at heights tending to zero, some point has distance at least a uniform positive constant from all slits. Otherwise take a limiting pointed unit-speed segment in the compact quotient. Its **whole extended geodesic** stays in that compact set, by taking any fixed finite time in both directions before the limit. But the segment would lie on the closed slit set, hence on a single cusp-to-cusp geodesic by local finiteness, impossible. Take H large enough that `2J₀/H` is below this clearance. The resulting points in the f charts are in a fixed compact after recentering. Reflect and reverse for the backward anchors. We can now choose the comparison paths and R in §8.3 before fixing ρ and ε.

Bounded thinning of the `≫p^{4/5}` points separated by `3/p` in EISEN §11 suffices for distinct shifted labels (the F-cycle has length p). The two lists are disjoint by their opposite ranges modulo p. In the χ cover they give that many f anchors in S on each side, one list reachable from `O₊` and the other leading to `O₋` in `O(log p)` switches each.

### 8.3. Constant charge and conclusion

Join anchors at the ends of each retained l-step walk through the successive f quadrangles along bounded compact paths as in EISEN §11 Step 2. For unused labels choose generic compact anchor points. Fix one generic path per adjacency within the given compacts, with a bounded number of geodesic pieces per chart. Each segment meets paths in at most two incident charts, and each chart occurs only `O_l(1)` times among all walks by the fixed l and bounded degree. Discard `O_l(1)` walks meeting a common side. Indeed only finitely many f adjacencies are common and the paths otherwise stay inside f charts. The intervening labels need not lie in S.

All g charts encountered are compact **at the points of these paths**, in their own normalized quadrangle coordinates. In fact a prefix W has bounded norm and inverse, so `Λ(γ) W` has shortest row bounded below by `η/3^l`. Thus along the compact f path the g point has bounded cusp height: for `z` in the current f chart and primitive integral row b the height is `Im z/|v(z,1)ᵀ|²` with `v=p^(−1/2)b Δ γ W`. A quadrangle point with every such height bounded stays in a truncated compact. In particular for g chart change δ the relative matrix `M=p^(−1/2)δ⁻¹ Δ γ W` has bounded entries since it carries one point of a fixed compact to another (compact stabilizer).

Mark each crossed segment. At either interior endpoint of that segment the two crossing slits are sides of the very same f,g quadrangles containing the marked point in their closures: along an open segment neither chart changes. Thus each normalized crossing determinant of EISEN §11 (`a,b,c,d` divided by `√p`) is

    |det(M s,t)|

for standard primitive vertices s,t of the quadrangle. This uses the private-slit normalization of EISEN (8). It is bounded above. It is also bounded **below** by a positive constant: this is the absolute pairing of `s` with a row `v W` of M where `v` is primitive in the initial lattice (apply the primitive row perpendicular to t). Its length before W is bounded, so choose R larger than this uniform bound. The direction perpendicular to `W s` belongs to `B_l` (row action by `W⁻¹`; enlarge the radius throughout by a fixed constant if needed). Now apply (9). The parameters used to choose R depended on l,η and the compact charts, not ρ,ε.

On any directed primal path the number of marked segments is therefore bounded by a constant. Indeed at any such endpoint with a following crossing, the table of EISEN §12 increases `a` or decreases `d` by at least `min(b,c)≫√p`. Along the entire path `a` never decreases and `d` never increases; at marked endpoints both are `O(√p)`. Charge increments between the first and last such crossings, allowing O(1) endpoints and terminal segments. Use the normalized longest-mark height of EISEN §12, obtaining a nonnegative circulation of total weight `O(p)` giving each mark weight `≫1` (if no marks, the variation bound below is trivial).

Let d now denote the minimum switch distance of EISEN §11 and `L₀=d(O₋)`. Its positive jump is at most one on directed edges, hence the total weighted absolute jump is `O(p)` by circulation. The sum of absolute d-differences between anchor endpoints of the retained walks, weighted by walk probabilities, is consequently `O(p)`. For any cut strictly between `C log p` and `L₀−C log p`, both sides in S have `≫p^{4/5}` labels by §8.2, including the bounded joining-switch allowance. Apply §8.1 to the smaller side; the discarded walks cost only `O_l(1)`. Integration over cuts yields `L₀≤2C log p+O(p^{1/5})` (automatic if the interval is empty). Since `L₀` is four times the minimum odd winding, this proves the theorem.

**Remaining gap.** The bound uses the prime-level charts and the signed cover; in particular the sheet change fails at odd squares. It is not a constant and does not distinguish the minimum 3 at 4545 from 1. Even perfect expansion on the marked core in this argument still pays the `O(log p)` initial switch allowance and uses a sublinear number of anchors. There is no consequent claim about Type II positivity and no obstruction here to the minimum being 1 at every such prime.

## 9. A descent must make nonlocal changes (PROVED relative to classical class field theory and Chebotarev)

**Local rewrite test.** Given any fixed H there is a positive-density set of primes `p≡1 (840)` on which **every** hyperbolic loop of absolute trace `≤H` has winding zero. This applies at arbitrary cells, with arbitrary signs and lengths before cyclic reduction. The primes can even be required to have a Type II solution. Moreover, for any fixed finite list of hyperbolic projected words, on a positive-density set of such primes, every loop projecting on either tape to a conjugate of one of their powers `W^i`, `1≤|i|≤p^{1/2−ε}`, has winding zero (each fixed `0<ε<1/2`).

Thus replacing an arbitrary subpath by another with the same endpoints cannot change winding by two if their difference has bounded trace on this set, even if the move is chosen after seeing the entire graph. For instance no uniformly bounded number of letters on even **one** tape in the old and new segments suffices for a universal one-site descent. The difference loop is allowed to be signed. A parabolic difference makes a multiple of `(p−1)/2` turns by EISEN §5, not two at large p; the identity makes zero. This does not obstruct changes at unbounded trace, bounded numbers of runs with arbitrarily large exponents, or moving several cuts which do not separately have matched endpoints. In particular it is not an obstruction to the full §5 splice test. The point is signed differences anywhere, not a bound for winding-one returns at O: those already have `N>√p` by §10.

**Proof.** For every integer `3≤T≤H` put `K_T=ℚ(√(T²−4))` and `O_T=ℤ[(T+√(T²−4))/2]`, of conductor f in its maximal order. Impose complete splitting of p in the compositum of the narrow ray class fields of `K_T` of modulus `2f` with both real places and the cyclotomic field of conductor 840. These ray fields are Galois over ℚ by invariance of the modulus under conjugation. Take `p>H²+10`. By class field theory both primes above p have totally positive generators of norm p congruent to 1 modulo `2f` in the maximal order, in particular congruent to 1 mod `2O_T`.

Write `MX=YM` for the two projected loop words in `Γ(2)` as in §6, with M integral of determinant p and identity mod 2. At absolute trace T, the order `ℤ[X]` is isomorphic to `O_T`. The two generators give commuting-with-X matrices C in this order, determinant p, identity mod 2. Their kernels mod p are the two distinct eigenlines of X: its characteristic polynomial has distinct roots, and the reductions of the two generators vanish on opposite factors of the split order. The kernel of M is one of these. Choose C with that kernel. Then `M C⁻¹∈Γ(2)` by the adjugate argument of §6, conjugating X to Y. Conjugate projections imply zero winding: in EISEN (5) take powers and divide by the exponent, using the bounded defect of Φ and additivity of e. The argument works just as well starting with Y, using `adj M`.

For fixed hyperbolic words W include their absolute traces in the initial list. If the projection is conjugate to `W^i`, the same commuting matrices for W work as long as `W^i` is nonscalar mod p. The primes at most X for which some such power with `i≤X^{1/2−ε}` is scalar divide the product of a chosen nonzero off-diagonal entry or diagonal difference for each power. The logarithm of this product in absolute value is `O_W(X^{1−2ε})` by exponential growth, hence there are only that many such primes. The power assertion excludes parabolic W: a degree-one peripheral lift on one tape can have short projection there and still have nonzero winding.

The complete splitting condition has positive density by Chebotarev. If desired take a fresh prime `q≡3 (4)` unramified in the compositum and add `p≡−1 mod q`. The cyclotomic extension of conductor q is totally ramified at q and hence disjoint from the compositum. The added condition gives a Type II tuple via `(★)` with `u=1,B=(p+1)/q,C=(q+1)/4`. In particular these are not examples where descent lacks a destination. Repetition of the winding-one return gives inputs of odd winding greater than one.

**Quantitative variant** (PROVED rel. in addition to the preceding inputs, the standard prime ideal theorem under Dedekind ERH, Lean-checked ERH unrefereed as reported in `notes/z99/LIT_UPDATE.md` §1; application not formalized). At arbitrarily large primes `p≡1 (840)` every hyperbolic difference of nonzero winding has absolute trace `≫log p/log log p`. No Type II condition on these primes is used. Thus a change by two costs `≫log log p` letters on each tape along this sequence, measured on the difference loop, since a letter has bounded matrix norm.

Indeed take H growing and replace 840 by `840·2^b` with `H³≤2^b<2H³`. The compositum E has degree `n≤exp(O(H log H))`: each ray field has polynomial degree in H by the ordinary class number bound (Minkowski bound and at most `τ(m)` ideals of norm m in a quadratic field), multiplied by at most `4(2f)²` for the ray conditions. Only primes ≤`H+2` ramify for large H. Thus `log |disc E|≤exp(O(H log H))` by the standard different bound `v_q(disc E)≤n(1+v_q(n))` for a Galois extension. A prime splitting completely occurs by `exp(O(H log H))`: apply the ERH prime ideal theorem with error `O(√X(log |disc E|+n log X))` and take `X=exp(C H log H)` for sufficiently large absolute C. Discard degree ≥2 prime ideals and ramification at cost `O(n√X+n H)`; E is Galois, so an unramified degree-one prime suffices. The cyclotomic condition forces `p>H²+10` and growth, giving the assertion.

## 10. Simultaneous avoidance in *every* progression (PROVED rel. classical inputs, ineffective)

**Theorem.** There is an absolute `N₀` such that for **any** reduced progression `a mod m` contained in `1 mod 4` and **any finite list** `N≥N₀` there is a positive-density set of primes in that progression with **none** of those N present in the sense of §7. Neither m nor the size of the list is bounded in terms of `N₀`. The threshold is uniform, **not** the density. Here and throughout this section the list is fixed before sampling the primes. In fact one may prescribe any one Frobenius conjugacy class in a finite Galois extension B/ℚ with `Gal(B/ℚ)′` of exponent dividing a fixed power of two `e=2^b`, containing `ℚ(i)` with the class fixing i, if `N₀` may depend on e alone.

In particular there is an absolute Q divisible by 840 such that in **every** reduced subprogression of `1 mod Q` there are primes with arbitrarily large *least unbased winding-one trace parameter*, counting absence as infinity. This holds even with a **fixed small signed odd-winding hyperbolic loop trace** available throughout a chosen subprogression. Thus neither the reduced class of p in an arbitrarily fine fixed congruence test, nor the minimum signed odd trace, can supply even a finite choice of unbased winding-one traces there. This is a different obstruction from §9, whose complete splitting can kill the signed supply itself. For based Type II this finite-menu exclusion would be trivial since `p<4Cxy≤C(x+y)²≤N²` for a payment with `r=1`. No estimate here forces a growing list to miss at a specified p, or rules out using large trace directly; in particular this is **not** a lower bound for all solutions in terms of p.

**Why the consequence follows.** For `p>N` a winding-one circuit of parameter N has a projected element with trace `2−4N`, triangular mod p up to conjugacy, with a nonsquare eigenvalue z by EISEN (5). Since `(z+1)²/z=4−4N`, also `N−1` is nonsquare mod p. Take `Q=840` times the product of primes up to `N₀`, so this is impossible at `N<N₀`, by quadratic reciprocity. To require a signed odd loop, choose consecutive integers `s−1,s` each divisible exactly once by its own fresh odd prime outside Q (CRT). Prescribe `p≡1 mod Q` and prescribe both `s−1,s` nonsquare mod p by reciprocity and CRT, assigning all other prime factors positive sign. Then `F G^s` has trace `2−4s`, two eigenlines mod p by the discriminant, and nonsquare eigenvalues by the same identity. Conjugate onto the first coordinate line using `Γ(2)` mod p. This gives a loop of odd winding by EISEN (5), without positivity. One may also add `p≡−1 mod q` for another fresh prime `q≡3 (4)` as in §9, ensuring that a paid trace actually exists.

### 10.1. Individual and conditional costs

Take a finite list as in the theorem. Write `N=g²L`, L squarefree, and put

    R=sf(N(N−1)),   Δ=16 L(N−1),   w=ω(N(N−1)),

where sf denotes squarefree kernel and ω counts distinct prime factors. Thus `R>1`. By §§6–7 presence implies representation of p by one of at most `2^w` primitive forms `[−D,4gCD,−4C]`, `CD=L`, of discriminant Δ. Indeed D is odd and `(C,D)=1`. We may discard all primes dividing any of the discriminants. Use the narrow ring class field of the order of discriminant Δ in `K_R=ℚ(√R)`, with class group A. Proper representation of a prime by a given form restricts its Frobenius to at most two elements of A (the class and its inverse, by the classical primitive-form/narrow-ideal correspondence). Allow both even if they agree. Write `E_N` for membership in this union of at most `2^{w+1}` elements; it is conjugacy invariant.

We use the bounds

    |A| ≫ (N/g) / (log N)⁷,             |A[2]| ≤ 2^{w+O(1)},             (10)

where only the first has an exception: at most **one R per block** `M≤log N<M+1` may need a further loss of `N^{1/10}`. The second is classical genus theory for primitive forms of arbitrary positive nonsquare discriminant (at most one character per odd prime of Δ and at most two dyadic characters). For the first, the regulator for totally positive units is at most `log λ_N≤log(4N)` since `λ_N=(4N−2+g√Δ)/2` belongs to the order. The real quadratic order class number formula gives `|A|` comparable to `√Δ` times the associated imprimitive quadratic L-value at 1 divided by that regulator. Removing the conductor factors loses at most `O(log N)` by Mertens.

Here are details on the primitive L-value. Put `T=16 exp(2M+2)` so all the primitive conductors are ≤T. At most one primitive quadratic character of conductor at most T has `L(1,χ)<(log T)⁻⁵`, for T large. Otherwise take two such distinct characters χ,ψ and set `s=1+(log T)⁻⁷`. Then `L(s,χ),L(s,ψ)≪(log T)⁻⁵`: the derivatives are `O(log² T)` on `[1,s]` by absolute values up to T and partial summation using periodicity thereafter. Likewise `L(s,χψ)≪log T` using cutoff `T²`, since the product is nonprincipal. But `ζ(s)L(s,χ)L(s,ψ)L(s,χψ)≥1` by the nonnegative local coefficients, whereas the upper bounds give `O(1/log² T)`. This proves the assertion. Distinct R give distinct primitive characters. For the one possible exceptional R in a block use Siegel's ineffective `L(1,χ)≫cond(χ)^{−1/20}≫N^{−1/10}`. Thus the GRH bound of Littlewood would suffice throughout, but is unnecessary; Siegel alone for *all* terms would be too costly in §10.3.

Take the compositum of B and all these class fields, with Galois group G. Work with the uniform distribution on the lifts to G of a specified element of the class in `Gal(B/ℚ)`. It suffices to find one lift avoiding the events, by Chebotarev. Each class field is Galois over ℚ by invariance of the order and narrow principal condition; its subgroup A has index two and any element outside A acts by inversion on A (the ideal times its conjugate has a positive rational generator; cf. `notes/z81/S_U7_FORCE.md` §6). Thus `G′` projects onto `A²` in each such group. The subgroup `J=(G′)^e`, generated by e-th powers, fixes B, is abelian by its embedding into the product of the A's, and projects onto `A^{2e}`. Translation by J preserves our distribution. For `e=1` take B cyclotomic to get the progression assertion.

The power-of-two restriction matters for this argument since (10) controls only the 2-rank. With `e=2^b` it gives `|A/A^{2^j}|≤|A[2]|^j` and consequently

    Pr(E_N) ≤ exp(O_b(w+1)) g (log N)⁷/N.                            (11)

For the possible exceptional R of (10) multiply the right side by `N^{1/10}`.

Here and below exponent constants can be enlarged to absorb all absolute factors.

A stronger conditional estimate is central. For each prime `ℓ|R` choose `τ_ℓ∈G` acting on the square roots of squarefree indices S in the list by `√S↦(−1)^{[ℓ|S]}√S`. This is consistent: take the corresponding automorphism in the larger multiquadratic field generated by square roots of the individual primes and restrict it, then lift. Apply the endomorphisms `x↦τ_ℓ x τ_ℓ⁻¹ x⁻¹` of J successively for all `ℓ|R`. The image subgroup acts trivially on every class field indexed by S with `R∤S`, and projects onto `A^{2^{b+1+ω(R)}}` at each N indexed by R. Indeed each operation is either zero or multiplication by `−2` in the corresponding abelian coordinate. Thus even after conditioning on **any** positive-probability event determined by coordinates with `R∤S`,

    Pr(E_N | condition) ≤ δ_N := exp(O_b((w+1)²)) g (log N)⁷/N.         (12)

Here (12) is only needed and stated outside the possible exceptional R of (10). To see it just sample uniformly in each coset of the image subgroup and use (10). No independence of ring class fields, including their 2-parts, has been assumed.

### 10.2. Simultaneous avoidance and its cost

Call N regular if `w≤(log N)^{1/6}` and R is not the possible exception of (10) in its block. For regular N we may take `δ_N≤N^{−2/5}` once `N₀` is sufficiently large, by `g≤√N`. Combine all regular N of each index R into one event (their union) with cost `d_R=∑δ_N` over them. This is uniformly less than `1/2` by increasing `N₀`: for fixed R the `λ_N` are distinct powers of a single totally positive unit of norm 1, whose least generator greater than 1 is at least `(3+√5)/2` by integral trace. Thus there are `O(1)` per dyadic interval of N, uniformly. In particular we need not assume any uniqueness of N within a quadratic field.

Avoid the regular events in ascending R, **renormalizing separately on each coset**. For the image subgroup `J_R` in (12), let `u_R(x)` be the fraction of `xJ_R` avoiding the regular event at R. It is at least `1−d_R` pointwise by the same coset count. Multiply the current probability mass at x by

    1_{x avoids the regular event at R} / u_R(x).

This multiplier depends only on the joint coordinates indexed by R, since the averaging subgroup is fixed. Before this step the mass is constant on each `J_R` coset: every preceding multiplier depends only on a smaller index, hence a nonmultiple of R. The update therefore preserves total mass **on each coset**. In particular it leaves every marginal indexed by S with `R∤S` unchanged. The final distribution avoids all regular events and gives each exceptional N with index S probability at most

    Pr(E_N) · ∏_{R|S} (1−d_R)⁻¹.                                    (13)

This is not ordinary conditioning on all the regular avoidances.

The logarithm of the product is at most `2∑_{R|S}d_R`, which is `O_{b,ε}((log(2S))^ε)` for every fixed ε. Here is the accounting. Set `U=log log(10S)` and group regular terms by `M≤log N<M+1` with M integral. For `M≤U²` bound their sum by

    exp(O_b((M+1)^{1/3})) (M+1)^8,

using (12) and `∑_{n≤X}g(n)≤X(1+log X)` from `n=g(n)² sf(n)`. Summed over this range this is `exp(o_b(U))` as S grows. For `M>U²` there are at most `(1+ω(S))^{O((M+1)^{1/6})}` possible indices R, since each has at most `(M+1)^{1/6}` prime divisors. Each has `O(1)` terms by the unit bound. This costs `exp(O((M+1)^{1/6} U))`, beaten by `exp(−2M/5)` for large M in that range. The sum is bounded, proving the estimate.

### 10.3. Exceptional tail

We use the elementary weighted estimate, for every fixed `A≥2`,

    ∑_{X≤n<2X} g(n) A^{ω(n(n−1))} ≪_A X (log X)^{O_A(1)}.             (14)

Indeed write `n=d g²`, drop squarefreeness of d for an upper bound, and use dyadic boxes on d and g meeting this range. Fix the smaller-scale variable z and sum over the larger y, `Y≤y<2Y`, so `Y≫X^{1/3}`. Apart from `A^{ω(z)}` the exponential weight is bounded by `A^{ω(P_z(y))}` with `P_z(y)=y(zy²−1)` or `y(z²y−1)` of size `≪X³` and at most three roots modulo every prime. Restrict each sum to `n≥2`. For `0<|t|≪X³` we have

    A^{ω(t)} ≪_A ∑_{u|t, u≤Y, u squarefree} (A^{12})^{ω(u)}.

Take the product of the smallest `⌊ω(t)/12⌋` distinct prime factors, of size `≤|t|^{1/12}≤Y` for large X. Counting roots modulo u now bounds the y-sum of this factor by `O(Y)∏_{ℓ≤Y}(1+3A^{12}/ℓ)` over primes ℓ. Likewise `∑_{z≤Z}A^{ω(z)}≤Z∏_{ℓ≤Z}(1+A/ℓ)`. The weight g is bounded by twice its dyadic scale; (14) follows by Mertens since the product of the d-scale and the squared g-scale is `O(X)` and there are `O(log² X)` boxes.

In the possible exceptional R of (10) there are `O(1)` terms per block by the unit bound. The factor `exp(O_b(w+1))` in (11) is `N^{o_b(1)}` by the elementary maximal order bound for ω. Thus even allowing the extra loss and (13), these terms cost `O_b(exp(−M/3))` per block since `g≤√N`.

Finally for the remaining exceptional N the factor `exp(O_b(w+1))` of (11) is at most `O_b(A^w exp(−(log N)^{1/6}))` on choosing A large enough. On a log-block `[M,M+1)` as above, (13) costs `exp(O_b((M+1)^{1/12}))` since `S≤N²`. By (14) the resulting sum of exceptional probabilities is bounded by the tail from `⌊log N₀⌋` of

    ∑_M (M+1)^{O_b(1)} exp(−M^{1/6}+O_b((M+1)^{1/12})).

This converges, so taking `N₀` large in terms only of b makes the sum less than one. There is a lift avoiding every event, proving the theorem.

**Screen.** This is a simultaneous avoidance mechanism for *finite* menus of quadratic representations, not an independence assertion for the class fields. It is compatible with every fixed prime having a Type II solution at some other N. It does not apply to a finite menu of ET *periods*: a fixed period can generate unboundedly many different N as p varies.
