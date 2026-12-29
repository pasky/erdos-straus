# UNROLL — leaving an isolated component with factors of its large terms

## §0

Result: At the two marks of [CORNERS §4](../z125/CORNERS.md), all unreduced inventories miss even after unlimited **retention** moves in §3's larger graph. Factor extraction already escapes with the old factor 11. Illustrations: a third walk has a new prime 3 one step out paying Type I, and 19 eight steps out, the least new prime paying both types by §4's tests. At the lone mark at 2521, pooling only the prime factors of all X-terms with unrestricted exponents cannot supply a primitive ratio of either type. Adding h=7 (already in S,T and N) pays both; re-entry also works. §5 independently allocates all powers of primes `q≥5, q≠p` dividing `N−1` (none at `N=2`); for odd `q∤pN(N−1)` an adjacent zero pair is needed and unlimited lifting requires its valuation to reach t there.

Label: PROVED (elementary §§1–2,5 and the transfer rules; the inverse packet facts use [OFFAXIS](../z124/OFFAXIS.md) §1). CERTIFIED: finite method counterexamples and controls §§3–6, author Python plus independent implementations as below.

Scope: Prescribed primes, not an all-prime supply of paying factors. The slot graph contains all inverse packets but not all rational ES packets. The successful extraction drops the old denominator, not just its partners. No proof of ES or of eventual ES.

Review: Opus 5.5 [A](../../data/z126/xreview/REVIEW_UNROLL_OPUS.md) `3013c020c` and [B](../../data/z126/xreview/REVIEW_UNROLL_OPUSB.md) `f44dc20c0` on `dd5873b88`, both ACCEPT-WITH-FIXES; A F1–6, B R1–5 addressed. Both checked the proofs and replayed the author engine, with A covering the inventory equivalence and norm argument, B concentrating on §§5–6. Independent Python (A) and C/Python (B) reimplementations checked the 753001 walks, cut and nonpayment, the 2521 obstruction and 20521 lifting controls. B also enumerated all triples at 753001, checked the direct trace test and sampled the lifting dichotomy on 308 walks at 20521; see their §1 for coverage. No independent review of these edits, upstream proofs or priority.

Triage: METHOD-CX / BARRIER-SCOPED

STATUS delta: none

|Screen|Check|
|---|---|
|F1 odd squares|An inverse packet needs `(K/p)=−1`. The universal auxiliary launch below needs a representation of `−p` by `v²−2u²` with u,v odd; this **alone** does not distinguish odd squares (e.g. `u=v=1`). Payment needs the actual divisor test. For a unit window at an odd square, primes of X have Jacobi +1 at F, so neither the opposite ratio nor `4d≡−1` with `d|X²` works. No exclusion of scaled solutions.|
|F2 numerator eight|The paid tests use `p+e` or `pe+1` divisible by `4AB`, without the extra 2. At 20521 the Type II multiplier is 3. No eight-transport at 241; 131 outside the prime class.|
|F3 composite zeros|The p-unit split and prime power of p on the two residual factors use primality. No claim for 4545.|
|F4 restricted|The whole Type I and Type II tests are used. At 2521 even the zero of the López Type A line does not bar these exits. No reliance on ★ or II₁, the latter false at 3361 where general II holds. No global, symmetric or specified-center minimum is assumed.|

**Screen and prior work.** One p, no average, rate claim or inference from a generated subgroup. The arithmetic distinction is between paying **at** a term and moving actual factors **from** it. [HSUPPLY](../z113/HSUPPLY.md) §§1,2,5,6 gives the slot equations, height obstructions, an actual switch at 929 and a modular cut on a **different**, shifted rectangle graph at 66529. Here we use its modular-cut idea but on all integral slots below (including odd N), with a simultaneous check of rational denominator retention, and study availability of the prime factors after leaving the cut. In particular a slot label N need not be the direct trace of a Type II solution; [MINWIND §7](../z115/MINWIND.md) explicitly distinguishes the two. The moving class at the new denominator is still tested exactly. No near-square shortcut, local-to-global, signed or relaxation-to-integral inference is made; §§3,4,6 are adverse and positive controls, not evidence for a new universal cover.

