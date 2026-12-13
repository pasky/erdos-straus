## §0
Result: Pooling factors from one arbitrary exact Type II answer at **every** smaller odd nonsquare need not supply even an ordinary triple, at p=3529 (§2). Label: CERTIFIED (§2 Python plus Opus independent C direct y-loop at 3529 and two complete donor enumerators; Opus two-donor check in Python).
Result: §4 shared-gap collision misses at 2521; §5 exact one-step common-translation criterion (5.1) for Type I at primes p≡1 (4); λ=2,3 rays pay at the 14 listed primes but both miss 1009. Label: PROVED (criterion, elementary); CERTIFIED (2521 and 1009 misses, lane Python plus independent Opus replay); EVIDENCE (14 examples).
Scope: A failed induction on all odd nonsquares with unrestricted recombination of the supplied letters' prime factors; not a restriction on ES itself, a bound for large p, or a no-go for additive constructions. The further tests concern shared gaps (§4), common translations (§§5–6), and a specific near-root choice (§§7–8), not arbitrary Type I strategies.
Result: All smaller binary donors fail together at 1801 (§6); at every large hard p a λ=3 construction attains both first roundings with prescribed least-nonresidue content and many correct low bits, but §8 excludes exact payment by this construction for almost all p. Label: CERTIFIED (§6 at 1801, Python plus Opus C sweep and independent factor-pair check); PROVED (§6 unrestricted equivalence, §§7–8 elementary with Burgess only to supply a small negative prime, PNT in progressions for relative density).
Review: cross-model (Opus, `data/z96/xreview/REVIEW_CONV_OPUS.md` through 21f53e9de, `data/z96/xreview/REVIEW_CONV_R1B_OPUS.md` through cda8a82ce; ACCEPT-WITH-FIXES, F4 and §0 corrected); §§6–8 and the R1b follow-ups at b21416a2e accepted in `data/z96/xreview/REVIEW_CONV_R1C_OPUS.md`.
Triage: METHOD-CX
STATUS delta: none

## 1. Input and preflight

Fix a prime p in 𝔐. Use the exact algebraic Type II equation at **any** odd q:

    4abcd = a+b+qc,    x=abd,    k=4x−q,    k | a+b.

This pays the denominators `(x, qacd, qbcd)` without any coprimality hypotheses. At a prime target all solutions so obtained are Type II. Recovering an integral d requires `ab|x`, not just individually `a,b|x`. The tie for a prescribed a,c,d is `4acd−1 | pc+a`; equivalently `4acd−1 | p+4a²d` (`Z58_CONVF.md` §1). The latter shift cannot simply be fixed by knowing that the label is a Jacobi nonresidue.

`Z58_CONVF.md` §4 and `Z59_MSPLUS.md` §5 rule out no general induction; but small-shift norm constraints also hold at squares, and an (★) solution need not persist on products. The polynomial equation scaling in `Z59_CONV2.md` §4 cannot get into p from q<p. The moving cyclotomic extraction in `notes/z75/CONJS_GEN.md` §1 depends on a specific relation between a shift and a power. `AMPLIFY_EXCEPTION.md` §3 and `notes/z91/AMPLIFY.md` §§5–10 test specified affine transports and changes of ratio at a slot; the latter's hard-only adversary doesn't supply answers on every smaller odd nonsquare. `notes/z93/DIRECT.md` §10 has signed weights even using the whole lower range; `notes/z94/STANDARD.md` §2 needs auxiliary expansions, not CONV-II. Retaining even a single factor of the special product p²−4 in the label fails at 29761 (`notes/z95/INTERIOR.md` §8). I tried dispensing with a retained label, a prescribed affine relation and all provenance constraints at once.

## 2. First-failure induction: simultaneous use of all the smaller inputs

Suppose induction gives a tuple `(a,b,c,d)` at each smaller odd nonsquare q (excluding 4545 if in range). A strategy would be to use factors from several such answers to synthesize a target slot X **and** a split, e.g. `AB|X`, `4X−p|A+B`, or the corresponding ordinary mixed split. This would avoid needing the same modulus or even a common divisor between a donor and the output label. Test it generously: supply **every prime factor of all four letters of every answer**, with arbitrary reuse, multiplication, cancellation, and p itself (no new primes from constants). Even the output type needn't be specified. Can one force x,y,z supported on these primes, with `4xyz=p(xy+xz+yz)`, independently of the choices of the inductive witnesses?

