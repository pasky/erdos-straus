## §0
Result: Ranked defect factors escape three least-correction traps including 229849 (finite, even with word stops only); a different, unbounded-width search has a polynomial peak bound and simultaneous traps on ≫ R/log^{3/2}R ES-soluble primes p≡1 (840) in (R,2R], without Schinzel H.            Label: PROVED (elementary peak bound; supply rel. BV, semilinear and Selberg sieves, Mertens and the z79 almost-all result; elementary §7 prefix with eventual applicability rel. Burgess–Vinogradov); CERTIFIED finite tests (lane engines plus scoped Opus replays, §§6–8)
Scope: Full 4/p as exit test in the unbounded search. Widths 2+u from sparse catalogs with restricted collisions and divisibility chains at high targets (§2); **one singleton plus repeated equal terms** per edge. Not arbitrary partitions, not a trap for arbitrary failed-state rules, not a resolution of ES.
Review: cross-model (`data/z86/xreview/REVIEW_ESCAPE_OPUS.md`, scope and independent replay ranges §§4–6)
Triage: BARRIER-SCOPED; METHOD-CX (§1); NULL (§§7–8)
STATUS delta: none

# Failed reverse divisibilities and unbounded fans

## 1. Retaining a failure

Take p prime 1 mod 8, χ the Legendre symbol, q the least positive nonresidue. Pool `[1,p)` states y starting at q and all positive divisors of **p−1** (the latter all positive-character, by reciprocity). Factor p+y=ab. For a<p and χ(ay)=−1, put f equal to the least **positive** residue of −b mod y.

* At f=1, `p=tay−a−y`, `t=(b+1)/y`, an opposite-sign ES exit by the five-slot lemma (`FOREST_DEEP_ASTRA.md` §2, including boundary words).
* At f>1, adjoin z=fa if below p and χ(f)=1. We have `y | p+z`, since `p+z=a(b+f)−y`. Thus y becomes a legal opposite-sign divisor in the next state. There is **no** demand for `z | p+y`.

This pays the failed reverse congruence by multiplying the proposed divisor rather than retaining only completed representations (`../z85/DESCENT.md` §4). It also differs from the one-way graph in `../z83/ES_JUGULAR.md` A: the *next* state rather than the previous one is above the divisibility. The correction f is smaller than y for y>1, but af need not decrease. At **322030801**, y=17, a=9, b=35781202 give f=7 and z=63. There a=314, b=1025576 exit, giving the triple `(80507716,411523643644180,422048689787177848370)`. The unguarded factor seed 8 also exits directly.

**Finite result (§6).** The joint seeds work throughout the old 18-prime panel, the larger hard controls and all 14 barren canonical cases. But at **229849, 3354649, 4681609** their joint closures contain respectively **115, 544, 163** states without an exit. Adding the following test from `notes/z86/WILD.md` §1 as a stop at *every* reached negative x also fails on all three: `A=−p mod x, B=−1/p mod x, h=(AB−1)/x`, stop if h=0 or `h | (p+A)/x, χ(h)=1` (includes carry two at odd x). These are not full-window traps: at 229849 even y=23 admits `2p+3=23·19987`, `6 | (p+23)/4`, giving `(57468,574306458,88002510043228)`. The failure is of the sign-preserving least-correction rule with the stated stops, not of connectivity with unrestricted intermediate residues.

## 2. Unbounded width, arbitrary rerooting along fans

The second attempt does not bound the number of copies of a unit fraction. Use an oriented edge

    x → y  iff  4/p = 1/x + (1+u)/y,       u positive even, x,y positive integers.       (1)

Call this a fan of width 2+u. Traverse edges **either way**, for any number of steps. For example `u=2^t, t≥1` corresponds to redistributing `1/(y/2^t)` into equal terms, but the overall state is integral. Already from x=p the admissible t are unbounded at a *fixed* p. For a vertex x try **all** positive integral two-term completions of `4/p−1/x`; such a vertex is an exit. It need not result from merging terms of (1). Complete arbitrary four-term components are not part of this rule.

