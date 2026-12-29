# TWINS — paying away from the inverse packets

## §0

Result: The CORNERS two-parameter family pays at a different trace. But outside `O(T^{1−10⁻⁶})` primes `p≡1 (4)` in `[T,2T]`, neither integral slot of **any** two-mark inverse packet, **even unreduced**, occurs anywhere in any ES solution. The same exclusion holds for every inverse packet of trace parameter `N≤T^{1/100000}`, with no mark multiplicity hypothesis. On the (13)/(16) subfamilies there are explicit Type I/II payments; within every fixed reduced progression in `1 (4)`, primes carrying a supplied twin (separately, singleton) at a suitable fixed trace realise each of the four patterns of two congruence tests with positive lower relative density.

Label: PROVED rel. [OFFAXIS](../z124/OFFAXIS.md) §§1–4 (packet and marked-word conventions, trace dictionary, and two distinct reduced orbits imply two marks), the ordinary Elsholtz–Tao parametrization of **all** prime Type I and II solutions as in [GEOM_LATTICE §2](../z84/GEOM_LATTICE.md), the divisor bound, PNT, finite-field polynomial Weil bound, Erdős–Turán and van der Corput second derivative estimate. No conjectural input; in particular **no** sieve for representations of primes by varying quadratic forms, GRH, or estimate from SEED. The tail in §3 counts possible inputs without even sieving for primality. The extension §§8–9 is PROVED rel. in addition to Dirichlet, quadratic ideal theory and the prime ideal theorem in narrow ray classes; no uniformity in the progression.

Scope: Prescribed-p payment on a subfamily; a power-saving **upper** bound on the transfer method, not on soluble primes, not an all-p supply theorem, and not an assertion that every prime has even one inverse packet. No statement about forward or shortest words. Purely asymptotic: the small-trace branch alone is empty below `T=18^{100000}` since `N≥9K≥18`, and (5) with cutoff below 18 gives no useful restriction there either. No computed onset, effectivity or optimisation of `10⁻⁶` claimed. No priority claim.

Review: cross-model Opus, all ACCEPT-WITH-FIXES on `f5a4d1fe7`: [A](../../data/z126/xreview/REVIEW_TWINS_OPUS.md) (`603c4ae53`) §§0–3,7 including the compression proof, with §§4–6 interfaces only; [B](../../data/z126/xreview/REVIEW_TWINS_OPUSB.md) (`0b2fd455d`) §§4–5 and interfaces, including resultant and discriminant checks; [C](../../data/z126/xreview/REVIEW_TWINS_OPUSC.md) (`fe9206406`) §§0–1,4–7 including curvature, with §3 exponents and §2 interface only. See A §2, B §3 and C §2 for their independent arithmetic checks, including §1, small twins and (9). Not a new audit of the upstream proofs. A F1–7, B R1–4, C F1–6 addressed below (notation, trace proof, scope, intermediate bounds; no claim of an effective onset; any CORNERS pointer is for the director). Those reports do not cover the edits or §§8–9.

Extension review: cross-model Opus [D](../../data/z126/xreview/REVIEW_TWINS_OPUSD.md) (`8d30e998d`), ACCEPT-WITH-FIXES on `62e5aaac6` for the additional §0 claims and §§8–9, including symbolic checks, the middle control, orbit separation, CRT and ray-class argument, taking §§1–7 as given. D F1–5 addressed (scope, attribution and inputs). The optional sample search in D is not needed here. No fresh review of these edits.

Triage: BARRIER-SCOPED / METHOD-CX; nonvacuity theorem §9

STATUS delta: none

|Screen|Application|
|---|---|
|F1 odd squares|Inverse packets have `(K/p)=−1` by OFFAXIS §1. In §1's first family `3p≡−1 (4K)`, `K≡2 (3)`. If `p=q²` then `(3q)²≡−3 (4K)`: impossible mod 8 for even K and, for odd K, at any prime factor `ℓ≡2 (3)` of K by quadratic reciprocity (such a factor exists). No argument about scaled solutions at squares.|
|F2 numerator eight|The paid identity uses `4mK=3p+1` with `K≡2 (3)`, without any extra factor of two. At 753001 the third denominator is odd. At 241 the available divisors of `(3p+1)/4=181` are both 1 mod 3; 131 is outside the prime class.|
|F3 composites|Primality enters the mark theorem, primitive reduced coordinates and the solution parametrization; no Type II inference at 4545. The elementary positive identity itself needs no primality.|
|F4 restricted|The escape is Type I at primes. The exclusion allows **all** ES solutions, including full Type II, not just ★, `II₁` or `I_q`; no inference from the failure of `II₁` at 3361.|