**Counterexample.** At p=3529 (169 mod 840), set

    T = {17,31,37,89,179,181,307,509}.

For **every** one of the 491 prime and 1243 composite donors there is an answer with `gcd(abcd,∏T)=1`. Choose all these answers simultaneously. Yet each of the 24 unordered ordinary triples at p has a denominator divisible by a member of T. Indeed the intersections of the support of xyz with T are the eight singletons (in displayed order, multiplicities 11,1,2,3,1,2,1,1) and the pairs `{17,509}`, `{37,307}` once each. Thus even allowing *all* primes outside T for free fails. Each of the eight exclusions matters for this certificate.

**Replay.** `ulimit -v 1000000; timeout 12 uv run --offline --no-project python scripts/z96_conv.py`. For donors only existence is needed: the code returns and verifies actual letters, using `k≤x+1` from `a+b≤ab+1`. For sorted positive target denominators `x≤y≤z`, `p/4<x≤3p/4`, hence p∤x. Put `e=4x−p`; then

    (ey−px)(ez−px)=(px)².

Both factors are positive. As p is prime, enumerate `ey−px=p^i D`, `i=0,1,2`, `D|x²` by a loop to x with complements. The two quotients determining y,z must be integral and sorted. This counts ordinary triples directly, including both types. The program checks the original integer equalities. No independence of different witnesses or probabilistic claim.

**Precisely what fails.** This is an all-answers test, not the assertion that no *well-chosen* answers suffice. Normalizing the q-containing denominators by q is essential; if the raw donor indices themselves were thrown into the multiplicative pool one would already have every prime <p. New primes from `a+b`, from evaluating a fresh label, or from factorizing a new shift at p are **not** ruled out. The test only applies to an induction intended to work already at 3529, not beyond an arbitrary base interval. For discovery I used the largest prime factor of each Type II x, then added factors to meet the remaining ordinary triples. There is no estimate on failure frequency here.

**Recovery at this p (not a minimality assertion).** Permit also the donor gap k (a single subtraction `4x−q`, or `(a+b)/c`). Then just the two composite inputs **543 and 3105** suffice, whatever answers are supplied, even without prime factorization. Sort the two initial letters in each answer. At 543 one has `(x,k)=(136,1)` or `(140,17)`; at 3105 the tuple `(A,B,C,D)` is necessarily `(2,13,1,30)`. Take `r=x/8` (with `8=A³`) in the first case at 543, `r=k` in the second. Then `(1,B,A,A²r)=(1,13,2,68)` pays exactly: `4·884−3529=7` and `1+13=2·7`. These donor assertions are exhaustive via `boundary()` in the same replay: `q/4<x≤(q+1)/3` by `k≤x+1`, then loop over every `a≤b` with `ab|x`. This is a sharp distinction for the finite test only: the two donors were picked **after** the target split, so it is not an independent construction at a general p.

## 3. Screens

| `data/z58/screens/` | Check |
|---|---|
| F1 odd squares | Not donors. Every exact Type II answer requires `(q/(4acd−1))=−1` (Jacobi, `Z58_CONVF.md` Lemma 1.3); this does not exclude ordinary scaled triples on squares. |
| F2 C-even zeros, 8/131 and 8/241 | No C-even restriction. Even the donor supply for numerator 8 fails at 131 and 241, which are in the donor range at 4. The paid test uses `4x−p`, not `8x−p`; no uniform transport inferred. |
| F3 composite zeros | 105 is included, e.g. `(3,3,2,3)` avoiding T, not coprime or on the union of the two lines; 4545 is above p and excluded by the induction hypothesis. No inference from ordinary solubility to exact Type II. |
| F4 (★) and G* prime zeros | Full answers, e.g. 409 and 577 included. No one-line or grammar claim. |

B1–6: the input family grows, and there is no mean over p, polylog search bound, positive-density estimate, coset coverage or fixed finite menu in the attempted induction. The obstruction uses the exact full B2 tests at one integer, not just character parity. It leaves the positive direction open. The next approach needs an independent source of **new** prime factors tied to the paid split, not merely more multiplicative combinations of the answers.

## 4. R1b: the shared-gap collision fails