Let `p≡1 mod 24` be prime. Start simultaneously at p and all four greedy denominators

    X=(p+3)/4,   Y=(pX+2)/3,   Z=(pXY+1)/2,   W=pXYZ.

These are integers, since X,p≡1 mod 3 and X,Y,p odd. Write `n(x)=x/gcd(x,p)` for the level of x. The **target level** of (1) is n(y), even when traversing backwards.

**Theorem.** Fix any set S of positive even integers with `#(S∩[1,T]) ≪ T^α`, `0≤α<1/8`. For `≫_S R/(log R)^{3/2}` primes p in `(R,2R]`, `p≡1 mod 840`, the starts reach **no** exit in **any** graph of (1) subject to the following three rules:

1. At target levels `≤p^7` the labels u must belong to S.
2. At each target level `>p^4` the labels of edges with that target level are totally ordered by divisibility. The chain may depend on p and the level. Above p^7 labels need not belong to S at all.
3. For each `N≤p⁴`, **at most one** p-multiple points to pN. This is automatic for any chain at that target (even separation of multiplicities by a factor 4/3 suffices for uniqueness).

These primes can simultaneously have `≫ log²p` ordered (★) solutions outside the search. In particular **any fixed divisibility chain** of even labels works as a catalog and as the whole allowed graph, including all powers of 2. A path-dependent choice is fine if the used edges satisfy all three rules. The third restriction is substantial even for very sparse catalogs: dropping it allows two-step re-entry that shrinks the trapped population to `o(R/(log R)^{3/2})` for some catalogs (§5). This is a simultaneous obstruction for a specified class of unbounded searches, not an obstruction to ES or even to all two-value representations: allowing all odd multiplicities at every level would already link p to every pN with N odd (`1+u=3N`).

Unlike the conditional fixed-arity obstruction of `../z85/DESCENT.md`, this does not require admissible polynomial tuples or a finite formal tree. The price is the very specific shape of the representations. The key issue is whether an arbitrarily high excursion can return at a different small denominator.

## 3. Peak elimination (PROVED, elementary)

Orient the graph as displayed in (1). Write `m=1+u`. If y=pN then

    x=pN/d,             d=4N−m>0,  d | pN.                         (2)

Thus either `x=p n, N=n d`, or `x=n, p∤n, d=p h, N=n h`. If y=N is prime to p, the corresponding divisor `h=4N−pm` is prime to p, so `h|N`, `x=p n`, `N=n h`, and `(4n−1)h=pm`. In this case

    4n−1=p E,      E≡3 mod 4,      h=m/E≤m/3.                     (3)

In particular `n(x)|n(y)` always, and for p-free y we have `3N≤pm<4N` (use h≤N). There is at most one incoming edge to such a y at a level subject to rule 2: two distinct labels U>V have `(1+U)/(1+V)≥5/3` since `V|U, V≥2`.

**Two parents at pN.** Under rule 2 let there be distinct incoming edges with labels U>V. Write z for the parent at V. Since `pN=(1+V)pz/(4z−p)` and `px/(4x−p)>p/4` for the other parent x, we have `4z/(4z−p)>5/3`, giving `z<5p/8`. Thus z is p-free and

    N=z h,  E=4z−p≥3,  h=(1+V)/E,  D=U/V,
    F=4z−DE=p−(D−1)E,  d=4N−(1+U)=Fh+D−1,  Ed=p+FV.

Here F≠0: otherwise E=p and z=p/2. If F<0, V<p and N<p². If F>0, `gcd(d,h) | D−1`, while `d | p z h`. Hence `Fh≤d≤p z(D−1)`, and `N≤p z²(D−1)/F<p⁴`. No coprimality of U,V with p is needed.

**Horizontal steps.** The only two possible different vertices of level N are N and pN, the former only if p∤N. Ignore loops. If an edge points from pN to N it takes up the unique parent slot at N. If an edge points from N to pN, then `4N=p+1+U`. A strict incoming edge to N with label V would by (3) give `1<h=1+U−pV≤(1+V)/3`. This requires U>V, hence U/V an integer >p, impossible. In either orientation, after contracting horizontal edges, every vertex above p⁴ has **at most one neighbour of lower level**. This last assertion is about each contracted vertex, not the union of disconnected vertices at a level.

