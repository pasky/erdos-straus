# UNROLL — leaving an isolated component with factors of its large terms

## §0

Result: At the two marks of [CORNERS §4](../z125/CORNERS.md), all unreduced inventories miss even after unlimited **retention** moves in §3's larger graph. Factor extraction already escapes with the old factor 11. Illustrations: a third walk has a new prime 3 one step out paying Type I, and 19 eight steps out, the least new prime paying both types by §4's tests. At the lone mark at 2521, pooling only the prime factors of all X-terms with unrestricted exponents cannot supply a primitive ratio of either type. Adding h=7 (already in S,T and N) pays both; re-entry also works. §5 independently allocates all powers of primes `q≥5, q≠p` dividing `N−1` (none at `N=2`); for odd `q∤pN(N−1)` an adjacent zero pair is needed and unlimited lifting requires its valuation to reach t there.

Label: PROVED (elementary §§1–2,5 and the transfer rules; the inverse packet facts use [OFFAXIS](../z124/OFFAXIS.md) §1). CERTIFIED: finite method counterexamples and controls §§3–6, author Python plus independent implementations as below.

Result R2: The start `(p+3)/4` reaches the tie `N=p+1` independently found in [TRACE §§7–8](TRACE.md). §7.3 interprets classical Type II congruences, including 753001. At **every** large hard p, §8 constructs `M` with `4M−p=dR`: all odd prime factors of M occur together on a consecutive pair of X's on each of the tie and `N=2` walks; the factor 2 comes only from the sums. The walks add no information to the sufficient Frobenius, order and compatibility tests. The prescribed opposite residues mod d are a CRT choice; the point is coexistence with the narrow window and rough R. The test on R is **unpaid**, and §11 excludes completing this frozen profile at almost all p. In §12 at most one `ℓ≥p^.84` can divide `3p+2`; the many approximations do not decide whether it exists.

Label R2: PROVED §7 elementary transfers and infinitude of paying hard p (Dirichlet, no ERH). The separate positive lower density of eligible ℓ for fixed h in §7.3 is a sketch relative to §11. PROVED §§8–12 relative to Dedekind ERH as reported Lean-checked, unrefereed, [z99](../z99/LIT_UPDATE.md) §1, [z113](../z113/LIT.md) §3; classical abelian class field theory, Hecke L-functions and their GRH explicit formula, effective Chebotarev under ERH, GRH prime ideal theorem, Brun–Titchmarsh, Mertens, PNT and the linear sieve. CERTIFIED §7 finite controls (coverage below). R2 not formally checked.

Scope: Prescribed primes, not an all-prime supply of paying factors. The slot graph contains all inverse packets but not all rational ES packets. The successful extraction drops the old denominator, not just its partners. No proof of ES or of eventual ES.

Review: Opus 5.5 [A](../../data/z126/xreview/REVIEW_UNROLL_OPUS.md) `3013c020c` and [B](../../data/z126/xreview/REVIEW_UNROLL_OPUSB.md) `f44dc20c0` on `dd5873b88`, both ACCEPT-WITH-FIXES; A F1–6, B R1–5 addressed. Both checked the proofs and replayed the author engine, with A covering the inventory equivalence and norm argument, B concentrating on §§5–6. Independent Python (A) and C/Python (B) reimplementations checked the 753001 walks, cut and nonpayment, the 2521 obstruction and 20521 lifting controls. B also enumerated all triples at 753001, checked the direct trace test and sampled the lifting dichotomy on 308 walks at 20521; see their §1 for coverage. No independent review of these edits, upstream proofs or priority. R1 fixes `efe487c08`.

Review R2: Opus 5.5 [C](../../data/z126/xreview/REVIEW_UNROLL_OPUSC.md) `a286fe666`, [D](../../data/z126/xreview/REVIEW_UNROLL_OPUSD.md) `8a89121d6` and [E](../../data/z126/xreview/REVIEW_UNROLL_OPUSE.md) `ec92934af` on `fdc4e0cea`, all ACCEPT-WITH-FIXES. C checked §§7–8, §11, the analytic structure and exponents, and overlap with [TRACE](TRACE.md) `047a33e53` (merged `f8db4ff92`). D checked §§8–10 line by line including (16), its Hecke twist and the sieve/deletion estimates, §§7,11 as used, and §12 arithmetic. E checked §7 and the §§9–11 interfaces and §12 band costs at sketch level. C/E ran the author script and independently checked the 107 walks, cut and nonpayment by (5) at 2521 (E also listed all nine triples); C/D/E independently checked the 159 transfers and the 753001 key. Direct-trace computation at 2521 author only (also `Y+Z=2` forces `Y=Z=1` and `X=p/2`, impossible). D ran `small()` and sampled both parities, the tie and joint CRT; see each §1 for coverage. No fresh audit of the analytic inputs, constants, ERH verification, these revisions or external priority. C F1–6, D F1–6, E R1–5 addressed; for E R5 the parity follows directly from (3), as in §7.2.

Triage: METHOD-CX / BARRIER-SCOPED

STATUS delta: none