## 1. The larger graph and the exact payment test

Fix a prime `p≡1 (4)`. Use integral slots

    X,S,T,N > 0,    p∤X,    F=4X−p,    ST=4NX²,   S+T=NF.                (1)

Write `S:T=b:a` in lowest terms. Then equivalently

    ab | 4X²,   F>0,   F | a+b,   (a,b)=1,
    h=(a+b)/F,   J=4X²/(ab),   N=Jh²,   S=Jhb,   T=Jha.              (2)

Indeed with `S=d b,T=d a` one has `F d ab=4X²(a+b)`. Now `(F,4X²)=1` and `(h,ab)=1` give the result. N is nonsquare: otherwise ab is square and `−ab≡a² mod F` contradicts `F≡3 (4)`.

Reflect across S, replacing X by `S−X=X(ph+b)/a`, and likewise across T. These are positive p-units. For the first operation keep b,J,h and set `a′=(ph+b)²/a`, integral by `ph+b=4hX−a` and `a|4X²`. Its numerator is prime to b since `p∤b,(h,b)=1`. Substitution gives (2) again. The two-sided walk of X's therefore has

    X_{i−1}+X_{i+1}=(4N−2)X_i−Np,   {S_i,T_i}={X_i+X_{i±1}}.        (3)

Permutations of S,T are free. At a vertex there are two useful interpretations of `4/p=1/X+1/Y+1/Z`:

    (I)    Y=S−X,    Z=p(S+pN)/(4S)                 (or T in place of S),
    (II)   Y=pS/(4X),   Z=pT/(4X).                                 (4)

For I use `4NX(S−X)=S(S+pN)` from (1). For II use (1) directly. These are positive rational triples. We will not assume integrality of a residual denominator.

**Inverse embedding.** A mark here is an OFFAXIS choice giving an exchange orbit, represented by its reduced packet. Its two inventories use the positive divisors of `Kx²` and `Kn²r²` in OFFAXIS (7); a payment means an integral positive ES triple. For OFFAXIS (1) with `4Kxy=ph+r²`, `x+y=nhr`, take

    X=Knrx,   a=r²,   b=4Kx²,   J=Kn²,   N=K(nh)².

Coprimality is OFFAXIS §1. The neighbor across T is `Knry`; across S it is `Knx(4Knhx−r)`. Thus **every** term of (3) is an actual oriented integral coordinate of an unreduced or reduced packet on this orbit, and its prime support is exactly the union from `Kx²,Kn²r²` in OFFAXIS (7). The larger graph allows a completely new split (2), without requiring either component to stay square.

**Completeness at X.** An ES triple with this X exists iff

    F | 4d+1 for d|X²,    or    F | u+v for (u,v)=1, uv|X.         (5)

Indeed `(FY−pX)(FZ−pX)=(pX)²`. If one factor has both p's use `p²d` and `p≡4X mod F`; otherwise use `pd` and reduce `d/X=u/v`. Conversely these give integral residuals: in the first case use (2), `a=1,b=4d` and the T option in I, giving `(pX+X²/d)/F` and `(pX+p²d)/F`. In the second use `a=u,b=v` and II. In particular every integral triple retaining this X occurs in (4) at **some** split (2). The split realizing it need not be the split we started with.

OFFAXIS (7) is in fact equivalent to (5) at its X (intersection means success). Its ratios `xρ/(nrσ)` have all independent valuations from `−v_l(X)` to `v_l(X)`: for each prime the two exponent intervals subtract to the whole interval, since `σ|Kx²,ρ|Kn²r²`. Thus they give *all* ratios of divisors of X. Allowing one extra p as in (7) and inverting a ratio if necessary gives the two-factor test above (`px/(nr)≡−r² mod F`, here x is the packet letter).

**Universal auxiliary start.** At every prime `p≡1 (8)` some walk has `N=2`. Indeed write `p=2u²−v²` with u,v positive: in `ℤ[√2]` the absolute norm is Euclidean by coordinate rounding, 2 is a quadratic residue modulo p, and taking a generator of a prime ideal of norm p and if necessary multiplying by the unit `1+√2` gives norm `−p`. Both u,v are odd by reduction mod 8. With `w=2u−v>0` use `X=uw, (a,b)=(2u²,w²), h=1`. The two entries are coprime and `p∤X` by primality and the norm. This is not an inverse packet (`N≥18` there). Nor is it HSUPPLY §6's universal **shifted** walk.