**Peak bound.** Take a simple path after contraction. An interior maximum strictly higher than both ends and p⁴ would contradict the preceding conclusion. Every exit is ≤2p⁴: in a sorted triple the first denominator is ≤3p/4, the second ≤2p times the first by the positive residual, and the third ≤p times their product. In fact the product bound gives `9p⁴/8`, and every exit has **level** ≤2p³: if the largest denominator is p-free, then one of the first two is divisible by p and their product is a common denominator for the residual. So from starts of level ≤p⁴ any exit can be reached without exceeding p⁴. From W, the only potentially higher start, it suffices to search to `max(p⁴, XYZ)≤p⁷` (X<p, Y<p², Z<p⁴). In particular all used labels on a pruned path satisfy `1+u<4y/p≤4 n(y)`.

**Finite result (§6).** With all `u=2^t`, the p⁷ search from the joint starts at **322030801** exhausts **401** vertices, no exit (largest exponent used in first discoveries: 199). Thus even the *infinite* graph misses. By contrast it escapes 12 of the 14 z84 barren canonical cases, not 104161 or 160441. For example at 21841 the path is `p → 11p → 33p`, labels 32 and 128, exiting at `(720753,5502,440620334)`. This is not a replay of flip connectivity.

## 4. Which small vertices can return? (PROVED, elementary)

Work in `(R,2R]` and discard `O_S(R^{8α+o(1)})` possible primes. Here and below a fixed number of polynomial equations of bounded degree per label or label pair, with also any divisors of those m's as data, fits this bound: up to target level p⁴ there are `O_S(R^{4α})` choices of m, each with `R^{o(1)}` divisors. Up to p⁷ use only **single** labels. The bound also pays for prime divisors of nonzero polynomially bounded integers. All discard estimates are upper bounds, not independence hypotheses.

* W has `n(W)=XYZ>p⁴` for large p. By peak elimination any path to an exit starts with an incoming or horizontal edge. In (2) with N=XYZ, either `4N=m+d, d|m` or `4N=m+p h, h|m`; each is a nonidentity polynomial equation for fixed data. The other horizontal possibility `4N=pm+1` is also nonidentical. Thus W is removed from consideration. In particular high labels cost only single-label exceptions.
* Y and Z are p-free polynomials of degrees two and four. For each of them, say A, an incoming edge gives `4A=pm+h` with `h|m` by (3). An outgoing edge requires `4A−p | m` since `gcd(4A−p,pA)=1`. Both are nonidentity tests per m and divisor. Thus they are isolated in the p⁴ search.
* X cannot have an incoming edge (`4X=p+3<3p`). The outgoing targets are exactly `pXL` with `L=m/3` integral. The level `N=XL` has `4N−1=pL+u`, so exclude p|u. In particular these targets cannot point to a p-free vertex by (3). Another incoming edge of label `m'−1` requires `4XL=m'+d, d|m'` or `4XL=m'+p h, h|m'`. Only the latter with `h=L, m'=3L` is identical, and it just returns X. An outgoing to another p-multiple requires `4XL−1 | m'`. Again this costs at most pairs of labels, and these leaves cannot go farther.
* For edges between p-multiples, `(p n)→(pN)` means `N=n h`, `4N=m+h`, `h|m`. For the pruned search list both indices of all such possibilities with `m≤4(2R)⁴`. No listed `pN` (including N=1) can point to a p-free vertex unless `p|4N−1`; exclude these primes. A p-free predecessor requires p to divide a **positive** `4N−m'`, also excluded at the label-pair cost. Hence the p-component in the pruned search stays on this list.