|Screen|Check|
|---|---|
|F1 odd squares|An inverse packet needs `(K/p)=−1`. The universal auxiliary launch below needs a representation of `−p` by `v²−2u²` with u,v odd; this **alone** does not distinguish odd squares (e.g. `u=v=1`). Payment needs the actual divisor test. For a unit window at an odd square, primes of X have Jacobi +1 at F, so neither the opposite ratio nor `4d≡−1` with `d|X²` works. No exclusion of scaled solutions.|
|F2 numerator eight|The paid tests use `p+e` or `pe+1` divisible by `4AB`, without the extra 2. At 20521 the Type II multiplier is 3. No eight-transport at 241; 131 outside the prime class.|
|F3 composite zeros|The p-unit split and prime power of p on the two residual factors use primality. No claim for 4545.|
|F4 restricted|The whole Type I and Type II tests are used. At 2521 even the zero of the López Type A line does not bar these exits. No reliance on ★ or II₁, the latter false at 3361 where general II holds. No global, symmetric or specified-center minimum is assumed.|

**R2 screens.** F1 uses actual primes `ℓ` with `(p/ℓ)=−1`; impossible at squares. F2 the transfer uses `4M−p` and the slot interpretations (4), not `8M−p`; in §8 a completed II with letters `A,2B` would have odd g and odd `(A+2B)/(4M−p)`, so its three denominators cannot all be halved. No transport to 241. F3 the field and the split-prime choices use p prime; not a composite conclusion. F4 the particular unpaid congruence uses a Type II subfamily with an even ratio letter and odd g, not claimed everywhere even at primes. No error estimate below the polylogarithmic scale of full solutions is proposed.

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

## 7. Round two: a second universal start, a tie and a way of sharing factors

Hereafter p is a hard prime, i.e. in the six classes `1,121,169,289,361,529 mod 840` of `STATUS.md`. Write `D=p+1` in §§7–12, and use **independent indices** on different walks. [TRACE §§7–8](TRACE.md) independently found the same tie (9) and the schedule of §7.1. Here we connect the tie to a second start by §3's moves and schedule factors jointly with the norm walk. TRACE's P is our D, and its λ is `z²` below, **not** our norm unit λ. The d in §§8,12 is a prescribed modulus, not §5's order or (5)'s divisor. Besides the norm start `N=2` of §1, use

    t=(p+3)/4,   X=t,  (a,b,h)=(1,2,1),  N=2t².

**Actual re-entry.** The denominator `p(1+p)/4` from interpretation I (the sum with `T/N=1`) is shared with

    X=D/2,       (a,b,h)=(1,D,1),         N=D.                        (9)

Thus the second component always contains a walk with two equal adjacent terms `X_0=X_1=D/2`. This is a genuine change of real field: their radicands `N(N−1)` have different parity of valuation at p (`2t²−1≡1/8 mod p`). Another universal re-entry uses `S/N=2` and `(a,b,h)=(9,2,1)` at `X=(p+11)/4`; this is legal since `3|X`. At 753001 the latter X already pays (5), `d=3X`, since `11|1+3p`. Thus the isolated `N=2` walk of §3 cannot meet this second component there.

**An explicit escape at 2521 (CERTIFIED, author and C/E; direct-trace computation author only; replay command §6).** The `N=2` component at this prime also consists of just its single walk `(2173,3445,2)`, with no (5) or direct-trace payment. Same full cut as §3, last separating modulus 1189. But the following pairs of adjacent terms have 159 as a common divisor, and 318 divides each adjacent sum:

|walk `(X_0,X_1,N)`|first index of the exhibited pair|
|---|---:|
|`(2173,3445,2)`|54|
|`(631,795691,796322)`|30|
|`(1261,1261,2522)`|26|

The letters `2,159=3·53` give (8) II at `e=23,g=2,t=7` (`p+23=4·2·318`). The ordinary congruence, not the fact of common divisibility, pays. This is a test of transporting the factors across the cut, not evidence that these walks were needed to find this solution. The second component here even has the easy direct route through the ray `S/N=2` with `(a,b,h)=(29,2,1)` at 638.

### 7.1. On the tie there is no odd phase ambiguity for one class of primes

This is the common argument of [TRACE §§7–8](TRACE.md), (9), (10), (12). TRACE also proves uniqueness up to shifts and reversal at `N=p+1`, excludes payment at every X there, and gives a wider schedule including nonsplit primes with the same `v₂(q−(pD/q))`. We need only the split case. Put `z=√D+√p, C_i=(z^i+z^(−i))/2`. At (9) one has

    X_i=√D C_{i−1} C_i/2,         X_i+X_{i+1}=D C_i².               (10)

Indeed `C_{i−1}+C_{i+1}=2√D C_i`, `C_i²+C_{i−1}²=2√D C_i C_{i−1}−p` give the sum and (3), with the two required initial values. For odd i, `C_i/√D` is integral by expansion.

Take any finite set of primes with

    ℓ≡3 mod 4,    (p/ℓ)=(D/ℓ)=−1.                                (11)

