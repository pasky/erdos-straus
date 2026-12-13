## §0
Result: Pooling factors from one arbitrary exact Type II answer at **every** smaller odd nonsquare need not supply even an ordinary triple, at p=3529 (§2). Label: CERTIFIED (§2 Python plus Opus independent C direct y-loop at 3529 and two complete donor enumerators; Opus two-donor check in Python).
Result: §4 shared-gap collision misses at 2521; §5 exact one-step common-translation criterion (5.1) for Type I at primes p≡1 (4); λ=2,3 rays pay at the 14 listed primes but both miss 1009. Label: PROVED (criterion, elementary); CERTIFIED (2521 and 1009 misses, lane Python plus independent Opus replay); EVIDENCE (14 examples).
Scope: A failed induction on all odd nonsquares with unrestricted recombination of the supplied letters' prime factors; not a restriction on ES itself, a bound for large p, or a no-go for additive constructions.
Review: cross-model (Opus, `data/z96/xreview/REVIEW_CONV_OPUS.md` through 21f53e9de, `data/z96/xreview/REVIEW_CONV_R1B_OPUS.md` through cda8a82ce; ACCEPT-WITH-FIXES, F4 and §0 corrected)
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

Replay §§4–5 (one engine): `ulimit -v 1000000; timeout 12 uv run --offline --no-project python scripts/z96_conv_shift.py`.