**Sparse reachable indices.** The sources `N/h=(m/h+1)/4` need not be sparse as a function of their *own* size. In fact every fixed odd n with `4n−1 | 2^t+1` for some t occurs among sources for the dyadic catalog. But every edge between p-multiples points weakly upwards and `3N≤m<4N`. In particular a simple path from p can first move **backwards** only at a target with competing parents, excluded by rule 3. Thus only

    𝓛={1} ∪ {N : 4N=m+h, h|N, h≥1, m−1∈S}

are needed for exits. Up to T this is a list of `≪T^{α+o(1)}` indices since `m≤4T` and `h|m`. For clarity, also discard primes dividing any `N∈𝓛` through `(2R)⁴` (cost `R^{4α+o(1)}`), and coincidences `XL=N` for such N and X-leaves of level at most p⁴ (one linear equation per N and label, cost `R^{8α+o(1)}`). In (4) below `a|N` always makes a invertible modulo `4N−1`.

**Actual completion tests.** Take primes for which every prime factor of X is 1 mod 3. Then `4/p−1/X=3/(pX)` cannot split (all divisors of pX are 1 mod 3). Nor can Y be an exit: since Y is p-free and much larger than p, any solution containing it has another denominator pT and a smallest denominator `A=(p+k)/4`, `k≥3`, `k≡3 mod 4`, A<p. Indeed at least one denominator must be a multiple of p. Clearing gives `p | 4T−1`, say `4T−1=p C` with `C≥3`, and

    Y = (p+k)(p C+1)/(4(k C−1)).

If k=3 then A=X, already excluded; otherwise the right side is at most `(p+7)(3p+1)/80` (decreasing separately), too small. Z is p-free and ≍p⁴, excluded by the level bound in §3. W is above even the general height bound.

At `pN` with `p∤4N−1`, an exit requires

    a b | N,        4N−1 | p a+b.                              (4)

Indeed the reduced residual is `(4N−1)/(pN)`. For any positive reduced numerator/denominator A/B, writing a two-term completion with denominators `g r,g s`, `(r,s)=1` gives `rs|B, A|r+s`, and conversely these suffice. If `rs|N`, then `r+s≤N+1<4N−1`. Otherwise remove one p on one side to obtain (4).

For **every** (4) and sufficiently large p, `a,b≤p/3`. Write `N=a d`, `b|d` and `j=(p a+b)/(4a d−1)`. Then `(4a−1)d≤pa+1`, giving `d≤(p+1)/3`; since d integral and p≡1 mod 3, this gives `b≤p/3`. If `a>p/3`, the same inequality gives `d≤p/4+2`. Also `a|b+j` so

    a ≤ d + (p+1)/(4d−3/p) ≤ p/4+O(1)

by convexity on `[1,p/4+2]`, a contradiction. Consequently for `N=XL` we have `4N−1=pL+u` and (4) would give `4N−1 | u a−L b`. Both terms are strictly below the modulus (`u=3L−1`). But u is even and `N=XL` odd, so equality is impossible. This kills the entire X-star, not just its initial guess.

It remains to prevent (4) on 𝓛. For any N the class in (4) has

    (p/(4N−1)) = (−ab/(4N−1)) = −1                              (5)

in Jacobi notation: each odd prime ℓ of N has symbol `((1−4N)/ℓ)=1` by reciprocity, and if N is even then `4N−1=7 mod 8`. This is a necessary sign for a hit, not a way to infer one.

## 5. Supplying traps and breaking them

We give the sieve details because a lower bound with uncontrolled dependence on a fixed progression would not suffice here. Let `L₀` be large and fixed, `M=840 ∏_{7<ℓ≤L₀} ℓ` over primes. Use classes `c mod M` equal to 1 mod 840 and, at the other primes, any nonzero square except `−3`. Denote their number by J. All classes give p a unit, X prime to every prime of M, and X odd and 1 mod 3. Put `H=R/(log R)^{3/2}`, `l=log L₀`. All implied constants below can be taken absolute unless subscripted, with R sufficiently large depending on L₀. We use ordinary Bombieri–Vinogradov, the classical semilinear sieve (lower function as in `../z82/GAP11_JLL.md` §4), the Selberg upper sieve, and fixed-AP Mertens. No JLL input.