Then **arbitrary powers** of all of them divide one adjacent gcd on (9). In fact `z²` has `(ℓ−1)/2` power `−1 mod ℓ`: both square roots change sign by Frobenius. The same `−1` holds mod `ℓ^b` at the odd exponent `ℓ^(b−1)(ℓ−1)/2` by the binomial theorem in the ring with the roots adjoined. Take any common odd multiple. This makes `C_i=0 mod ℓ^b` by (10)'s definition, giving the assertion. These congruences can equivalently be read in an unramified extension at ℓ. In particular there is no assumption excluding exceptional lifting at ℓ.

### 7.2. Common factors with the other start

Choose `π=v+u√2` of norm `−p` as in §1. We can take `|u|,|v|≪√p` by multiplying by a power of `λ=3+2√2` to put the positive real value in `[√p,λ√p)`, with `u>0`. Use `π_j=v_j+u_j√2=π λ^j`. For every integer j, `π_j>0>π̄_j`, so `u_j>0` and `|v_j|<√2u_j`. Indexing from this start (not necessarily a minimum), the norm walk at `2j` has `X_{2j}=u_j(2u_j−v_j)`; take the next neighbor `X_{2j+1}=u_j(2u_j+v_j)`. These are the exchanges of §1: the next u is `3u_j+2v_j`, and `v_{j+1}=4u_j+3v_j`. Their sum is `4u_j²`.

Further require `ℓ≡3 mod 8`, `ℓ∤2upD` and that λ have order `ℓ+1` in the norm-one group of `𝔽_{ℓ²}/𝔽_ℓ`. For `c²=−p` in `𝔽_ℓ`, the element `α=π/c` is in this group. Thus `ℓ|u_j` exactly when `λ^j α=±1`, one class mod `(ℓ+1)/2`. Its parity is determined by whether α is a square in the norm-one group, since `4∥ℓ+1`. The two c choices agree. This square test is also whether

    2(v+c)/c = 2+α+α^(−1)                                          (12)

is square in `𝔽_ℓ`. The right side is nonzero since `ℓ∤u`. One direction uses the trace of a square root of α; for the other divide `1+α` by a square root of the displayed element.

Consequently if **the parities agree** and the odd integers `(ℓ+1)/4` are pairwise coprime, then the product H of the primes divides both terms of one adjacent pair on **each** walk, by CRT on the norm walk and (11) on the tie. Moreover `(2H)²` divides the sum of the exhibited adjacent pair on each walk, on the tie by (10) at odd i. Every X on both walks is odd: both N's are even so (3) gives `X_{i+1}≡X_{i−1} mod 2`, and the two initial terms are odd in each case. We assert no higher-power transfer on the norm walk. These conditions suffice without any assertion that the components are disjoint or connected.

### 7.3. Completing a transfer with one odd prime

There is a useful sufficient test on a single prime ℓ satisfying (11), `ℓ≡3 mod 8`, λ of order `ℓ+1`. Only in this paragraph allow also `ℓ|u` in §7.2: then the index j=0 suffices, and we need not use (12). Take h odd and `h≡3 mod 8`. Suppose

    ℓ | hp+2,       ℓ≡−2 mod h.

Put `e=(ℓ+2)/h`. Then `e≡7 mod 8` and `ℓ|p+e` since `ℓ∤h`. Thus `8ℓ|p+e`, and (8) II works with `A=ℓ,B=2,g=(p+e)/(8ℓ),t=h`. Both walks supply `2ℓ` on adjacent sums. Conversely this is exactly the divisibility test for those letters and quotient h; its truth is **not** implied by visibility. One convenient case is `h=b²+2`, b odd, `ℓ>h`: then (11) follows from the two displayed tests and `ℓ≡3 mod 8`. Indeed `(h/ℓ)=−(−2/h)=−1` by reciprocity, while `p≡−2/h` and `D≡b²/h` modulo ℓ.

At `753001` take `h=3, ℓ=19`: `3p+2=19·118895`, and λ has order 20 mod 19 (λ has full 2-part and `λ⁴=577+408√2` is not 1). The shift is 7, with `g=4954`. So both universal starts supply a paying letter that the two CORNERS walks together lack. In the indexing of §3 the norm walk has `19|gcd(X_{−2},X_{−1})`, and the tie has the pair at index 9 by (11). For fixed `(h,ℓ)` the payment is exactly the classical Type II congruence `p≡−e mod 4AB`, `e|A+B`, with `A=ℓ,B=2`. It does not use visibility. Here this is `p≡145 mod 152`, compatible with `p≡1 mod 840` by CRT; Dirichlet alone gives infinitely many such hard primes. At 753001 §7's `F=11` route was easier still.

**Separate density sketch (relative to §11, including Dedekind ERH).** For each fixed `h=b²+2` as above, the eligible ℓ have positive lower density among primes. Prescribe `ℓ≡3 mod 8, ℓ≡−2 mod h` and `ℓ≡1` at odd primes through a large fixed K not dividing h. This excludes every odd factor through K of `ℓ+1`. Apply §11 with W replaced by the lcm of W and h, taking K larger than the prime factors of h: the starting density is now `1/(4φ(lcm(W,h)))` by the fixed-AP PNT, and the same estimates discard a fraction `O(1/K)` plus an arbitrarily small tail. Each such `ℓ>7` gives infinitely many `p≡1 mod 840` in the required class by Dirichlet. This is a fixed-quotient congruence family with a common-factor interpretation, not a new covering theorem.