For each smaller odd nonsquare `q≡p mod 4` try shifting its slot x by `(p−q)/4`. This preserves `k=4x−q`, so one can combine answers with the same k or try entirely new factors of the shifted slot. Even arbitrary refactoring cannot force success from one arbitrary answer at each q: at p=2521 the exact Type II gaps are `{23,31,55}`, and at each such q at least one answer avoids all three (CERTIFIED, `gaps(2521)` below). The check loops `a≤b, ab≤(p+1)/3` by §2, `k|a+b`, then all `q=4abd−k`. Thus the donor gap itself cannot be relied on here, not just its associated ratio. This does not address choosing favorable answers. I dropped this collision.

## 5. R1b pivot: translate both terms of a smaller binary fraction

Instead of borrowing a Type II answer or preserving its ratio, produce two reciprocals summing to **2/q** and translate both denominators by the same, possibly negative, integer until their sum of reciprocals first drops below **4/p**. Try to make the difference a unit fraction with denominator divisible by p. The donors are now unconditional and chosen without looking at any target answers. This attacks ordinary ES through Type I, not CONV-II. Compare `notes/z94/STANDARD.md` §§8–9, which rank pairs by harmonic error or fix a first denominator, rather than holding their difference t.

**One-step test (elementary).** For `2/q=1/a+1/b`, `a<b`, put

    t=b−a,   S=⌊(p+√(p²+4t²))/2⌋+1,   D=S(S−p)−t².

For prime p, a common translate `(x,y)` with positive denominators, `p∤xy` and `4/p−1/x−1/y=1/(pZ)` for an integer Z>0 exists iff

    S≡t (2),    D|S,    E=S/D≡3 (4)                           (5.1)

for p≡1 (4). It is unique and `x=(S−t)/2, y=(S+t)/2, Z=(1+pE)/4`. Indeed at a putative sum `s=x+y`, `D(s)=s(s−p)−t²=4xy−ps>0` and `Z=xy/D(s)`. Thus `D(s)|ps`; since `p∤xy` we have `p∤D(s)` and `D(s)|s`. This argument does not apply to a Type II pair. When p∤xy the third denominator must be a multiple of p by clearing denominators modulo p. The donor enters (5.1) only via t. Since `D(s+1)−D(s)=2s+1−p>s+1` for `s>p`, `0<D(s)≤s` forces exactly S, even before imposing parity. Conversely (5.1) gives the displayed solution by multiplication, with S>t. If `p|xy` then `p|D|S` forces p to divide both x and y, impossible since three unit fractions sum to at most 3 after clearing p. In particular skipping the first integer sum because its parity fails cannot recover a p-free pair later.

**Two unconditional donor lists.** Take `λ=2,3`, and all `g≥1` with `q=(λ²−1)g/2` integral and `<p`, giving `a=λ(λ−1)g/2, b=λ(λ+1)g/2`. Direct multiplication gives the binary identity and `t=λg`. These are simply all positive gaps divisible by 4 below `4p/3`, and all positive gaps divisible by 3 below `3p/4`, respectively. E.g. at 2521 this gives `q=456`, `(304,912)→(1026,1634)` and `D=76,E=35`, hence `z=55610739`. At 577 take `q=404`, `(303,606)→(202,505)` and `D=101,E=7`. Both directions of translation matter for these examples. The replay finds actual solutions at all 14 inputs in its explicit list (EVIDENCE only, not the entire F4 list). **The two rays are not universal**: both fail at 1009 (exhaustive g loop). The larger a priori list of *all* binary donors below p does pay here: `q=600`, `(372,1550)→(304,1482)` has `D=38,E=47`, checked in the replay.

**Remaining payment.** For a general binary donor, writing `V=a+b`, `L=V−2q` gives `VL=t²`. Conversely any `L<V` with this product, `V≡L≡t mod 2` and `V−L<2p` gives a donor (allow q=1). Equivalently one can generate the full list from `V=d u², L=d v², t=d u v` with `u>v` coprime by removing the common divisor of V and L, retaining the parity and size tests. At 1009 this uses `(d,u,v)=(2,31,19)`. This supplies the product, **not** `D|S`. In fact `gcd(D,S)=gcd(S,VL)`; one must force `D/gcd(S,VL)=1`, not just a small positive integer, and the dyadic requirement remains. The rays need no donor existence conjecture but still no way was found to extract this divisor from their continuous ranges. This is a p-fixed nearest-rounding attempt, not a proof from a count of approximations. **Screen (Assessment).** The exact p-free pair gives the Type I obstruction at squares (for a composite square one must retain coprimality); replacing four by eight changes both the quadratic root and the required integral quotient. No restricted count positivity is implied.

Replay §§4–6 (one engine): `ulimit -v 1000000; timeout 12 uv run --offline --no-project python scripts/z96_conv_shift.py`.