**Lower bound per class.** For `δ=l^{−4}` sieve the primes p in `(R,2R]` on this class for X having no prime factor `r≡2 mod 3` below `z=R^{1/2−δ}`. On primes not dividing M the forbidden density is `1/(r−1)` at such r, zero otherwise. The available level is `R^{1/2−δ/2}` by BV (modulus Md for squarefree d coprime to M; one unit class by CRT; arbitrary log saving for fixed M,δ). The half-dimensional lower sieve therefore leaves

    ≫ √δ H / φ(M)

per class. Indeed `s=(1/2−δ/2)/(1/2−δ)>1`, `f_{1/2}(s)=2√(exp(γ)/(πs)) asinh√(s−1) ≫ √δ`, and the Euler product is bounded below by the one omitting only 2,3, of order `1/√log z`. Omitting further primes only improves the sieve dimension upper bound; constants in the little-oh need not be uniform in δ. This is the ordinary semilinear lower sieve on a sequence of primes, not an assumed distribution theorem on a thin subsequence.

Any remaining bad factors occur in a pair r,s≥z, counting multiplicity: their number is even by X mod 3, and three would be too large. Write `X=wrs`, `w≤R^{2δ}` with only primes 1 mod 3. For each w and `z≤r≤R^{1/2+δ}`, constrain s by `4wrs−3=c mod M`. Here `(wr,M)=1`, and c+3 is divisible by exactly 4 at 2, so this is one class modulo `M/4`. On this progression count s and `4wrs−3` both prime by the Selberg upper sieve. The bound is

    ≪ R/(Mwr log²R) · (M/φ(M))² · ∏_{a|wr, a prime}(1−1/a)^{−1}.

Indeed the progression length is `≫R^{1/2−δ}/M` when nonempty in the indicated dyadic X range (drop the constraint s≥z for the length estimate); away from Mwr the two roots are distinct, at a prime of wr outside M only one remains. Equivalently sieve the full dyadic interval of length ≍R/(Mwr) to `R^{1/30}` and use Mertens, ignoring primes of M. Endpoints of length O(1) are harmless. Both primes counted in the original range exceed that cutoff. The reciprocal sum over r is `O(δ)`; the weighted reciprocal sum over w is `≪√(δ log R)` by the Euler product over `1 mod 3` (the extra local weight costs a convergent product). Thus all bad pairs cost `≪ δ^{3/2} (M/φ(M))² H/M`, absorbed since `M/φ(M)≪l`. In total at least `≫ J H/(M l²)` primes survive with X fully split.

**Upper bound for (4).** Put `Q=4N−1`. For Q≤L₀ there is no hit by (5). For `N≤R^{1/10}` and one of the `≤τ(N²)` classes `p=−b/a mod Q` in (4) (reduce the ratio, then each prime of N contributes one signed exponent), set `G=(M,Q)`. At most `J·G^{−1+o(1)}` classes mod M are compatible, with an absolute constant: every prime ℓ>7 of G fixes one of at least `(ℓ−3)/2` choices and the 840 part costs a constant. For each compatible class the combined modulus is `D=MQ/G`. Sieve integers there for p prime and no inert factor of X. Away from D the sieve removes 0 mod r at all primes and also −3 mod r for `r≡2 mod 3`. The standard Selberg upper bound is `≪ H (D/φ(D))² /D`, by sieving to `R^{1/30}` on a progression of length `R/D≥R^{4/5}` for R sufficiently large. Thus the total on these N is

    ≪ (J H/M) l²  ∑_{N∈𝓛, N>L₀/4} N^{−1+o(1)} ≪_S (J H/M) l² L₀^{α−1+o(1)}.