**Other screens.** The positive step uses an exact divisor at the given p; a fixed parametrization does not select a trace at another p. The estimates below deliberately go in the *opposite* direction to proving ES. No averages are used to infer a point at p. The B2 class condition is retained, no signed solution or subgroup hit counts. We neither identify a signed inverse word with a directed return nor identify global odd, symmetric or specified-center minima. The small-trace theorem on its own does not forbid large traces; the word calculation and tail remove that restriction only for twins.

## 1. Two actual escapes in the test family

For [CORNERS §4](../z125/CORNERS.md), put

    3p = 4K(36K−1)b(b+3) − (36K+1).

Integrality forces `K≡2 mod 3`, `3∤b`. Write `m=(3p+1)/(4K)`; this is a positive integer. With `u=(K+1)/3` we have the following solution (also independently pointed out by the director):

    (m u, m u K, p m K).

Indeed the first two reciprocals sum to `3/(mK)`. More generally, if `AB|(pv+1)/4=:D₁`, `v|A+B`, set `g=D₁/(AB)`, `C=(A+B)/v`. Then

    (gAC, gBC, pD₁)                                                    (1)

pays by substitution. For the present family a **second reading** is `v=3,A=1,B=m,g=K`: indeed `m=(36K−1)b(b+3)−9≡2 (3)`. Equivalently `(4K+1)/3≡−p mod 4K` is a divisor of `4K+1`, the Type I test at `(e,b)=(K,1)` in GEOM_LATTICE. The readings are distinct here since `m>K`.

At primes the two Type I traces are `m(K+1)²` and `K(m+1)²` by OFFAXIS §4. Both differ from `K[3(36K+1)]²`: the first has opposite parity since m is odd, while `m+1≥4(36K−1)−8>3(36K+1)`. At `p=753001`, `m=51341`, `K=11`, the first reading uses `u=4`; the second uses `C=17114`. The two traces are `7393104,28996010604` against `15603291`. Neither asks to retain the entries of the two reduced packets. The existing controls there test only those reduced packets. We will not infer an all-branches exclusion at this particular prime from an asymptotic.

## 2. Two marks compress the word

Fix a prime `p≡1 (4)`. Use OFFAXIS (1): positive integers

    K squarefree,   s=nh,   N=K s²,   x+y=s r,   4Kxy=ph+r²,   (h,r)=1.

An integral slot is `X=Kn x r` or `Kn y r`. Interchanging x and y lets us write the first throughout. Put

    F=4X−p=(4Kx²+r²)/h.                                                (2)

By OFFAXIS, `K>1`, `r` odd, `h≡3 (4)`, `p∤Knxr`, `(r,Kx)=1`. Also `(x,h)=1` by (2). The reduced choice has `x≤y`, `r≤2Ksx`, `X<p`. It is obtained by the two involutions `x↦sr−x`, `r↦4Ksx−r`. A two-mark trace here means one having the two passing marks of OFFAXIS §3 on its normalized cyclic word, in particular any trace with two distinct reduced inverse orbits. For the tail we only need **some** reduced orientation at the trace whose word has two marks. Changing orientation or doing a root exchange negates `τ≡−Kx/r mod h`; this reversal preserves the mark condition: replace every letter of W by its inverse without changing the order, which negates the first entry of its second column projectively and gives the reversal of `Z W A^{−n} W⁻¹` up to rotation. Changing τ by a multiple of h changes the conjugating outer B power only, as in OFFAXIS §2.

**Compression lemma.** Every twin has some `k≥1` and some positive `v≡3 (4)` determined by the two marks (`2k+1=μ/gcd(j,μ)`, `v=|P₂₂|` in the proof) such that

    h=vH,     H≡1 (4K n² v²),     H ≥ (K n² v²)^k.                     (3)

For fixed `K,n,v,k` there are at most `2k` possible H. When `k=1`,

    H=1+4K n²v²,     x±nv r≡0 (H)                                    (4)

for the reduced orientation. These are necessary conditions only.