## 6. R1c: the entire smaller-donor proposal fails

For a fixed gap t, a donor of size q exists iff `t²+q²` is a square. Indeed `(a+b−q)²=t²+q²`; conversely take `a+b=q+√(t²+q²)` (correct parity automatically) and `b−a=t`. With unrestricted q **every** `t≥3` is obtained: use `V=t²,L=1` for odd t and `V=t²/2,L=2` for even t. Thus unrestricted donors add nothing: a Type I solution at prime p≥7 with p≡1 (4) has `t²=S(S−p−1/E)≥2S/3>4` by §5 (the equal pair also satisfies this identity and is thereby excluded).

With all q<p, **1801** (121 mod 840) is a counterexample. `donor_failure()` uses the complete ordinary-triple enumeration of §2, taking both p-free denominators whenever exactly two occur. On all 12 resulting pairs no `1≤q<1801` makes `t²+q²` square. No assumption on which factorizations of a donor may be used. I abandoned exact forcing by this supply.

## 7. R1c pivot: get the sign and first rounding simultaneously

I tried forcing `D|S` from the other direction: build the true content `g=gcd(xy,x+y)` first, require the **unrestricted** first y at that x, and try to lock the normalized determinant `Δ=(4xy−p(x+y))/g` to 1 from below in powers of two. This avoids starting from an arbitrary negative label. Compare `notes/z94/STANDARD.md` §§8–9: first y *after fixing a content* need not be first overall; in the fixed `C/p²` harmonic-error strip even a negative content can be unavailable with first y. I use a growing strip, not a contradiction to that result.

**Partial forcing.** Fix `0<ε<1/20`, p a sufficiently large prime in 𝔐, r any odd prime nonresidue at p with r≥11. For any power of two T with

    4 ≤ T ≤ √(p/r³) p^(−2ε),

there are positive x,y, `x∼3p/8`, `y∼3p/4`, with the following simultaneous properties, writing `S=x+y, t=y−x, D=4xy−pS`:

* `y=⌊px/(4x−p)⌋+1`, and S is the first integer in §5 for this t. In fact `3|t`, so even a smaller binary donor is available.
* `gcd(xy,S)=gcd(D,S)=r`, `S/r≡3 mod 4` and `D=rΔ` with `1≤Δ≪T√(pr) p^ε`, `Δ≡1 mod T`. Thus the desired determinant is attained modulo `rT` with the correct parity and sign, **not** necessarily as an equality.

The range is nonempty for the least nonresidue `r≤p^(.16)` at large p by the classical Burgess least-nonresidue bound; it is prime and >7 in 𝔐. No averaging over p. The large-p threshold depends on ε and is not quantified here; the nonresidue condition keeps Δ=1 sign-admissible but is not needed to lift the low bits.

**Proof.** Choose `0<K≤8r`, `K≡3 mod 4`, `K≡−9p mod r`, `3∤K` (two successive representatives modulo 4r suffice). Set

    M=(9p+K)/4,   x=rA,   y=M−4x=rB,
    e=4x−p,       h=p−2e=3p−8x.

The gain from the affine line is simultaneous control of the two residuals:

    4D=Ke−h²,       Δ=D/r=4rAB−p(A+B),     B=M/r−4A.

As a polynomial of A, Δ has odd derivative `4r(B−4A)+3p` and equals A plus a constant modulo 2. Hence `Δ≡1 mod T` selects one class by elementary bit lifting. It implies `A+B≡3 mod 4`. Require `M−5rA≡0 mod 3` (one nonzero class) to give `3|t`. Modulo r exclude `A=0` and `A+B=0`. At every other prime dividing `M/r` exclude `A=0` unless already excluded. Here 3 does not divide M, and if M is even then `B` is even and `A` is already odd. Then `gcd(A,B)=1`, `r∤A+B`, hence `gcd(xy,S)=r`. Since S is odd, this is also `gcd(D,S)`.

Choose A in an interval of length `H=T p^ε` immediately **above** the real root given by `h=h₀>0`, `h₀²=K(p−h₀)/2`. Here `h₀≍√(Kp)` and `8rH=o(h₀)` by the size hypothesis. Such an A exists: within the progression modulo 3T inclusion-exclusion has main term `≥(H/(3T)) p^(−o(1))` and error `≤3^(1+ω(M))=p^o(1)` since each excluded prime is ≥5 with at most two classes forbidden. This uses only `M=O(p)` and the elementary divisor bound.