## 8. A handover at one p, including a prescribed part of the payment

The sufficient prime tests of §7.2 already imply common occurrence; no additional constraint or information comes from the walks. The choice of opposite residues modulo d is elementary CRT; the content of this Chebotarev and sieve calculation is achieving it together with the F window and roughness below.

**Theorem (relative to §0 R2 inputs).** For every sufficiently large hard prime p, choose **any** prime `p^.045 ≤ d ≤ p^.05`, `d∤p+1`, and **any** unit κ mod d. There are at least `p^(.69−o(1))/d³` distinct actual integers M as follows:

1. `M=2ABC`, where `ABC` is squarefree with 401 prime factors, 291 in A, 54 in B, 56 in C. Each prime is `≍p^(1/401)` and satisfies (11). The **whole** `ABC` divides the two consecutive X's in a single pair on the norm walk and also in a single pair on the tie. The **whole** `M²` divides the sum of the exhibited adjacent pair on each walk. The 2 in M comes from the sums, not the odd X's.
2. With `F=4M−p`,

       p^.69 ≤ F ≤ 2p^.69,     F=dR,     A≡κ,  2B≡−κ mod d.            (13)

   All prime factors of R exceed `p^.0004`, so `Ω(R)≤1613` for large p. The point of the large d is that this is already the **single required class** modulo d on a genuine opposite-divisor test using only factors of M. No subgroup enlargement is used.
3. For this assignment the remaining condition for full II is exactly

       R | (A+2B)/d.                                                (14)

   At a hit take `(A,2B)`, `g=C`, `e=F` in (8). Size permits it: `(A+2B)/F ≍ p^(291/401−.69)`. The Jacobi sign on the remaining product is `(-2AB/R)=+1`: at each `ℓ|ABC`, `(ℓ/F)=(-F/ℓ)=(p/ℓ)=−1`, and `F≡7 mod 8`, so `(-2AB/F)=+1`; remove d by (13). The odd count `291+54=345` of primes in AB is necessary. An even count would instead give `(-2AB/F)=−1`, impossible at a hit since `F|A+2B` gives `−2AB≡A² mod F`. The positive sign on R is **not** squarehood at each prime of R.

Thus one may take actual factors simultaneously from two unlimited recurrences, move into the ordinary least-denominator range and spend them on a power-size part of the required class. The large terms on those walks are **not** the candidates M. The passage to M is factor extraction, not any of §3's retention operations. The two walks and the prime tests of §7 can be fixed before d,κ are selected; the indices used depend on the factors. No assertion that these launches are necessary for the arithmetic construction, that one can control the prime factors of R individually, or that even one (14) succeeds.

**Why these particular constraints?** A purely odd product of the primes used below gives `F≡0 mod 3` since each is `1 mod 3` (we exclude small odd factors of `ℓ+1`). Every positive divisor of the odd product would then be 1 mod 3 and both (5) tests would fail. The 2 is necessary to avoid that trap in this construction. The number 401 gives margin to discard *any two positions* in the product count. [LIULIFT §10](../z120/LIULIFT.md) places an actual large prime on a partially paid Type I row by quadratic-form sieving, including splitting of the other primes there; here the new support and simultaneous-index claims are different, and no such splitting is asserted. LIULIFT §12.1 also warns that at almost all p a different completion label cannot just repair a large partial match.

## 9. Constructing the common prime classes

Here and in §§10–11 all asymptotics are as p grows, **uniform in p**; the analytic variables count auxiliary primes, not p. Set `P=(p/8)^(1/401)`. Positions will use primes in `[P/2,2P]`. Fix a large absolute K, chosen finally, and let W be the product of odd primes through K. Subscripts on the prime positions are not walk indices.

First use only finite Frobenius tests. Require `ℓ≡3 mod 8`, `(p/ℓ)=−1` and a single value of (12)'s square test, the same throughout. These can be selected by a conjugacy class in

    E=ℚ(ζ₈, √p, √(2(v+c)/c)),   c²=−p.

This is Galois: the product of the two squared radicands `2(v±c)/(±c)` is `8u²/p`, a square over `ℚ(ζ₈,√p)`. It has bounded degree, ramification only at 2,p, and `log |disc E| ≪ log p`. Indeed outside 2,p the numerator factors `v+c,v−c` have no common prime, their product is `2u²`, so the quadratic radicand has even valuations. The discriminant bound follows also by clearing the denominator with `c²`, using the polynomial sizes of u,v and the tower discriminant bound. The two initial conditions specify an automorphism on `ℚ(ζ₈,√p)`; take any extension, then its conjugacy class. The single value means the one realized, even if the radical already lies in the base field. The sign of the square root in (12) is well defined for this test: Frobenius fixes c, and changing its sign preserves the square test as in §7.2. Omit primes dividing `2upD`, costing `O(log p)` positions in a prime sum.

Require `(D/ℓ)=−1` as well. Require one reduced residue at each odd prime w through K, with all positions 1 mod w except possibly the last position. In that last position choose a nonzero square y mod w with `y≠−1` and `8y≠p mod w`. For 3 and 5 take 1, using the hard classes; from 7 on there are at least three squares. This keeps F prime to `2W` and keeps each `ℓ+1` free of odd prime factors through K.