**Proof.** Write `A=[1,0;2,1]`, `B=[1,−2;0,1]`, `Z=B^{−Kn}`. Number the `2μ` cyclic runs of `Y₂=Z W A^{−n} W⁻¹` from zero, μ odd. A mark at 0 means exponents at `0,μ` are `−Kn,−n` and all remaining exponents negate under reflection in 0. Take the other mark at `2j`, `0<j<μ`. Divide the exponents on B by `−Kn` and on A by `−n`, calling the resulting list `e_i`. Thus `e_0=e_μ=e_{2j}=e_{μ+2j}=1`. Reflection in each mark negates the list except at its two fixed positions.

Set `l=gcd(j,μ)`, `μ/l=2k+1`. The translation by `4j` (composition of reflections) generates translation by `2l` modulo `2μ`. Off multiples of l it preserves the list. On multiples of l it preserves or negates with a sign prescribed just by the positions: a fixed position in one reflection contributes + rather than −. Starting at `e₀=1`, the successive `4j` translates determine the entries at **every even multiple** of l. Starting at `e_μ=1` gives the odd multiples in exactly the same order translated by μ, with identical signs since the sign rule is invariant by μ. Hence the signs are unique given `k,j/l` (divide the indices by l), and `e_{i+μ}=e_i` on this sublist. Between successive multiples of l the original run strings therefore alternate `P,P⁻¹` where P is the first string of length `l−1`: this uses reflection in 0, the off-axis period `2l` and the fact the two letters alternate. In particular with `R=P A^{−n}P⁻¹`,

    W= R^{ε₁} Z^{ε₂} ... R^{ε_{2k−1}} Z^{ε_{2k}} P,
    ε_i=e_{il},     ε_{2k+1−i}=−ε_i.

The last identity uses reflection at 0 and translation by μ on the marked sublist. No outside strings are counted anew: only the `φ(2k+1)≤2k` choices of `j/l` matter for these signs.

Choose the projective sign of P to give second column `(u,v)` with v positive odd. In the ℚ-basis `((1,0),(u,v))`, Z and R are upper and lower shears with integral entries `2Kn v` and `−2n v`. Rescale the first coordinate by `1/√K`; the two entries become `t=2√K n v` and `−t`. In this basis let H be the lower-right entry of the product preceding P. That product is the first half times its transpose by the sign rule, so `H>0`. Before the rescaling, multiplication shows `H≡1 mod 4K n² v²` (every nonconstant term uses both entries). Starting at the second basis vector, each successive shear from the right increases the larger absolute entry by a factor at least `t−1`, alternating the larger position. Thus `H≥(t−1)^{2k}≥(K n²v²)^k`. In the original coordinates `|W₂₂|=vH=h`, proving (3), including `v≡3 (4)`. The empty-P possibility is thereby excluded.

At `k=1`, the column is `(uH+2Kn v ε₂,vH)` and `H=1+4Kn²v²`. By OFFAXIS (5), `W₁₂ r±2Kx≡0 mod h`. Reduce modulo H and cancel `2K`, proving (4). ∎

**Controls.** The CORNERS generator has the `k=1,v=3,n=1` shape: with `H=36K+1`, the two expressions `x+3r` and `x′+3r′` are `H(b+3)` and `Hb`, respectively, for the two listed roots. See §8 for the general cubic pairing, and review A §2 for both words at 753001 and at [OFFAXIS §5](../z124/OFFAXIS.md)'s `p=16101961`. The latter twin has `k=1,v=3,n=6,K=11,H=14257`: `x−18r` is `−7H` for `(11,5545)` and `7H` for `(99817,1)`. Both slots of the root-one orbit pay, so retention genuinely occurs; the exclusion is not pointwise.

## 3. Large twin traces are sparse even without a prime sieve

**Tail lemma.** For `T≥2, N₀≥1`, the number of primes in `[T,2T]` having any twin trace `N>N₀` is

    ≪ T^{o(1)} (T N₀^{−1/6} + T^{3/4}).                              (5)

Throughout, `o(1)` refers to T and is uniform in N₀. Choose a reduced point at each such trace. Since `xr≤2T/(Kn)` and `F≥1`, (2) gives `K n² h≤K n²(4Kx²+r²)≤5(Knxr)²≪ T²`. Thus `N≪T⁴`, `k≪log T` and all parameters are polynomially bounded. There are `O(T^{3/4+o(1)})` possible tuples `K,n,v,k,H`:

* For `k≥2`, (3) gives `(Kn²)³ v⁵≪T²`. Sum `K≪T^{2/3}/(n²v^{5/3})` and use the `O(log² T)` multiplicity from k and H.
* For `k=1`, (4) gives `H≤x+nv r` since `x=nv r` would contradict `(x,h)=1` and `v≥3`. Thus `4K n²v²≤x+nv r≤2T/(Kn)+2Tv/K`, giving `K² n² v≪T`. Also `K n² v^{3/2}≪T` by the general bound. Multiply `(K² n² v)(K n² v^{3/2})²≪T³` and take fourth roots to get `K≪T^{3/4}/(n^{3/2}v)`, summable up to a logarithm.

For each tuple, by (2), `r/x` is a root of `−4K mod h`, with at most `2^{ω(h)}` choices since h is odd and coprime to K. In one such class and a dyadic box `x∼U₃, r∼V₃`, primitive pairs give distinct rational slopes separated by `≥h/(4U₃²)` (their cross determinant is a nonzero multiple of h). The count is `≪1+U₃V₃/h`, with `U₃V₃≤2T/(Kn)`. The first term was just accounted for. To sum the second over `N>N₀` use

    N^{1/6}/(K n h) = K^{−5/6} n^{−2/3} h^{−2/3} ≤ K^{−3/2} n^{−2} v^{−2}

by (3). Sum the convergent majorant and absorb logarithms and the root count into `T^{o(1)}`. Each pair fixes p, proving (5). This does **not** preclude a positive density coming from a single small trace.

## 4. Small trace, small or moderately large integral slot

Write `ε=1/100000`. In §§4–6 fix `K,n,h` with `N≤T^ε`. We bound the primes in `[T,2T]` at which **any** packet at these parameters has the displayed X in an ES triple. There is no reduction requirement on this X. We can sum over parameters at the end, at a cost at most `T^{3ε}`.

Suppose first `X≤T^{11/10}`. Then (2) implies `x,r≤2T^{.55+ε/2}=:U₄`. If X pays, some `D|X²` satisfies

    F | 4D+1       or       F | D+X.                                   (6)

Indeed X is a p-unit. The ET parametrization in GEOM_LATTICE §2 covers every Type I triple: order the two p-units so `X=gAC, Y=gBC, pZ=pgAB` as in (1), giving `F|4gA²+1`. In Type II, `F/X` is a sum of two unit fractions in lowest combined terms since `(F,X)=(p,X)=1`. Thus `F|a+b` with `ab|X` by the same dictionary (or take a,b to be the coprime parts of those denominators); multiply by `X/a`.

Write `r=t₀t₁t₂`, `D=d t₁ t₂²` with `d|(Knx)²`. This covers all divisors by distributing the copies of each prime of r among three bins with exponents 0,1,2, even if `(r,n)>1`. Fix x, d, and the two factors other than a largest `t_i`. Their product is at most `U₄^{2/3}`. In the variable `z=t_i`, `hF=4Kx²+r²` is a positive constant plus a positive multiple of `z²`. Neither right-hand polynomial in (6) has a common root with it. For `D+X` all coefficients are nonnegative and the linear coefficient is positive, while the two roots of `hF` are nonzero and purely imaginary. For `4D+1` only `i=2` needs checking: a common root would force `(t₀t₁)²=16Kx² d t₁`, impossible since r is odd.

Consequently F divides a nonzero integer resultant of polynomial size in T, giving `T^{o(1)}` choices for F and then z by (2). Here we use only the integer Bézout identity for the resultant, not division by leading coefficients. Each tuple fixes p. The total is

    ≪ U₄^{5/3} T^{o(1)} ≪ T^{.92}                                      (7)

for large T. This step alone covers all reduced smaller slots, but does not yet exclude going arbitrarily far out either branch.

## 5. Large integral slot, long Type I variable

Now suppose `X>T^{11/10}`. Type II would force `X≤p/2` since `4/p≤1/X+2/p` there, impossible at large T. For Type I use

    X=gAC,   Y=gBC,   Z=gAB,   4gAB=pH₅+1,   A+B=H₅C,
    j=4Y−p,   H₅ j=4gB²+1,   F j=p²+4gC².                            (8)

Here the triple is `(X,Y,pZ)`; H₅ and j are new variables, unrelated to the compression lemma. We have `Y≤p` since `1/X+1/(pZ)≤2/p`. Thus `gC≤2T`, and `F≪T²`, `X≪T²`. The large-X branch is the reason for the next two arguments; a bound on the *least* denominator would not suffice.

If `C>T^{1/20}`, fix `g,B` with `gB≤2T^{19/20}`, and a divisor j of `4gB²+1`. Then `H₅` is fixed and

    X=gC(H₅C−B),     p=4gBC−j,     F=4X−p.