Now `0<4D=(h₀−h)(h₀+h+K/2)≪rH√(Kp)`, so `D=o(p)` and the bound follows. Since `e∼p/2` and `S∼9p/8`, both `D<e` and `D<S`; these give the two first roundings. Also `t∼3p/8`, so `q=4t/3<p` works in §5. ∎

**Arithmetic illustration.** At `p=3153419441929`, `r=41`, `K=79`, `T=64`, take `x=1182530899091, y=2365070147996`. Direct substitution gives `4(4x+y)=9p+79`, `3|y−x`, `gcd(D,S)=gcd(xy,S)=41`, `0<D<4x−p<S` but `D=41(1+64·58558070)`. This is a missed pair, not a missed prime.

**Actual gap.** Here `D|S` iff `Δ=1`. Forcing T above Δ would pay the exact split, but the bound loses a factor `√(pr) p^ε` relative to T. Counting these pairs as solutions would be invalid. The construction uses the negative prime r (no prime nonresidue at squares in the Jacobi analogue), the coefficient 4 in both the determinant and the parity lift, and neither a fixed witness period nor a counting estimate for ES. It asserts no hit even for 4; at 8 the same pair does not even have the same residual `D` (replace `4xy` by `8xy`), so in particular this reasoning cannot give 8/131 or 8/241. The prime-only calculation makes no assertion about the restricted F3–4 zeros.

## 8. Why improving the lifting precision alone cannot close §7

**Rational approximation bound (elementary).** Fix `0<δ<1, C>0`. Except at `O(X^{1−δ+o(1)})` positive integers p≤X, the following inequality holds **simultaneously** for all positive integers x,y with `e=4x−p>0`, `D=4xy−p(x+y)>0`, every factorization `D=r(1+mT)` with `r≥1`, `m≥0`, `T≤X^C` a power of two, and all positive integers a,b (r,m,T integral throughout):

    a b r (1+m) (1+|bp−ae|) > X^{1−δ}.                        (8.1)

Indeed put `h=bp−ae`. Given `a,b,r,1+m,1+|h|` of product at most `X^{1−δ}`, their number of choices is `O(X^{1−δ}(1+log X)^4)` by harmonic summation. There are at most two signs and `O_C(log X)` choices of T. Since `e(4y−p)=p²+4D`, one has

    e | h² + 4b²r(1+mT).

The integer on the right is strictly positive even for h=0, and polynomially bounded in X. Hence `X^o(1)` divisors. Each e fixes `p=(ae+h)/b`. This counts actual inputs, regardless of type or any first-rounding restrictions. On each dyadic interval (X/2,X] the lower bound also holds with p replacing X, at the same exceptional-count cost.

**Consequences.** At a Type I solution with p-free pair x,y take `r=D`, `m=0`, `T=1`. Thus on almost all primes even allowing arbitrary content and arbitrary rational slopes cannot make `abD(1+|bp−ae|)` power-smaller than p. More pointedly, the §7 construction has `a=2,b=1`, `|h|≪√(pr)`, `r³≤p^{1−4ε}`. At a paid pair `m=0` this gives a product `≪p^{1−2ε}`. Hence for fixed ε the §7 construction can pay at **at most** `O(X^{1−ε+o(1)})` primes p≤X, by (8.1) with δ=ε. This applies to the near-root construction, not to the full λ=3 ray. It does not exclude other triples at those p. Relative density within 𝔐 follows from PNT in arithmetic progressions.

There is even a matching exponent for the loss in this region at fixed r. With δ arbitrarily small, (8.1) requires

    1+m ≫ p^(1/2−δ) / r^(3/2),      m=(Δ−1)/T,

outside the stated exceptional set, whereas §7 gives `1+m ≪ p^(1/2+ε) √r`. For fixed r and `4≤T≤p^(1/2−η)` with fixed `0<η<1/2`, take ε arbitrarily small below `η/2` and work where r is a nonresidue. Increasing T does not remove the square-root loss in the remaining quotient. This comparison concerns the *attempt*, not a lower bound for the optimal ES determinant. The obstruction uses a count over p only to disqualify an attempted pointwise construction, never to infer an actual hit at a prescribed input.

**Decision.** I would not extend the donor list or improve bit lifting on this line. Any further direct attempt via these determinants needs either large content or genuinely uncontrolled slope, already at the scale in (8.1); the nearest-square sign and parity alone miss the required divisor.