For clarity about entanglement take `D/2=m s²` with m squarefree (not the radical in general); thus `m≡1 mod 4`. On our 2-adic class the extra test at D reduces to `(m/ℓ)=1`. If `m|W` it follows from the square digits. Otherwise its part outside W costs one independent sign, by the coprime conductors and the ramification of E. Thus the finite test at each position has density `δ_j` satisfying

    c₀/φ(W) ≤ δ_j ≤ 1/φ(W)                                         (15)

with `c₀=1/32` sufficient since `[E:ℚ]≤16`. This describes the Frobenius set in `E′=E(ζ_W,√m)`. In particular E and the odd cyclotomic fields used at moduli prime to p are disjoint by ramification. We retain only the finite tests for now; neither full order of λ nor pairwise compatibility of the odd parts has yet been imposed.

### 9.1. Prime sums used below

For one such position write `w₀` for a fixed smooth nonnegative function supported in `(1/2,2)`, bounded by 1, positive near 1. Let χ be a Dirichlet character modulo `l≤p`, `(l,2pW)=1`. Uniformly for `|t|≤p²`,

    Σ_{ℓ passing} w₀(ℓ/P) χ(ℓ) (ℓ/P)^{it}
      = δ_j μ_j(χ) I(t) + O_K(P^(1/2) log^O(1) p),
    I(t)=∫ w₀(x/P) (x/P)^{it} dx/log x.                           (16)

Here the mean `μ_j` is 1 for the principal character. Write `m′=m/(m,W)`. If `m′>1` and `m′|l` there may also be the quadratic character with conductor `m′` (understood as the product of the local Legendre characters), with mean 1: the prescribed digits on W are squares and `m≡1 mod 4`. Otherwise every nonprincipal mean is zero. Indeed average the test against χ on the compositum: over the odd cyclotomic variables the only additional condition beyond W is the product of these signs. To see disjointness explicitly, E is disjoint from `ℚ(ζ_{Wlm})` (the subfield intersection would be unramified at every finite prime); adjoining `√m` just selects that cyclotomic character. Missing Euler factors at primes of l are harmless.

Here are details on the hybrid error, to distinguish a fixed-degree estimate from a Chebotarev error with degree growing like l. Expand the bounded-degree class function on `G=Gal(E(ζ_W,√m)/ℚ)` as a linear combination of inductions of one-dimensional characters of cyclic subgroups. Indeed the indicator of a conjugacy class is a constant multiple of the induction of the point indicator at a representative from the cyclic group it generates, and Fourier expansion there suffices. Coefficients and number of terms are bounded in terms of K. Perform the twist on `G′=Gal(E′(ζ_l)/ℚ)`, the fiber product over the intersection (possibly nontrivial for `m′|l`). The preimage H′ of a cyclic subgroup `⟨g₀⟩` of G is abelian, being a subgroup of `⟨g₀⟩×Gal(ℚ(ζ_l)/ℚ)`. Inflating the induction and twisting by χ therefore induces the product character on H′ over the same fixed field `E′^{⟨g₀⟩}`, with the twist transferred by the norm. This gives finite-order Hecke characters over fields of degree `O_K(1)` and logarithmic discriminant `O_K(log p)`; the conductor norms are `p^O_K(1)` by conductor-discriminant for the cyclic extension and multiplication by the lifted modulus l. Dedekind ERH implies GRH for these Hecke functions by abelian factorization over the fixed field. Their pole terms give exactly the averages just computed (induction of characters, or Frobenius reciprocity).

In the smoothed explicit formula this costs `O_K(√P log^O(1) p)`: for the von Mangoldt sum with the indicated twist in t, the weight at a zero of ordinate γ is `≪_K √P (1+|γ+t|)^(-2)` by Mellin inversion and integration by parts. The standard Hecke zero count per unit interval is `O_K(log(p(2+|γ|)))`. The same estimate applies with weight divided by `log x` on this support. Omitted higher prime powers (including residue degrees above one) cost `O_K(√P log^O(1) p)` by the degree bound; ramified primes and deleted primes cost only powers of the logarithm. This proves (16) with no power of l in the error. We use `I(t)≪_j P(1+|t|)^(-j)/log P` for any fixed j.

## 10. Building M at the target, with room for deletions

Use ordered 401-tuples of primes passing §9. Repetitions are provisionally allowed. Split the positions as in §8. Impose

    A≡κ,   B≡−κ/2,   C≡−p/(4κ²)  mod d.                            (17)

These imply (13)'s congruences, since `M=2ABC`. Give each prime the weight of (16), and the tuple the further weight

    Ψ(log(8ABC/p)/Δ),    Δ=p^(−.31),

with fixed smooth nonnegative Ψ at most one, supported inside `(1,3/2)` and not identically zero. This enforces the claimed F range for large p. Write `U=F/d`. We sieve `U` to remove primes up to `Z=p^.0004`, with level `p^.005`.

**Uniformity needed for deletion.** The following count is also used after fixing *any* j positions, `0≤j≤2`, at primes in the support interval passing §9; their weights can be omitted for an upper bound. Let `n=401−j`; all blocks retain at least 52 positions. With constants independent of K apart from the indicated densities, put

    V_j = Δ (P/log P)^n (∏_{free i} δ_i) / φ(d)³.                    (18)