Here factors `τ(N²), (Q/φ(Q))²` and the small-prime losses on G are all `N^{o(1)}` independently of L₀. This is absorbed by taking L₀ large enough. For the remaining `R^{1/10}<N≤(2R)⁴` the trivial progression bound `O(R/N+1)` per class costs `≪_S R^{1−(1−α)/10+o(1)}+R^{4α+o(1)}` by dyadic summation. The polynomial exceptions in §4 also cost `o(H)` since `8α<1`. This proves the claimed supply. The extra assertion about actual solutions follows by deleting `O(π(2R)/log² R)=o(H)` exceptional primes using `../z79/LOWER_TAIL.md` Cor. D₂ (ordered (★) lower bound, rel. BV). All these solutions avoid every reachable vertex by definition. ∎

**Why competing parents matter (PROVED, rel. the Selberg upper sieve and Mertens).** Without rule 3 even a very sparse catalog can make the simultaneous trap count `o(H)`. For every odd n≥3 put `h=n^{10}` and include the two labels with multiplicities `3nh` and `(4n−1)h`. They are odd; the catalog has counting function `O(T^{1/11})`. The two-step path `p → pnh ← pn` works as soon as `nh≤p⁴`. For `r=4n−1` prime, `r≡3 mod 8`, the condition `p≡−n mod r` gives `p=4n v−n−v` with `v=(p+n)/r`, hence an exit at pn. A trapped prime already has X fully split: a prime factor 2 mod 3 of X gives a split of `3/(pX)` by the two-term criterion. So for any fixed T, once R is large enough, sieve for this split-only condition and primality of p as above, but also omit `−n mod r` at each prime `11<r≤T, r≡3 mod 8`. This is one **additional** omitted class there (`n=3` would require r=11). The Selberg upper bound is at most `O(H)∏_{11<r≤T, r≡3 (8)}(1−1/r)` with absolute implied constant: for fixed T one may split into the finitely many allowed classes of the product modulus and use the exact sieve product outside it, cancelling the ordinary missing factors at primes of the modulus. The product tends to zero by Mertens. This proves the little-oh, not a universal exit. The competition pays for access to new small denominators through arbitrarily large common multiples; the remaining congruence is still tied to n.

## 6. Falsifiers and replay

|Screen|Answer|
|---|---|
|F1 odd squares|The opposite-sign start and stop have no Jacobi analogue with negative sign there. The fan supply uses prime inputs; (5) kills small static exits at square classes. No claim about scaled solutions at composites.|
|F2 `8/11,8/17,8/131,8/241`, large R₈ zeros|The sign-to-slot lemma yields a **4** and not an 8. Fan denominators use `4N−1`, and the starting residual is `3/(pX)`. Both scripts include 1590284203561 and 6955940568721 at numerator **4** only.|
|F3 `4545` and Z₇|No composite conclusion. Prime normalization, the two types and prime sieve are not transferred to these inputs.|
|F4 restricted zeros and hard primes|Both scripts include every prime in `data/z84/egypt_descent/hard_primes_18.txt` (all fourteen (★) zeros of `data/z58/screens`), the larger hard controls through 3189177846574333650961, 193, 66529 and the 14 z84 barren canonical cases. 17401609 is composite; no claim there. No fixed-line universality.|

**Scope.** The pointwise computations keep p fixed; the lower sieve produces *method failures* at many primes only. No average is used to infer ES at an individual prime. Neither sign, subgroup generation nor an abundance of large reachable states supplies the class in (4). The peak argument is independent of congruence traps; the later sparse-list argument does require the stated selection rules. The two searches are separate, not free to intermix their moves. A useful next test would allow unequal groups of repeated terms, where the parent for a fixed label need no longer be unique; any proposed descent must handle the two-step common-multiple construction without calling connectivity itself an exit.

**Replay (CERTIFIED finite computations, one lane engine per rule; Opus replayed all files, independently checked all 46 fan outcomes and three §1 trap counts, rank and square searches on 12 primes and 307 output identities; see review §§4–5).** From repo root:

```
ulimit -v 2500000
for s in retained fan; do
  case $s in retained) script=z86_escape;; fan) script=z86_escape_fan;; esac
  timeout 115 uv run --offline --no-project --with sympy python -B scripts/$script.py > /tmp/escape-$s.txt || exit 1
  diff -u data/z86/escape/$s.txt /tmp/escape-$s.txt || exit 1
done
```