## 2. Why infinitely many direct shots are illusory

Every p-unit coordinate W of an integral solution is `<2p²`. Indeed a least denominator `M≤3p/4` is a p-unit. For any other such W, `(4M−p)W−pM` divides `(pM)²` and is a p-unit, hence at most `M²` (also [SEED §5](SEED.md)).

Choose the minimum `X_0` of a walk and orient toward its smaller neighbor. Then `S,T≥2X_0`; multiplying `(S−2X_0)(T−2X_0)≥0` out gives `X_0≤Np/(2N−2)≤p`, with `X_0≠p`. Put `c=Np/(4N−4)`. By `S+T≥2√(ST)` we have `X_0≥c(1+1/√N)`. Now `X_i−c` follows the homogeneous recurrence with coefficient `4N−2`; on either side each step after the first grows this difference by at least `4N−3`. Consequently a necessary condition at `|i|≥1` is

    (4N−3)^(|i|−1) < 8p√N.                                         (6)

There are `O(1+log p/log N)` terms to test, not infinitely many, even before attacking a single divisor. For the component cut below we simply scan through `2p²` on both sides, allowing a tie in the first step. This argument alone does **not** prevent re-entry from a tall term.

## 3. An infinite re-entry cut at 753001

Allow arbitrary chains on (1), at the same prime. At each step keep **any one** of:

* N;
* any of the three slots `X,S,T`, even in a different role;
* any ratio of two different slots, even in a different role;
* any one denominator of any of (4), even a rational one and even between interpretations.

No bound on the intermediary terms, number of steps or orientations. Comparisons are **within** a bullet: e.g. no slot-to-N or ratio-to-slot comparison. In particular any inverse mark switch and any re-split at a fixed X is covered. This does **not** allow all rational conic moves or ratios of arbitrary denominators. At any vertex one may try (5), or try to pay a Type II solution with direct MINWIND trace N.

**Finite certificate (author Python engine; proof of coverage below).** At `p=753001`, the first two rows, precisely the CORNERS marks, constitute with the third row one whole component. The fourth, the universal auxiliary launch, is another whole component by itself. Neither component pays by any of the stated tests.

|`X_0`|`X_1`|N|`(a,b,h)` at the minimum|
|---:|---:|---:|---:|
|188617|97230419|15603291|7436,1739761,1191|
|188870|57455530|15603291|4400,2948089,1191|
|188870|57370104|2786531506|2040200,17,823|
|648351|1036453|2|842402,998001,1|

The first two share N; the second and third share X. The third is a **genuine** additional trace; `J=4114`. It is never of inverse shape: a,b have squarefree parts 2,17 respectively, invariant up to exchange since `a′=(ph+b)²/a`, whereas an inverse split has a square entry.

**Coverage.** `scripts/z126_unroll.py` lists every `p/4<X<p` and coprime unordered `a,b` with `ab|(2X)²` by assigning every used prime power to exactly one side. It requires `F|a+b` and `max(a,b)≤2hX`, the two-neighbor minimum condition. By §§1–2 this exhausts walks: 1330 distinct `(X_0,X_1,N)` here, all `p∤N`. There is no crossing by N. For any modulus m, (3) is invertible on ordered residue pairs and cycles after at most `m²` steps. Store separately all X residues and all adjacent sums S (including T by shifting). For each inside/outside pair and **each ordered slot comparison separately**, some m gives disjoint sets. Compare also `S/N=S′/N′` after clearing the reduced coefficients. Moduli `2≤m≤421` suffice for the three-walk cut; through 475 for the single walk.

For ratios, mod p the three slots scale together along each whole walk. Indeed `X_{i−1} X_{i+1}≡X_i² mod p` by (1),(3), so `X_{i+1}/X_i` is constant mod p. All slots are p-units here; the six ordered ratios at index zero suffice, and their sets mod p on the two sides of each cut are disjoint. This also separates the residual denominators of II between walks across the cut. The integer Y of I is another X. Its Z divided by p is `1/4 mod p` and equality of two such Z's is precisely equality of `S/N`. The residual denominators of II divided by p cannot be `1/4 mod p`, since `S−X,T−X` are p-units. This proves coverage of denominator retention.