By (2), a necessary condition is that

    K (N F²−16X²) = [Kn(4Kx²−r²)]²                                   (9)

be square. As a polynomial in C the left side is a separable quartic. In fact `√N F±4X` have no common root since at `X=0` we have `p=−j` or `−1/H₅`. Their discriminants are `16g(gB²−N∓√N)`, both nonzero as N is nonsquare. Both have degree two.

For completeness the number of C in `[1,L]`, `L=2T/(gB)≥T^{1/20}`, passing this square test is `≪L^{2/3} T^{o(1)}`. Use primes `q∼L^{1/3}` omitting 2 and divisors of the nonzero leading coefficient and discriminant (polynomial height in T). By PNT there are `L^{1/3−o(1)}` primes left. At a nonzero square, the sum of the Legendre symbols over these primes is at least half the number of primes for large T since the integer is polynomially bounded; zero values cost at most four since this is a nonzero quartic. Sum the squared symbol sum over C. Diagonals cost L per prime. At two distinct primes the complete sum over their product is `O(√(q q′))` by CRT and Weil, hence the interval sum is `O(L/√(q q′)+q q′)`. Dividing by the squared number of primes gives the bound.

Sum over the `T^{o(1)}` divisors j per pair and the pairs `g,B`. Since `L^{−1/3}≤T^{−1/60}` and `Σ L≪T log² T`, the total is `≪T^{1−1/60+o(1)}`.

## 6. Large integral slot, short Type I variable: the whole unreduced branch

Let `C≤T^{1/20}`. From (8),

    ||p²/F||_{ℝ/ℤ} ≤ 4g C²/F ≤ 8T^{1.05}/F ≪ T^{−1/20}.                           (10)

Count this directly on the **reduced** pair; no loss for the height of the actual retained slot.

Let `(u,w)` denote the reduced `(x,r)` before all exchanges, and put

    U=2√K u,    V=w,    λ=√N+√(N−1),    d=λ−λ⁻¹,
    U=a+b,      V=λ⁻¹a+λb,             p=d²ab/h.

The last identity follows from `ph=2√N U V−U²−V²`. Hence a,b are positive. Reduction gives `u w≤2T/(Kn)`, `2u≤nh w`, `w≤2Kn h u`. Thus `U,V≪T^{1/2+ε}` and

    T^{1/2−2ε} ≪ a,b ≪ T^{1/2+ε}.                                    (11)

Any exchange replaces one of U,V by `2√N` times the other minus itself, in these scaled coordinates. Therefore the transformed coordinates `2√K x,r` in some order are consecutive entries of

    W_i=λ^i a + λ^{−i} b,    i∈ℤ.

They start at `W₀,W_{−1}`. In view of (2), (11) and `F≪T²`, it suffices to take `O(log T)` indices. For the pair `W_i,W_{i−1}`,

    F=R a² + S b² + 4ab/h,       R=(1+λ⁻²)λ^{2i}/h,
    S=(1+λ²)λ^{−2i}/h,           R S=4N/h².

Fix a dyadic interval `L≤F≤2L` with `T^{11/10}≪L≪T²`, and put `J=T²/L`, so `1≪J≪T^{.9}`. Interchange a,b and R,S together if necessary so `R≥S`. Then `R≫T^{.1−2ε}`, `S≪T^{−.1+3ε}` by (11). We now count integers V at fixed u, retaining the inequalities (11), `T≤p≤2T`, `L≤F≤2L`, the box on V, and a dyadic interval for b. These restrict V to `O(1)` intervals by their bounded degrees. Use only these real conditions and (10), not integrality of p or primality.

**Curvature.** On each interval the function `φ=p²/F` has

    |φ′| ≍ J/(d b),      |φ″| ≍ J/(d b)²,                              (12)

where differentiation is in V. Indeed `a′=−b′`, `|b′|=1/d`, and

    φ= d⁴ b²/(h² R) · (1+E)⁻¹,   E=(S/R)(b/a)² + 4b/(hRa).

Here `E≪T^{−.1+6ε}`. For `q=1,2`, `|E^{(q)}|≪ E d^{−q}(1/a+1/b)^q`, so the relative derivative errors compared to differentiating the pure square are `O(E(1+b/a)²)=o(1)`. This gives (12) since `φ≍J`. In particular `d b` is between constant multiples of `T^{.5−2ε}` and `T^{.5+2ε}`.