For `j=0` the sifted weight is `≫ V_0 L_W / log Z`; for any j it is `≪ V_j L_W / log Z`, where `L_W=∏_{w|W}(1−1/(w−1))^(−1)`. It is important that the *same* local factor occurs. Implied constants here can depend on fixed weights and 401, not on how large K is chosen. Onsets may depend on K.

**Distribution.** For a squarefree sieve divisor s supported on primes `≤Z` outside `2W`, first assume `s≤p^.006` and either `m′=1` or `m′∤s`. The condition `s|U` is the single product congruence `8ABC≡p mod s`. Since `d>Z` and `d∤m`, (16) with `l=ds` has no exceptional mean. All factors being tested are units at s and d: d is larger than `2P`, their sieve primes smaller than `P/2`. The weight subject to this congruence and (17) is

    H_j/φ(s) + O_K(p^(−.01) V_j),                                  (19)

where `0≤H_j≪V_j` is independent of s and `H_0≫V_0`. To prove this use three character sums mod d, one shared character mod s, each with its orthogonality denominator. Remove the fixed positions by incorporating their residues in the targets. Invert Ψ on the log scale: the kernel is `O_J(Δ(1+Δ|t|)^(-J))`, up to the fixed factors' phase. Truncation at `p²` costs less than any required negative power by smoothness. The all-mean term from (16) is exactly the corresponding product of prime integrals with the log constraint, times the densities and the four orthogonality denominators. For j=0 its size before these latter multipliers is `≍ Δ (P/log P)^401`: use the logs of the normalized factors as coordinates near zero, since `8P^401=p`. The upper bound with fixed positions follows by integrating one free variable last.

When **every** prime sum contributes an error, the kernel costs `O(1)` in integral and orthogonality costs at most 1, giving `P^(n/2) p^o(1)`. Relative to (18) this is at most

    p^(.31+.15−399/802+o(1)) < p^(−.03).

If at least one mean occurs, the decay of `I(t)` gives an integral cost `O(Δ)` after removing the factor `P/log P`. The common s-character must be principal. Every block with even one mean still costs `1/φ(d)` in the average. A block made entirely of errors can lose a factor d, but saves at least `P^26`, so even its net saving exceeds `p^.014` for large p. A mixed block with one error alone saves only `P^(1/2−o(1))`, **not** `p^.01`. For this reason one must either keep such terms or use a sharper version of the mean/error split. We use the latter: for the principal character in (16), replace `δ_i I(t)` throughout by the **actual principal sum** (with weights) at that position, and put the error for that character equal to zero. Equivalently, group the expansion by the four characters **first**:

* For all four principal, keep the exact integral of the product of the actual sums as `H_j/φ(s)`, including the `φ(d)^(−3)`. This does not depend on s. Its bounds just proved by the prime integrals persist: in the comparison to those integrals, terms with an error and a mean cost `O_K(P^(−1/2) p^o(1) V_j)` or smaller, already carrying all three d denominators. The all-error comparison is smaller still.
* Otherwise, still assuming `m′=1` or `m′∤s`, if the s-character is nonprincipal all positions are errors. With principal s-character at least one full d-block consists of errors. Re-expand the actual sums of the remaining principal blocks into means and errors **inside** the t-integral: if any mean survives, its decay gives the Δ factor and the full error block gives the stated saving. If none survives use the all-error estimate.

This proves (19); no positionwise power saving of `.01` has been used.

**Sieve and possible character intersection.** If `m′>1` omit one prime `w_*|m′` provisionally. All remaining sieve products satisfy (19). The dimension-one fundamental lemma at the stated level gives upper and lower bounds by fixed positive multiples of the main term times the local product. For clarity, one can use the classical linear sieve with fixed `sieve parameter = log(level)/log Z = 12.5 > 2`, bounded upper/lower coefficients and local densities `1/(w−1)` on the retained primes. The usual dimension condition follows from Mertens on all odd primes, hence uniformly after deletion of any primes. Summed errors cost `O_K(p^(−.005)V_j)`; also for the upper bound no positive lower bound on `H_j` is needed. The local product through Z is `≍ L_W/log Z`, with or without one or two additional omitted primes.

If `w_*≤Z` we must subtract tuples with `w_*|U` for the lower bound. If `m′` has another prime, omit one such further prime from this upper sieve, and apply (19) with `w_*s` in place of s (`w_*s≤p^.0054`). This costs `O(V_0 L_W/((w_*−1) log Z))` plus negligible error. If `m′=w_*`, every individual prime has prescribed Legendre sign there; the count with `w_*s` is instead (19) with the main term multiplied by either 0 or 2, the same multiplier for all s. Indeed the s-character extended to `w_*s` has just two possible nonzero means: principal and the character at `w_*`; for the latter the actual sums are the principal ones times the prescribed sign, and (17) is unaffected. All other characters have the same error bounds as before. Thus the same upper estimate holds. Since `w_*>K`, choose K large so this subtraction is harmless. This proves the claimed sifted bounds.

## 11. Imposing the two actual orbits