Finally the lists of X through `2p²` for the first three walks have sizes `3,3,2` (fourth walk: 18). Both interpretations of (4) miss integrality there. By (5) and closure under any X re-entry this excludes **every** inventory at **every** term. To test the other trace convention use `N=Y+Z` for a putative Type II `(X,pY,pZ)`. Then `F YZ=XN`, so `F|N` and `N²−(p+F)N/F` must be a nonnegative square. No `F≡3 (4)` through `2p` works; here X is necessarily least. This last test does not assert an absence of unbased paths.

## 4. Illustrations after dropping the denominator

Already `K=11` divides every term of both original walks. In (8) below use `(A,B)=(1,11), e=3`, since `3p+1=4·11·51341`. This gives `(205364,2259004,564751p)` immediately. There is no need to change walks to solve this input.

For an illustration with **new** primes, test for zero among the X residues as in §3 on each of the three walks. A candidate q on the third walk but neither old one is absent from every `Kx², Kn²r²` on both old orbits. Take `e=[−p]_{4q}` (least positive residue), `M=(p+e)/4`; this gives `q|M`. Try II with `4q|M, e|1+4q` and I with `e|1+pq`, the latter giving `(M,pMt,Mt/q)` for `t=(1+pq)/e`. The new primes through 19 are exactly:

* 3 at indices 1,2: `e=11, M=188253, t=205364`; I only.
* 7 at indices 3,4: `e=3`, neither test.
* 19 at `i=−8` (nowhere at `|i|≤7`): `e=7, M=188252=76·2477`. Both tests pass, II giving `(M,11pM,11pM/76)`.

These last two payments are CORNERS §4's. The walk supplies the **name** 19 only; even `76|X_0 X_{−8}` is not needed to pay. These are ordinary congruences, not new coverage or a mechanism forcing q.

## 5. Factors whose powers can actually be scheduled

**Lemma.** On any (1), let B be any product of arbitrary powers of primes `q≥5`, `q≠p`, dividing `N−1`. There is exactly one class i mod B on which

    B | gcd(X_i,X_{i+1}).                                            (7)

In particular `B²|X_i+X_{i+1}` there. Any prescribed exact valuations of this gcd on these primes, including zero, can be attained simultaneously at arbitrarily large positive and negative indices. **On an inverse walk one can allocate the prime powers independently to either inventory at a single term.** More precisely prescribe, for each such q, `v_q(x_i),v_q(r_i)` with at most one nonzero, using the OFFAXIS letters in the oriented packet giving `X_i=Knx_i r_i`. Every such pattern occurs, even at either prescribed parity of i. No equidistribution input.

**Proof.** Mod q the successive differences `Δ_i=X_{i+1}−X_i` decrease by p each step by (3). Also `Δ_i²+p(X_i+X_{i+1})≡0 mod q` by the identity for I. Thus the unique class `i=Δ_0/p mod q` gives the two zeros. For a lift let L act on `(X_i,X_{i+1},1)` by (3) and put `V=L−I`. Its characteristic identity gives `V³=4(N−1)V(I+V)`; hence `q²|V⁵` entrywise. Expanding the qth power and then inducting gives

    L^(q^k) ≡ I + q^k (V−V²/2)   mod q^(k+1),      k≥1.

Indeed for `k=1` all intermediate terms from degree 3 are divisible by `q²`, including the final power because `q≥5`; raising to the qth power propagates the formula. At `(0,0,1)` the first component of `(V−V²/2)` is `Np/2`, a unit mod q. So exactly one lift of i gives `q^(k+1)|X_i`. The second zero lifts with it: for `S=X_i+X_{i+1}`, `4N X_i X_{i+1}=S(S+pN)` and `S+pN` is a unit. The same identity proves the squared divisibility. Avoiding the unique next lift fixes the exact valuation; CRT finishes the gcd assertion.