For `J≤T^{.2}`, the first derivative and monotonicity bound the integer count in (10) per interval by `O(J+T^{.45+2ε})`: there are `O(J)` possible nearest integers, each with a preimage interval of length `≪T^{−.05}d b/J` using the dyadic b bound. For `J>T^{.2}`, use Erdős–Turán through `M=⌊T^{.02}⌋`. For each `1≤m≤M`, the second derivative estimate gives

    |Σ_V exp(2πi mφ)| ≪ T^{.5+ε} √(mJ)/(d b) + d b/√(mJ) ≪ T^{.462},

where b denotes its dyadic size. This uses (12), which localizes the second derivative between constant multiples of one scale. Thus the count in (10) is `≪T^{.5+ε}(T^{−.05}+M⁻¹)+T^{.462}log T≪T^{.481}` per interval for large T. Summing over `u≪T^{.5+ε}` and the logarithmic choices gives `≪T^{.982}`. This includes the furthest possible retained coordinate, not just boundedly many exchanges.

## 7. Conclusion and limits

By §§4–6 and the parameter count in §4 the small-trace exceptional set is `≪T^{.984}`. Apply (5) with `N₀=T^{1/100000}`. Since `1/600000>10⁻⁶`, this proves the §0 claims. In particular, even if a twin trace is supplied by another theorem, any proof that insists on **one old integral denominator** (or on one of the two marks having reduced root 1, which supplies both) can only pay at a power-sparse set of primes. This includes OFFAXIS (7) on both sides, after every exchange. It does not exclude using both inventories to design a **new** denominator.

There is no implication from such an upper bound to ES at a prescribed prime. At a single mark the tail argument fails: the divisibility and growth (3) cost a second reflection. A Type I solution itself supplies a packet with `r=1`, but then `N=K(x+y)²≥4Kxy=ph+1>p` automatically. The content of the small-trace theorem is the exclusion at `r>1`, even unreduced and even when only one slot would be retained.

## 8. Leaving both slots: a weighted middle and a singleton counterpart

We identify standard Type II congruences in the packet data. The arithmetic contribution of the packets is the residue and, for the cubic pair, a formula for the new slot. The remaining divisibilities are additional hypotheses, **not** forced by having the packets. The cubic parametrization below was also independently found by the director. Put

    v≡3 (4),   S=4K n² v²,   A=S−1,   H=S+1,   h=vH.

**Cubic pair.** In (4) swap x and y if needed to get `x+nv r≡0 mod H` (since `x+y=nh r`). Then

    b=x,    a=(r−4Knv b)/H,    w=b+nv a=(b+nv r)/H,
    r=4Knv w+a,    r′=4Knv b−a,
    pv=4K A b w−H a²,    F_b=(4K w²+a²)/v,   F_w=(4K b²+a²)/v.       (13)

Here a is an odd integer of either sign. Indeed `nv` is a unit mod H and `4Kn²v²≡−1 mod H`. Substitute in (2) to get (13), where `F_b=4Kn b r−p` and `F_w=4Kn w r′−p`. In particular `r′>0`. Conversely given b,w positive, `w=b+nv a`, and the equation for pv, these identities imply positivity of both roots. Setting the other ends to `nh r−b` and `nh r′−w` gives the packet equations, including positive ends. We still require `(a,v)=1` and `p∤H` here to give coprimality with h: the roots are `±a mod v` and `4Knv` times b,w respectively mod H; neither b nor w can share a prime of H by (13). For a supplied OFFAXIS packet these conditions already hold. For a converse construction require K squarefree and `p≡1 (4)` prime, as before.

These two packets are in *different* orbits. Modulo v the two `τ=−Kx/r mod h` are opposites since `b≡w (v)`, while modulo H they agree. All these residues are units, and the two exchanges only negate τ. Thus neither orientation nor reduction can identify them. One need not assume that both displayed packets are reduced.

Let `t=K n² v` and `B=4K b w−a²`, so `A=4tv−1`. Cross the two inventories **before** testing divisors:

    pv+2a²=A B,    (b X_b + w X_w)/(b+w) = t B,                        (14)
    X_b=Kn b r,    X_w=Kn w r′.

The first identity is immediate from (13); in the second, the correction to `4Kt b w` is `Kn a(b−w)=−t a²`. If `2a²|t`, the weighted middle itself is an ES denominator. More generally let `c>0`, `a²≡c² (A)`, `2c²|t`, and put

    B_c=(pv+2c²)/A = B+2(c²−a²)/A.

Then the Type II solution is

    (t B_c,   p t v,   p t v B_c/(2c²)).                              (15)

