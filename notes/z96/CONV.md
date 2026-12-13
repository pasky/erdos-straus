## §0
Result: Pooling factors from one arbitrary exact Type II answer at **every** smaller odd nonsquare need not supply even an ordinary triple, at p=3529 (§2). Label: CERTIFIED (§2 Python plus Opus independent C: direct y-loop at 3529, two complete donor enumerators and independent two-donor check)
Scope: A failed induction on all odd nonsquares with unrestricted recombination of the supplied letters' prime factors; not a restriction on ES itself, a bound for large p, or a no-go for additive constructions.
Review: cross-model (Opus, `data/z96/xreview/REVIEW_CONV_OPUS.md`, through 21f53e9de; ACCEPT-WITH-FIXES, F4 corrected)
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