The prime tests not yet imposed depend on one or two positions only. If among the finite-test primes in one position we discard a fraction at most ε (measured relative to `δ_i P/log P`), or in a pair of positions a fraction ε relative to `δ_i δ_j(P/log P)²`, the cost after the sieve is `O(ε V_0 L_W/log Z)` by (18), keeping those positions fixed and summing. We show that the total fraction in these estimates tends to zero as K is taken large, with p sufficiently large depending on K. No independence of the sifted positions is assumed.

**Period interference.** For a repeated prime the cost is negligible. For an odd common prime `r|(ℓ_i+1,ℓ_j+1)` one has `r>K`. Up to `√P`, Brun–Titchmarsh at modulus `Wr` bounds the count in each position by `O(P/(φ(W)(r−1)log P))`, independently of the other imposed signs. Sum the product using (15), costing `O(1/K)` in fraction. Above `√P`, summing `(2P/r+1)²` up to `2P+1` costs `O(P^(3/2))`, negligible for fixed K. Thus we can require the pairwise coprimality in §7.2.

**Order of `λ=3+2√2`.** Here are the details of the Hooley step, since it is in the nonsplit torus, not an invocation of an unproved assertion about orders for each prime. For our `ℓ≡3 mod 8`,

    λ^((ℓ+1)/2)=(1+√2)^(ℓ+1)=−1 mod ℓ.

Any failure of full order therefore gives an odd prime `r>K` dividing `ℓ+1` with `λ^((ℓ+1)/r)=1 mod ℓ`. Use

    K_r = ℚ(√2,ζ_r,λ^(1/r)).

This Galois field has degree `2r(r−1)`. Indeed in `ℚ(√2)` the unit `λ=(1+√2)²` is not an rth power (the fundamental unit assertion also follows by checking no unit between 1 and `1+√2`); adjoining `ζ_r` has degree `r−1` and cannot make it a power by norms. The normalized log discriminant is `O(log r)` by the cyclotomic and binomial discriminants in the tower. It ramifies only at 2,r. The bad Frobenius sends `√2→−√2`, `ζ_r→ζ_r^(-1)`, and `λ^(1/r)→λ^(−1/r)`: the last test is exactly the displayed power identity, since a further root-of-unity factor would survive mod ℓ. This involution is central by checking the generators (an arbitrary automorphism sends the radical to a root of unity times itself or its inverse). Thus the prime splits completely in its fixed field, Galois of degree `r(r−1)`, with the same upper bound on normalized log discriminant by the tower law.

For fixed `K<r≤T`, bound the count with just the residue mod W and this splitting test. Disjointness by ramification and fixed-field Chebotarev give an upper main-term bound `O(P/(φ(W)r(r−1)log P))`, with absolute constant. The sum costs fraction `O(1/K)` by (15). Now take T sufficiently large **after** W. For `T<r≤√P/log⁶P` the unrestricted split-prime count, by the GRH prime ideal theorem divided by the degree, is

    ≪ P/(r(r−1) log P) + √P log²(2Pr).

Indeed every such prime contributes the full degree in degree-one prime ideals. The sum costs fraction `O(φ(W)/T)+o_K(1)`. From there to `√P log³P`, Brun–Titchmarsh for `ℓ≡−1 mod r` costs `O(P log log P/log²P)` by partial summation over r. Above this last cutoff, ℓ divides some nonzero norm `Norm(λ^i−1)` with `i≤3√P/log³P`. The sum of their logarithmic sizes is `O(P/log⁶P)`. Both latter costs are negligible for fixed K. These are averages over the auxiliary primes only, at the same p.

This finishes the deletions. The positive remaining weight is `≥ p^(.69−o(1))/d³`. A squarefree product comes from at most `401!` ordered tuples, so the same bound holds for distinct M. §7 places all the factors on the two walks, and §10 gives (13). This proves the theorem.

**Counting warning (elementary, with the PNT).** One cannot simply try harder to finish the 401-prime construction unchanged. Even allowing *all* completions at M, over `x<p≤2x` at most `O(x/(log x)^401)` primes could succeed with this size profile and roughness. There are only that many M by counting ordered products of primes `≍x^(1/401)` (and the factor 2). For each, the number of labels `4d′+1` or `u′+v′` from (5) is bounded by an absolute constant because M is squarefree with 402 prime factors. Each label is `O(x²)` and has only boundedly many divisors supported on primes `>x^.0004`, by counting prime factors with multiplicity. But **all** of F, including d, is supported there, and F determines p. This warning concerns only the frozen profile, not the two universal sources. The asymptotic onset for the supply is also not intended as a numerical bound.

**Remaining question.** What the theorem supplies at one p is a transfer of an entire candidate with a prescribed partial hit, not the final selection. Drop the frozen size, roughness and 401-prime conditions. Keep the common-index compatibility of §7.2 at the odd primes of AB, allowing arbitrary free C in `M=2ABC`. Can one force `F=8ABC−p>0, F|A+2B` for coprime A,2B from this source, or another type of exit when this fails? §7.3 carries out one subcase; the counting warning explains why the much more populated partial hits cannot complete the argument as they stand.

## 12. Free cofactor instead: approximating the paying ray of §7.3