Multiply the sum of reciprocals by `p t v B_c` to see `pv+B_c+2c²=4tv B_c`. This is the standard Type II identity with `2c²|t` and `4tv−1|pv+2c²`, valid without packets. The extra parity condition matters, not just the root's square class. Taking `c=|a|` gives (14)'s payment when `2a²|t`; `c=1` works for even t when `a²≡1 (A)`, even if `a²` is huge. The transfer by itself does **not** solve all cubic pairs (for the CORNERS parameters t is odd). When `v|K+1`, the separate test `a²≡1 (4K)` gives (1) with the opposite factors 1 and K since `pv≡−a² mod 4K`.

**Middle control (direct substitution).** `K=17,v=7,n=2,b=194,a=1` gives `w=208,r=198017,r′=184687,h=93303`, both roots prime to h, and `p=5224060249≡289 (840)` (primality by trial division through 72278). The two slots `1306120132,1306106464` give `X=1306113060` strictly between them in (14). Here `t=476`; use (15). The `1,K` Type I payment at v is unavailable since `7∤18`. This is a fixed example, not a check of the asymptotic in §7.

**Singleton.** Now take an arbitrary inverse packet at `h=v` instead. For comparison with (14) put

    δ=r−2Kn v x,     D=K n² v²−1=N−1,
    pv+δ²=4K D x².                                                    (16)

This is square completion, not a second mark. For **even** n and `δ²≡1 (D)`, set `t₀=Kn²v/4`, `B₀=(pv+1)/D`. Since `D=4t₀v−1`, the same addition gives a Type II triple

    (t₀ B₀,   p t₀ v,   p t₀ v B₀).

This too is standard Type II whenever `4t₀v−1|pv+1`; (16) gives the residue, not the hit. Again if `v|K+1`, `r²≡1 (4K)` suffices separately for Type I at 1 and K in (1). For prime v this is necessarily a singleton by the common h of OFFAXIS §3 part 1 and (3). Neither this square completion nor (14) is a source theorem at a given prime. They isolate exact residues in different moduli; the next argument shows why the other test cannot simply be deduced from either one.

## 9. The two exact tests can be switched independently

**Theorem.** Fix any reduced class `p≡p₀ (M)`, `4|M`, `p₀≡1 (4)`. There are fixed parameters `K,n,v` as in §8, v prime, such that in this class all four truth patterns occur on sets of primes of positive lower relative density for each of the following **separate** experiments:

* Two different reduced orbits at `h=vH` supplied by (13). The tests are `4K|pv+1` and `A|pv+2`, respectively the `1,K` Type I payment and the `c=1` version of (15).
* A single orbit at `h=v` with the tests `4K|pv+1` and `D|pv+1` in the singleton paragraph.

Each test is just a congruence on p. The point is positive lower density **with the prescribed packet at the fixed trace**, not independence of congruences on unrestricted primes. There is no uniformity in M. In every pattern, one may require that **no** ES solution uses **any** of the old integral slots at that trace, including every unreduced branch. In the patterns with a pass, there really is a transfer to new slots. No claim of necessity of either test, no joint prescription between experiments, no expansion or primality hypothesis about varying parameters. In particular these are nonvacuous obstructions to retention *even with supplied twins* in each hard class. Compare [SEED](SEED.md) for a different question: primes with **no** twin at any trace.

**Elementary setup.** Take `n=M`, a prime `v≡−p₀⁻¹ mod M` and then a prime `K≥5`, `K≡−1 mod v`, `K∤M`, by Dirichlet. Thus `v≡3 (4)` and `v∤M`. Write `s₀=(v+1)/2` and take `b=v z+s₀ a`. Consider the following two integral binary quadratic forms in `z,a`:

    Q₂=(4K A b(b+nv a)−H a²)/v,     Q₁=4Kn b a−(4K b²+a²)/v.          (17)

The subscripts are the intended numbers of orbits. Integrality uses `4K s₀²≡−1 (v)` and `A≡−1, H≡1 (v)`. Each form is primitive. Its leading coefficient is respectively `4K A v` and `−4K v`; the constant-in-z coefficient is odd, and is nonzero modulo each odd prime of K (also of A in the first case since `H=A+2`). The mixed coefficient modulo v is `−8K s₀`, nonzero. The discriminants by expansion are `16K(N−1)` with `N=Kn²(vH)²` and `N=Kn²v²` respectively. These are positive nonsquares since K is prime and coprime to `N−1`.