For the allocation, `q∤N` so `q∤Knh`. In the two incident sums `X_i+X_{i±1}`, one is `J h r_i²` and the other `J h·4Kx_i²`; the ordering alternates with i by the exchanges. To put a positive valuation k on the forward side, impose the class (7) for `q^k` but avoid its next lift. Then `v_q(X_i)=k` by the derivative, and only the prescribed side can contain q by coprimality. For the other side shift the class by one, using `X_{i−1},X_i`; their two valuations are equal when positive, by `S(S+pN)=4N X_{i−1} X_i`. To prescribe both zero avoid the two classes mod q: any `q|X_i` must occur in one of these two adjacent pairs by the split. Impose parity separately and combine by CRT. Thus the valuations in `Kx_i²,Kn²r_i²` are twice the assigned ones. ∎

**Other primes: the exact obstruction to unlimited lifting.** Let q be any odd prime not dividing `pN(N−1)`. Set

    A=[0,1;−1,4N−2],   d=ord_q(A),   t=max{k:A^d≡I mod q^k}.

The order d divides `q−1` or `q+1` by the distinct reciprocal eigenvalues over the residue field or its quadratic extension; t is finite since the real eigenvalues are not roots of unity. Look for an adjacent pair of zeros mod q in a single period d. If absent, (7) fails already at q. If found at i, then either

* `v_q(X_i)<t`: this is the exact maximum adjacent valuation over the whole walk;
* `v_q(X_i)≥t`: (7) is possible for **every** `q^k`, in exactly one class modulo `d q^max(0,k−t)`.

In particular there is no assumption excluding exceptional prime powers of the matrix. For several q and specified target powers, simultaneous occurrence is equivalent to compatibility of the resulting classes at the pairwise gcds of their periods. To ask for occurrence on specified sides of an inverse split, shift the corresponding classes by one where needed and include the parity class. These tests are for divisibility, not for an exact lift when two prescribed periods interact.

**Proof.** Subtract the fixed point `c=Np/(4N−4)` in both coordinates, a q-unit; the update becomes A and the desired state `v=(−c,−c)` is cyclic since `det(v,Av)=4(N−1)c²` is a unit. Thus a return to v forces the full matrix power to be the identity at that modulus. This proves the first-level uniqueness. Write `A^d=I+q^t B`; for odd q,

    A^(d q^j) ≡ I+q^(t+j) B  mod q^(t+j+1)   for j≥0

by the binomial theorem. Hence the order at level k is as stated (any returning exponent is a multiple of d, and a further q-unit multiplier does not increase the displayed valuation). Up to level t the class i either persists or dies with no alternative. Here the two valuations agree by the adjacent sum identity. At higher levels B has trace zero mod q by the determinant and commutes with A, hence `B=α(A−(2N−1)I) mod q` for some nonzero α: the centralizer over the field consists of linear polynomials by cyclicity. So the first coordinate of `Bv` is `2α(N−1)c`, a unit. This gives one lift by the same first-coordinate argument as before, and the second coordinate comes along automatically. The compatibility statement is CRT. ∎

Thus the prime 19 on the third walk of §4 can in fact be taken to any power: `d=20,t=1`, first-level adjacent class `−9 mod 20`. Likewise 29 on the alternative walk of §6 has `d=28,t=1`, adjacent class `−3 mod 28` (direct modular powers, including `A^d≠I mod q²`). The payment examples need just the first power of the named prime.

**A genuine two-factor example.** At the hard prime `20521≡361 (840)`, start with the inverse packet `K=22,n=1,h=839,r=9,x=26`. Its `(X_0,X_1,N)` is `(5148,1489950,15486262)`. Here `N−1=3·7·29·59·431`. Take the two smallest primes above 7 in this factorization. Neither 29 nor 59 occurs in `X_{−1},X_0,X_1`. They occur **together** in both `X_{187},X_{188}` by (7), with `187≡13 (29), 187≡10 (59)`. And `129≡13 (29), 129≡11 (59)` gives the split `29|x_{129}, 59|r_{129}`, one on each inventory. Now `e=[−p]_{4·29·59}=11`, `p+11=4·3·29·59`, `29+59=8·11`. This gives the Type II denominators `3·29·59, p·3·29·8, p·3·59·8`, direct trace `2112`. This is a payment at `3·29·59`, **not** at `X_{129}` (excluded by (6)). The candidate factors in this example are already named by `N−1`: the lemma proves simultaneous realization, not a larger stock of distinct primes than factoring `N−1` itself. The 19 of §4 is not supplied this way on the new trace.