Python integers, `scripts/z85_descent.py` recursive full Lucas prime certificates with factor proposals from SymPy, direct `Fraction` verification of hits. The retained search enumerates all divisors of p+y and queues unseen legal states until a hit or exhaustion. The dyadic search tests both orientations for every possible exponent up to the p⁷ level bound, and for positive reduced residual A/B tests `d|B², d≤B, A|B+d`; its partner `B²/d` works automatically by invertibility. Only denominators above the general height bound are skipped. The discovery exponent in `fan.txt` is a BFS diagnostic, not a truncation hypothesis.

## 7. R2 — descending ceiling memory at a fixed prime

This round is independent of the sieve and fans. A failure at y carries the **factorization** of its defect and a strict bound on the next rank. Start at the least nonresidue q, with no restriction on the first rank. At an orientation `(y,a)` of §1, `p+y=ab`, `χ(ay)=−1`, put

    t=⌊b/y⌋+1,  f=t y−b,  p=t a y−af−y,  1≤f≤y.

At f=1 exit by §1. Otherwise, when `t≥2`, try every `d|f` with `χ(d)=1` and go to `z=a d<p`. At z we can use **only orientations with new t strictly smaller**. In the full version allow also a terminal check at every reached y equal to 3 mod 4: try all two-term completions with first denominator `(p+y)/4`, `p(y+1)/4`, or `p(py+1)/4`. These are respectively the ordinary, static and dual faces, with no factor-budget shortcut. The terminal checks do not add states. Every path has a well-founded rank, including if d=1 is used. It is not asserted that every path wins.

**A forced sign-sensitive contraction (PROVED, elementary).** For `z=af<p`, any `r|y` with `χ(r)=χ(f)` gives a legal opposite-sign orientation `(af,y/r)`, since `p+af=y(at−1)`. Its rank is

    t′=⌊r(at−1)/(a f)⌋+1 ≤ ⌈r t/f⌉.

So for `f≥2r, t≥2` the rank at most halves, rounded up. This is a separate **repair** if χ(f)=−1, not part of the positive-d rule. With χ(f)=+1 and r=1 we get exactly `t′=⌈t/f⌉`; if also `f|t` then `p=(t/f)(af)y−af−y` already wins. The guard `af<p` must still be checked in general: `p−af=a(b−f)−y` need not be positive.

**Forced prefix.** For `p>q⁵` the deterministic full-payment path starting at `(q,1)`, taking r=1 whenever possible and otherwise the least negative divisor of y, either reaches a word exit or makes three rank contractions with endpoint rank `>p/q⁵`. This size condition holds for all sufficiently large p by the classical Burgess–Vinogradov least-nonresidue bound `q≪_ε p^{1/(4√e)+ε}`. Indeed, until a defect 1 occurs, the first two defects are `R=−p mod q<q` and `F=−((p+R)/q) mod R<R`, both positive-character (F=R would imply R divides p). The first three orientations are `(q,1),(R,q),(qF,R)`. At the third, `b=q t₂−1`, where t₂ is the second rank, so its defect `g<qF` is `1 mod q`. If g has negative character, then `g≥2q+1`: q+1 is composite with all prime factors below q. Thus the repair r=q divides the current y and still at most halves the rank. The fourth orientation is `(Rg,qF/r)`, with `r=1` or q. At each of the four rows `ay<q⁵`, whence `t>p/(ay)>1`, with the claimed endpoint **lower** bound, not a guarantee of reaching rank one. This uses no cancellation estimate for any factorization.

**Self-attack.** The next step can lose every possible sign on full payment. At `13784401`, the first three defects are 6,5,14. The fourth orientation is `y=84,a=65,t=2525,f=31`. But `p+af=2⁴·3³·7·47·97`, all five primes positive-character. This rules out even arbitrary refactorization at the prescribed next state 2015. And at 229849 the deterministic repair gets to rank 1 with defect 2250, not 1. Thus decreasing rank alone is not a proof.