Use these congruences, compatible by CRT in `z,a`. In both experiments impose `a≡1, b≡0 (M)` so the value p is `−1/v≡p₀ (M)`. At v set `a≡1` and choose z to make the value a unit (the mixed term is nonzero). Set `a≡1` or `2 mod K` as the first test is to pass or fail, using `pv≡−a² (4K)` and a odd. Independently set `b≡0` and `a≡1` or `2 mod A` for the second test at `Q₂`, or `mod D` for the second test at `Q₁`. Here `A,D` are odd, larger than 3 and each coprime to `M v K`; they are not used simultaneously. The values are units there since `pv≡−2a² (A)` or `pv≡−a² (D)`, respectively. This switches exactly the indicated tests.

The prime representation fact below gives a positive lower relative density of primes represented in each prescribed vector class. Discard finitely many primes dividing the parameters. In `Q₂=p`, b and `w=b+nv a` have the same strict sign by (13); in `Q₁=p`, b and a likewise. Negate both variables if necessary, preserving the square tests and all required units. The first construction now gives (13), the second gives a packet by `x=b,r=a,y=nv a−b` (positivity follows from `4K b y=pv+a²`). In the first case §8 separates the orbits and OFFAXIS §3 part 2 bounds their number by two. In the second, OFFAXIS §3 part 1 pins the prime h at this trace, precluding two marks by (3). This proves existence with the stated patterns. For the **additional** no-retention conclusion invoke §§4–7: the traces `Kn²(vH)²` and `Kn²v²` are fixed independently of p, so deleting the small-trace exceptional sets costs zero relative density. ∎

**Prime representation fact (relative to the prime ideal theorem in narrow ray classes).** A primitive integral binary quadratic form Q of positive nonsquare discriminant Δ, on any specified vector class modulo L at which its value is a unit mod L, represents a positive lower relative density of rational primes on that class. This is classical Weber–Hecke theory, not a novelty claim. For the analytic input use the prime ideal theorem for the finite-order Hecke characters of the narrow ray group (classical framework: E. Hecke, *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*, Math. Z. 1 (1918) and 6 (1920)); character orthogonality gives the ordinary prime ideal asymptotic divided by the ray class number in each class. We give the reduction accounting for possible nonmaximal order and signs. Compare the imaginary quadratic construction in [RAW §2](../z112/RAW.md).

By a unimodular change of variables give Q a positive leading coefficient e coprime to Δ. Indeed choose a vector making Q a unit at each prime dividing Δ (primitivity and evaluation at `(1,0),(0,1),(1,1)` suffice), take a CRT lift in the open positive cone by rounding a large vector there, and divide by the vector gcd. Complete to a basis and transform the specified class accordingly. Write `Q=e u²+B u w+C w²`, `β=(B+√Δ)/2` in the maximal order O. Its order `ℤ[β]` has index f with `f²|Δ`. The ideal `I=(e,β)` of O has norm e: reducing modulo e gives the same ring as in `ℤ[β]` since `(f,e)=1`, and further killing β leaves `ℤ/e`. Hence `[I:eℤ+βℤ]=f`.

Choose a representative `u₀,w₀` of the prescribed class with Q-value prime to `LΔ`, again by CRT at additional primes. For `α=e u₀+β w₀` one has `Norm α=e Q(u₀,w₀)`. The integral ideal `J₀=(α)I⁻¹` has norm `|Q(u₀,w₀)|`. For convenience take the representative in the positive cone too. In its narrow ray class modulo `LΔ O` take degree-one prime ideals J; up to norm Y these number `≫Y/log Y` since higher degrees cost `O(√Y)`. Then `J/J₀=(γ)` with γ totally positive and γ congruent to 1 locally at the ray modulus to its full powers. Thus `γα∈I` and `γα−α∈LΔ I` by localization. This last lattice is in `L(eℤ+βℤ)` by the index calculation, so `γα=e u+β w` in the required class. Its norm is `e Norm J`, with positive sign. At most two such primes J lie over a rational prime, proving the fact. ∎

**Remaining gap.** The shifts in §9 are fixed by design. At an arbitrary prime no source of either congruence is given. Even for a supplied cubic pair the weighted middle may require a genuine new factor: the conditions on c in (15) ask for a square divisor `2c²|t` whose square residue is the prescribed one modulo `4tv−1`. One can change that modulus by factoring `pv+2a²`, but a method must then still control the new residue and divisibility at this same p. The old slots are not a general fallback.