Here the restriction on the size profile of §11 is removed. We keep only one common prime ℓ, and try the **actual** `h=3` exit of §7.3. We can make its relative error small in real size and zero in a prescribed progression simultaneously. Unlike §8, we make no roughness demand on the residual modulus or cofactor.

**Theorem (relative to §0 R2 inputs).** At every sufficiently large hard p, for each `p^.84≤Y≤p^.88` and each prime `7<d≤p^.0005` prime to `p+1` (also `d=1`), one can find `≫ Y p^(−.001)/(d² log p)` distinct primes `Y≤ℓ≤2Y` with (11), `ℓ≡3 (8)` and λ of order `ℓ+1` as in §7.2, and positive C with

    M=2Cℓ,   F=4M−p>0,    d | F,ℓ+2,
    0 ≤ T = 3F−(ℓ+2) = (24C−1)ℓ−(3p+2) ≤ Y p^(−.001).             (20)

Thus `2ℓ` comes from each walk and divides the ordinary candidate M. We have `F≍ℓ` and `T≡0 mod d`. The **exact** condition `F|ℓ+2` on this branch is equivalent to `T=0` for large p. This would require `ℓ|3p+2`. At most **one** prime `ℓ≥p^.84` can do that, since two distinct such primes have product larger than `3p+2`. The count of approximations gives no information on whether this exact test passes. In particular a prime with `3p+2` prime cannot pay by this particular large-ℓ ray (`24C−1>1`); the theorem gives no guarantee of a hit. It does not assert that §7.3's exact hits can be put in these size bands.

**Proof.** Write `Y=p^α` and `L=Y p^(−.001)`. Use all positive integers C in `[p/(10Y),p/(9Y)]` with `C≡−p/16 mod d`. At each choose ℓ in the interval of (20), of length `H_C=L/(24C−1)≍p^(2α−1−.001)` inside `[Y,2Y]`. These intervals are disjoint since `24ℓ>L`. Require `ℓ≡−2 mod d`; this gives the two divisibilities. For d=1 drop both d conditions. There are `≍p/(Yd)` values C, so `Σ H_C≍L/d`.

Fix a large constant K as before. Let W now be the product of odd primes through K **excluding** d if prime; put `V=8Wd`. Require `ℓ≡1 mod W`, `ℓ≡3 mod 8`, and the two signs (11). The prime density of these tests is at least `1/(4φ(V))`: the sign at p is independent by ramification. The sign at `p+1` is either automatic (if m of §9 divides W) or independent since `d∤p+1` when d is prime. By effective Chebotarev under Dedekind ERH the total is at least

    (1−o(1)) Σ H_C / (4φ(V) log(2Y)).                               (21)

Indeed the field `ℚ(ζ_V,√p,√D)` has degree `O_K(d)` and normalized log discriminant `O_K(log p)`, and we can use the coarse error `O_K(d²√Y log^O(1) p)` at each endpoint. The same estimate below with `d` replaced by `dr²` suffices even summed over `r≤p^.015`: per C the summed error is `≤ p^(.001+.075+.44+o(1))` against `H_C/φ(V)≥p^(.6785−o(1))`.

We impose the λ-order test in the proof of §11, with the following changes to retain the narrow intervals.

* A bad odd r dividing `ℓ+1` is `>K`, `r≠d`. Through `p^.015` use effective Chebotarev in the compositum of the degree `r(r−1)` fixed field there and `ℚ(ζ_{Wd})`, imposing the odd progression only. These fields are disjoint by ramification, the Frobenius element is a singleton conjugacy class, and the degree and normalized log discriminant are `O_K(dr²), O_K(log p)` respectively. Thus the main cost is a fraction `O(Σ_{r>K}1/(r(r−1)))` of (21), and the errors were covered above. Choose K sufficiently large.
* Up to `√Y p^(−.0025)` next, apply the unrestricted GRH prime ideal bound of §11 on `[Y,2Y]` (no progression); disjointness of the intervals is important. This costs `O(Y p^(−.015) + Y p^(−.0025) log² p)`, negligible against (21), which is `≫_K Y p^(−.002)/log p`.
* On `√Y p^(−.0025)≤r≤√Y p^.0025` use Brun–Titchmarsh **in each interval** at modulus Vr, retaining the class mod V and `−1 mod r` but dropping the two signs. Here `log(H_C/(Vr))≥.25 log p` for large p by the lower bound on α. With the constant 2 in Brun–Titchmarsh, the fraction of (21) lost is at most

      (8·.88/.25 + o(1)) Σ 1/(r−1) < .4,

  since the sum over primes in this band is `≤log(.4225/.4175)+o(1)` by Mertens.
* Above this use norms as in §11 with `i≤3√Y p^(−.0025)`, at cost `O(Y p^(−.005))`. Again count globally, not once per C.

Omitting primes of the norm representation coefficient u if desired loses only `O(log p)`. A fixed fraction of (21) remains. Apply §7 for the common factor and (20) for the asserted tests. ∎

Thus in this last approach the remaining difficulty is already visible in a **linear** integer `3p+2`: finding the factorization in (20) with zero error, or changing the quotient h when the integer does not admit it. Neither choosing many disjoint intervals nor increasing the indices in the two walks solves that problem.