## 6. A lone mark and what even **unlimited pooling** can miss

Here the transfer rule is to supply **both letters of the primitive ratio**. Let `A,B` coprime, `e|A+B`, `t=(A+B)/e`. Then

    I:   pe+1=4gAB    gives (gAt,gBt,pgAB),
    II:  p+e=4gAB     gives (gAB,pgAt,pgBt).                          (8)

For given A,B only the least positive residue of `−1/p` or `−p` modulo `4AB` respectively can work, since `e≤A+B<4AB` (require `p∤AB`). The formulas in (8) follow by substitution. The letters A:B are, up to ordering, the reduced ratio of the two p-units for I or the two p-multiples for II. In I neither g nor t can be divisible by p (clearing p would give four as a sum of three positive unit fractions); in II the first denominator must likewise be a p-unit. No alphabet restriction is placed on g or t.

**Counterexample to using just one alphabet.** Take [CAP_TO_ZERO §1](../z84/CAP_TO_ZERO.md)'s `p=2521, K=38, n=1, h=7, x=1, r=17`. This gives `X_0=646, X_1=39786, N=1862`. It is the only walk with that N even in the larger list (2). Let the alphabet be **all prime factors of all its X terms**, with arbitrary reuse and no bound on exponents. Not one integral triple can have both A and B in (8) supported on this alphabet. Indeed the five primes

    7, 29, 43, 53, 163

are absent (complete periods as in §3). Every one of the nine unordered ES triples has at least one of the five in its primitive product AB. The script enumerates all `p/4<X≤3p/4` as least denominator and all divisors of `(pX)²` by the factorization in §1, checking the identity and the two-denominator ratio. This is about the factors in the **inventories**, not an alphabet also containing h, N or the moduli F, and not the different weighted test of §4.

Adding just **h=7** to the X-alphabet suffices for both types. The primes 2,3,23,47 occur at indices 0,1,17,18 respectively. Thus (8) works for II with `A,B=4,161`, giving `(644,30252,1217643)`, and for I with `A,B=3,329`, giving `(636,69748,131876031)`. In particular taking all three slots instead of X alone dissolves the obstruction, since 7 divides both incident sums.

**Positive re-entry.** At the very same `X=646`, `F=63`, one can instead take `(a,b)=(17,361)` in (2), using only factors at hand. This gives `(X_0,X_1,N)=(646,27098,9792)`. Unroll twice the other way:

    X_{−1}=588506,    X_{−2}=23024739718=2·17·29·911·25633.

The new 29 now pays **both** branches of (8): `A,B=1,29` with `e=15,g=326` on I and `A,B=2,29` with `e=31,g=11` on II. The latter has direct trace `341<1862`. Neither a paid donor nor a second mark of the original trace is used. As in §4, the retained object after unrolling is a divisor, not a denominator.

**Replay.** From repository root:

```sh
(ulimit -v 680000; timeout 130 uv run --offline --no-project python -B scripts/z126_unroll.py)
```

**Remaining gap.** Factor extraction changes the question because a modular obstruction to *equality* of two walks does not prohibit a common factor. The sharp test I would try next is to start with the always-available `N=2` and allow all re-entry as in §3, then use a **single common index** to fund two coprime ratio letters in (8) from the neighboring gcd, allowing 2 separately. At odd primes outside `N−1` this needs actual phase compatibility: for a modulus D, the good indices are the simultaneous zeros of the two consecutive residues of (3), a completely decidable set modulo its period, not the group generated by the two roots. It is not known here that the resulting short list of obtainable `AB` intersects either moving class in (8), even with unrestricted pooling after re-entry. At 2521 the single inverse orbit fails the weaker pooling test; §5 controls all powers but only at the indicated primes, and gives none at `N=2`. The proposed test is a way to look for an obstruction or transfer, not a conjectured universal rule.