**Different failures from proper divisors (CERTIFIED, replay below).** Unlike that repair, the positive-d rule exits on all 50 controls *even with only word stops*. The three joint misses in §1 give these chains; each arrow uses the indicated divisor d of the current f. The ranks include the final word.

|p|successive y|successive `(d,f)`|ranks|
|---|---|---|---|
|229849|23,16|(2,16)|1250,2|
|3354649|17,12,119,16|(12,12),(7,7),(8,40)|197334,16445,14096,9116|
|4681609|23,9|(9,18)|203550,111|

For instance at 3354649 the last step has `a=2, f=40`; using 8 instead yields 16, where `a=23` exits. With full faces the first and third cases already exit at 23 and the middle case can use `17→3` via `d=3|12` and the dual face. Even *excluding* d=1, with full faces all 50 exit. Keeping only d=f misses 2521,14281,101641 despite those faces. At 2521 one actual escape is `11→108→55`, using `d=5|85` at the second step. Here divisors of the failure are not cosmetic.

## 8. R2 — a square lift instead of a subfactor

**PROVED, elementary.** From any negative y with `10y<p`, set

    u=⌊√(p/y+2)⌋+1,    z=u²y−p.

This is the positive lift of the `(y,1)` defect `−p mod y` obtained by rounding the multiplier **up to a square**. Then `2y<z≤3y+2√(y(p+2y))<p` (at `y/p=1/10`, the upper ratio is `<1`). It preserves negative sign, and the rank `⌊p/y⌋+2` at a=1 decreases strictly. Thus the lift cannot cycle and gives a new non-polynomial seed with a completely factored multiplier in `p+z=y u²`. It is not a branch visiting arbitrary parents.

**Stress test (CERTIFIED).** On 322030801, the three §1 traps, both near-square flanks `40013²±840`, and `13784401,27720001,2521,21841`, no new z along this square path has a word exit with positive-character `a|u²` or any of the three face stops. Instead switch to the factor-of-defect rule at the **first** z, keeping the previous rank bound. This escapes eight of ten, including `13784401` where the repair lost all signs: `13→7299` uses u=1030, then `a=1,d=5|3410` reaches 5 and the word with a=2714. But at 2521 and 3354649 the resulting searches exhaust after 9 and 27 queue removals, respectively. It is unsafe to replace the least-nonresidue start by the new seed.

> **Erratum (z87):** The following conjecture is false at `p=152217035788476481`, even allowing d=1 and all three face stops. CERTIFIED by a ranked search and a separate eight-state invariant (`notes/z87/SIBLINGS.md` §1, `scripts/z87_siblings_cert.py`). ES holds at p. The three-step lemma and the 50 control results stand.

**Gap and next attack (CONJECTURE).** From q at least one path using just `d>1` and full faces wins at every Mordell-class prime. The bound always drops, but neither a face exit at rank one nor the existence of a winning choice among siblings follows. The factorization in the fourth-row obstruction suggests studying *simultaneous* sign loss at all proper divisor siblings and earlier pivots, not strengthening the full-payment lemma at a single bad row. No general contraction-to-success theorem is claimed. F1–F4 of §6 apply: all 46 old controls plus both near-square primes and `13784401,27720001`, not composite transfers. The Legendre sign and four-specific slot are essential. Full stops still enforce the moving divisor classes at the original p.

**Replay.** Same engine coverage as §6. `whole` means d=f only, `proper` d>1 including f, `all` every positive-character divisor, `words` the latter without face stops. The largest previously enqueued rank bound dominates smaller ones at a fixed y; no depth or time cutoff inside the enumeration. `repair` tests the prescribed orientations only. `square` reports the successive `(u,z)` pairs and the subsequent search from the first z.

```
ulimit -v 2500000
timeout 115 uv run --offline --no-project --with sympy python -B scripts/z86_escape_rank.py > /tmp/esc-rank.txt
diff -u data/z86/escape/rank.txt /tmp/esc-rank.txt
```
