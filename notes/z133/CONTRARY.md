# CONTRARY — a long simultaneous miss on a prime that mimics a square

## §0

Result (§§1–4): At `ℓ≡3 mod 8`, `ℓ≥11` prime, the representative `2` or `1/2` gives **minimum** joint direct/inverse determinant `(ℓ−3)/4` on an arbitrarily long ordinary prefix. Outside `O(X^.05)` primes `X<ℓ≤2X`, **every** positive rational of height at most `ℓ^(1/10⁹)` nonsquare modulo ℓ avoids all seven Elsholtz–Tao families on the one-prime line through box modulus `X^602` unconditionally, and at **all depths relative to integer abc**. For one fixed rational the exception count is `exp(O(√log X))`, with constant depending on the rational. Thus for non-exceptional `ℓ≡3 mod 8` the determinant obstruction and all-seven miss hold together unconditionally for `T≥2ℓ` with the ℓ-part of `lcm(1,…,T)` at most `X^602` (in particular `T<ℓ^601` for large X), and for arbitrary `T≥2ℓ` relative to abc.

Result (§§5–7, **different profiles**): For almost all large least nonresidues ℓ (among primes), and any bound T chosen after ℓ, there are soluble primes p with every negative trial `q≤T` having `D(q)≫ℓ/log⁴ℓ`. **The same bound for every negative divisor q of every `ap+b` with `ab≤T`, even the remote divisors, is CONDITIONAL on qualitative Dickson for affine forms.** Unconditionally on the §7 sieve set any low-D exception on those shifts needs a prime `>p^(1/(10000K))` on each side (`K=∑_{a≤T}⌊T/a⌋`); the static face misses, and on either other face at least two of `u,v,w` in §6 need such a prime other than p. Both §7 constructions avoid all seven ET periods through T; under Dickson all three whole denominator faces through T miss.

Label: PROVED (rel. the cited standard inputs) for §1’s determinant lemma and ordinary determinant realization (CRT, quadratic reciprocity, Dirichlet, fixed-progression PNT and Linnik), §§2–3 including the all-depth P exclusion for `{1,2}` (box reduction and quadratic ideal counts as indicated), and §4’s finite-ceiling version including §1’s corresponding period misses. PROVED for §4’s all-depth sterility and hence §1’s arbitrary-T simultaneous period misses relative to [z99 ENDPOINT](../z99/ENDPOINT.md) §§1–3, hence ordinary integer abc at one fixed exponent (external Lean check reported there, unrefereed; transfer not formalized). §§5–7 PROVED relative to quadratic reciprocity, PNT, divisor bounds, CRT, Dirichlet, [Z66_UCOVER](../../Z66_UCOVER.md) Theorem T including the ET sextuple bounds, ET Prop. 1.9 as in [z126 WILD](../z126/WILD.md) §8, and for §7's unconditional power support additionally the sieve of [z132 FORCE](../z132/FORCE.md) §4.2 (Bonferroni, Mertens, PNT, Bombieri–Vinogradov); §7's full exclusions additionally CONDITIONAL on qualitative Dickson for affine forms as specified. §§5–7 do not use abc. No priority claim or effective onset.

Scope: A counterexample to a method at **soluble** primes, not a prime failure. The rational-point assertion is about designated points, not positive measure on the line nor an entire finite-depth cylinder. It does not settle ℓ=17. For the target primes `19,29,37,53,61,67`, sterility of the point 2 or its inverse reduces unconditionally to Q alone, not settled either (§4). The §1 ordinary search is a prefix. §7 extends it in a different construction to all divisors at any prescribed finite set of shifts under Dickson. This is not a global lower bound on D at the ordinary prime. None of the exponents in §7 is uniform for a growing T relative to p. No proof of ES, even for large primes.

Review: Independent cross-lab Opus 5.5, both ACCEPT-WITH-FIXES. [A](../../data/z133/xreview/REVIEW_CONTRARY_OPUS.md) `b9d6a0e18` on `4a892d72c` checked §§1–4 line by line, including the §4 interface to ENDPOINT; replayed the minimum at eight primes through `q=20000`, 628 P and 295 Q walk checks, Q enumeration through `F=20000` plus targeted prime powers (§4; `19^7` timeout excluded). [B](../../data/z133/xreview/REVIEW_CONTRARY_OPUSB.md) `d25cf7208` on `21abb7798` checked §§5–7, revised §0, §1 determinant and §4’s 43 example; replayed the minimum at six primes for `j=1,3`, `q<200000`, 13,306 contacts (5), tests (6)–(7) at 101, and the corrected §7 plant at three R. Neither audit re-proved inherited ET/box reductions, ENDPOINT or FORCE internals, checked external Lean claims, or tested asymptotic onsets. Fixes below, including §7’s corrected C, not separately re-audited.

Triage: BARRIER-SCOPED (merge with [z126 WILD](../z126/WILD.md) §§6–9 / [z132 FORCE](../z132/FORCE.md) §4; §2’s P reduction concerns [STATUS](../../STATUS.md) §2.5)

STATUS delta: none

|Screen|Here|
|---|---|
|F1 odd squares|The attack starts from a negative Legendre sign at ℓ. No negative Jacobi sign on units at an odd square, no restriction on scaled solutions.|
|F2 numerator eight|The paid boxes have multiplier `4d`; §1's denominator identity is for four only. No extra even factor or prediction at 8/131 or 8/241.|
|F3 composite zeros|The sign supply and prime transfer are at primes, not at 4545. The composite auxiliary powers in the P and Q equations do not serve as ordinary inputs.|
|F4 restricted primes|No universal assertion on ★, López or the one-field line, in particular none at 409,2521,3361. The constructed primes have an independently planted ★.|

## 1. Starting with both failures

At a hypothetical exceptional prime p in the six Mordell classes, simultaneously for every `k≡3 mod 4`, neither `X=(p+k)/4` nor `Y=(pk+1)/4` has positive `a,b` with `ab` dividing that integer and `k|a+b`. Indeed write the integer as `dab`, `a+b=kc`. The denominators are `(X,pdac,pdbc)` or `(dac,dbc,pY)` respectively. This is the standard ET test; compare [z80 ES_JUGULAR](../z80/ES_JUGULAR.md) §11. In particular at any `u<p` with `(u/p)=−1` we can try **both** least positive residues

    r=[−p]_{4u},   s=[−1/p]_{4u},   4uS=p+r,   4uR=ps+1,
    A=(rs−1)/(4u)=sS−R.

For this initial identity r can exceed p; the direct expression at r has `X=uS` and the inverse level s has `Y=uR`. There is a common obstruction already for the same two positive denominators:

    4/p = 1/(uS) + 1/(puR) + A/(uSR).

It would suffice to pay `A|uS²` (equivalently `A|uSR`, since `R≡sS mod A`, `(s,A)=1`). At a direct `r<p` with this divisibility the corresponding Type I lift has debt one: `uA|X²` and `r|1+4uA`; write `uA=Gv²` with G squarefree so `Gv|X`, the required credit. There is no assumption of a minimizing lift here. These are [z122 WILD2](../z122/WILD2.md) §6's identities; in particular `A≤3` always pays there. More generally, [MIRROR](../z111/MIRROR.md) §18 tests every negative `1<q<p` at

    r=[−p]_q,   s=[−1/p]_q,   D(q)=(rs−1)/q.

Here 0 or 1 pays by [DEDEKIND_ES](../../DEDEKIND_ES.md) §4 (if `D=1` then `p=(sr−1)(p+r)/q−r` is a negative word). At the least nonresidue ℓ one has `D(ℓ)<ℓ`. Could the **simultaneous** failure of the ET tests force a much smaller determinant or a short-period hit? The following square-mimicking control forces a linear cost even with both inverse orientations available. It does not assume an ES counterexample.

**Determinant lemma.** Let `ℓ≡3 mod 8` be prime, `ℓ≥11`. Take the profinite unit π equal to **1/2** in `ℤ_ℓ` and 1 away from ℓ. A negative trial at π means `q=ℓ^j h`, j odd positive, `(h,ℓ)=1`. Among **all** such trials the unique minimum is

    q=2ℓ,   (r,s)=((ℓ−1)/2,ℓ−2),   D=(ℓ−3)/4.                     (1)

Indeed write `Z=ℓ^j`, `r+1=ha`, `s+1=hb`. Then `r≥(Z−1)/2`, `s≥Z−2`, and `2a+b` is a positive multiple of Z since `Z|2r+s+3`. Therefore

    D ≥ (rs−1)/(2r+s+3) ≥ (Z−3)/4,

by strict increase in each variable. Equality requires the two least residues at Z and `2a+b=Z`, hence `h=2`; these residues are both odd at ℓ and give equality. Inversion of π merely exchanges the two residues. Thus the same lower bound applies also to the restricted search `q=4u` (not the same attaining trial).

**Ordinary realization.** Given any `T≥2ℓ`, take p congruent to π modulo `lcm(1,…,T)` (increase T to 840 if necessary). Impose also `p≡−1 mod f` for a prime `f≡3 mod 4`, `T<f≤2T`, possible for all sufficiently large T. All primes in this reduced progression are `1 mod 840`, exceed T and have least nonresidue ℓ by reciprocity and the supplements. Through T their negative trials are exactly the ones above, with their actual residues. And with `B=(p+1)/f`, `C=(f+1)/4`, one has the independent ★ hit `p=4BC−1−B`, giving denominators `BC,pBC,pC`. Dirichlet gives infinitely many such primes, and Linnik and Chebyshev give one with `log p≪T`. If π lies on no ET class, **no** ET period at most T can hit p, by agreement at its modulus (period convention of [z78 WILD_ES](../z78/WILD_ES.md) §6). This retains every orientation, not just one of the two divisor tests. At non-exceptional ℓ, §4 supplies this avoidance for arbitrary T relative to integer abc. Unconditionally the same conclusion holds when the ℓ-part of `lcm(1,…,T)` is at most `X^602`, since the box modulus divides the ℓ-part of the period ([Z66_UCOVER](../../Z66_UCOVER.md) §2: in (A), depth `(2k₁+k₂+1)/2≤k₁+k₂`; (E/D) and (F) require no larger depth). A solution with large period at a small k is not excluded by this argument.

[Z126 WILD](../z126/WILD.md) §§1,6–7 already makes `2ℓ` the unique prefix minimizer with simultaneous all-seven misses for arbitrary T **unconditionally**, at value 2. Here the increment is the linear value `(ℓ−3)/4` at a prescribed rational endpoint, with the abc qualification for arbitrary T.

## 2. A rational centre in the P boxes

Here ℓ is any odd prime, `P,Q` are the two **boxes**, not primes. Fix positive coprime weights `α,β`, `α≠β`, `u=αβ`, `ℓ∤u`. Use the one-prime line of [STERILE_EXPLICIT](../../STERILE_EXPLICIT.md) §3.1 / [z77 R17_F3](../z77/R17_F3.md) §2, in the notation of [z99 ENDPOINT](../z99/ENDPOINT.md) §1. At the point with `ℓ`-component `α/β` a nonsquare modulo ℓ and all other components 1, any of the seven families hitting requires, allowing either order of the weights, positive integers `a,b,c,d,e`, `ℓ∤abcde`, `m=4d`, `a+b=ce`, and one of

    P:   mab=ℓ B²+e,      βa+αb=ℓ B H,       B=ℓ^(L−1),  L≥1,
    Q:   mab=F e+1,       βa+αb=F H,         F=ℓ^k,      k≥1,

with H positive integral. These are necessary tests only; we need not impose all primitive conditions. They are unchanged as a menu under inversion.

**P exclusion.** If `ℓ≥max(8,u⁴)`, every P hit requires

    ℓ ≤ 6 |β−α|⁴ u^(4L−1).                                            (2)

For `{α,β}={1,2}` there is **no** P hit at any prime `ℓ≥11`, regardless of depth.

Use [z99 DESCENT](../z99/DESCENT.md) §§1–3's reflections with general weights. Put `Δ=β−α` and `Λ=Δ²+ℓ m H²`. Then `e|Λ`: reduce `m(ℓBH)²` modulo e using `b≡−a` and `ma²≡−ℓB²`. At the start set `x=βa`, `R=B`. Throughout maintain positive rational x,R satisfying

    m x² + ℓu R² + u e = ℓ m H xR.                                  (3)

Maintain also `ℓβHR−Δ x ≡ 0 mod e` in the following **scaled** sense: multiply the left side by `σ=u^i` where i is the number of Y moves so far; the result is an integer multiple of e. Initially the expression is `u(a+b)`. At each step **swap** α and β after using the old weights to make the indicated move:

* X: if `2x>ℓHR` replace x by `ℓHR−x`.
* Y: if `2uR>mHx` replace R by `mHx/u−R`.

Positivity and (3) follow by reflection in the respective roots. Both tests cannot hold, and after a move the same test cannot immediately hold again. The unscaled marker `C=ℓβHR−Δ x` is preserved by X and transforms to `(α Λ x−α² C)/u` under Y by substitution. Thus `σx,σR,σC` stay integral and `e|σC` (no cancelling u against e).

After any Y immediately followed by X, the old and new R satisfy `R_old=(mH/u)x_old−R_new>(ℓ m H²/(2u)−1)R_new≥(ℓ/u)R_new` for `ℓ≥u⁴`. After i such pairs `u^(−i)≤R_new≤B(u/ℓ)^i`. Hence `i≤2(L−1)`. Initial X and final Y, if present, add at most one Y. In particular the walk must stop with `σ≤u^(2L−1)`.

At a stop, `x/(ℓHR)` and `uR/(mHx)` are each at most `1/2`, with product `u/(ℓmH²)≤1/8`. Their sum is at most `3/4` by multiplying the two nonnegative differences from `1/2`. Thus `ue≥ℓmHxR/4`. On the other hand

    Δ² C + Δ x Λ = ℓH (Δ mH x + Δ² β R).

The right parenthesis is nonzero: for negative Δ use `|Δ|β<u` and `mHx≥2uR`; for positive Δ this is immediate. Its absolute value is at most `(1+|Δ|/2)|Δ|mH x` since `β≤u`. After multiplying the identity by σ the left side is divisible by e. As `gcd(e,ℓH)≤Δ²` by `ℓ∤e`, `e|Λ`, we get

    e ≤ |Δ|³(1+|Δ|/2) σ mH x.

Thus `ℓ≤6u|Δ|⁴ σ²` by `σR≥1`, giving (2). With `{1,2}` the termination proof is unchanged (the pairwise decrease holds already at `ℓ≥11`), but σ may be held at **one** in the marker argument: all moves are integral because `u|m`, and e is odd so division by two preserves the marker. Here `|Δ|=1`, giving `ℓ≤6u=12` directly. In fact the sum estimate above is `≤1/2+1/ℓ` since the product is at most `1/(2ℓ)`, so `ue≥(ℓ−2)mHxR/2` and `ℓ≤8`.

## 3. Sparse moduli in the Q boxes

Let the weights be at most `W≥2`. For Q, set `h=cH`, `V=4dh−α−β`. As in [z80 R17_WALK](../z80/R17_WALK.md),

    βa²+αb²+h=Vab,    h(4dab−1)=(βa+αb)(a+b).                        (4)

We bound **both** d and h, and then count F rather than enumerate them at one modulus. The prime power requirement on F is unnecessary in this section.

At `F≤N`, one has `max(a,b)≤2N²` for `N≥2`: orient `a≤b`, then `mac−F=(ma²+1)/e=(Fa+c)/b≤F+2`, so `ma≤2F+2` and `b=(Fe+1)/(ma)≤Fa+(F+1)/(ma)`. Fix an integer `n≥1`. Unless `dh≤2W`, `V≥2dh` and `V≥4√u`. Apply the two rational reflections, replacing either a by `Vb/β−a` or b by `Va/α−b` when the replacement is strictly smaller. Positivity follows by (4); the first i steps introduce denominators dividing `u^i`. In the weighted coordinates `√β a, √α b` each move acts on the larger coordinate (it exceeds `V/(2√u)` times the other) and the moves alternate.

* If stopped by step n, the same sum-of-two-ratios argument as in §2 gives `h≥Vab/4`, so `ab≤2/d`, `d≤2u^(2n)` and both current unweighted rational coordinates a,b are `≤2u^n`. The positive **gap** `4dab−1` is at least `u^(−2n)`. By the second equation of (4), `h≤16W u^(4n)`, giving `dh≤32W u^(6n)`. This last use of the gap controls h as well as d.
* Otherwise, in each of the first n moves the new larger weighted coordinate was the previous smaller one, since another move occurs. Thus `(V/(2√u))^n≤2√W N² u^n`, by the denominator bound. It follows that `dh≤u^(3/2)(2√W N²)^(1/n)`.

For fixed weights, `n=⌈√log(2N)⌉` gives `dh≤exp(O_{α,β}(√log(2N)))`. For later uniformity take `W≤(2X)^(1/10⁹)`, `N=X^602`, `n=100000`: then `dh≤X^.013` for all large X. Indeed the stopped exponent is `≤(1+12n)/10⁹+o(1)` and the long-walk exponent `≤3/10⁹+(1204+1/10⁹)/n+o(1)`.

For each choice of `α,β,d,h`, count integral points of (4) via

    (2βa−Vb)² − (V²−4u)b² = −4βh.

The coefficient `V²−4u` must be positive since `Vab>βa²+αb²`. For a square coefficient use ordinary divisor pairs. Otherwise each solution gives an algebraic integer in the real quadratic maximal order of norm `−4βh`. At most `τ(4βh)` ideals occur by prime ideal factorization. The two conjugates have size polynomial in N and W for the choices above, and the nonzero integral norm bounds them below by reciprocal powers. Generators of one ideal differ by units, giving `O(log(2NW))` choices uniformly: a unit larger than one in the real embedding has size at least the golden ratio, by integral trace and norm `±1`; allow both signs. The point determines `F=(βa+αb)/H` up to choosing `H|h`. Thus:

* For fixed weights there are at most `exp(O_{α,β}(√log(2N)))` distinct Q-hit moduli `F≤N`.
* At the uniform parameters above, even pooling **all** such weights, the number is `≤X^.05` eventually: count `≤W² X^.026` choices of weights,d,h and use the divisor bound in the remaining factors.

## 4. Consequence for prescribed endpoints (relative to abc)

Take `X<ℓ≤2X`. Use integer abc as in [z99 ENDPOINT](../z99/ENDPOINT.md) (1), with `δ=1/100000` and any fixed constant K there. Its (2) gives `ℓ^L` or `ℓ^k ≤(10000ℓuK)^600≤X^602` for all large X uniformly through `W=(2X)^(1/10⁹)`. In particular `L≤602`. The stopping proof in §2 gives no P hit since the upper bound there is at most `6 W^(4+8L)=o(X)`. For Q each exceptional ℓ requires one of the sparse F counted in §3, and each F is a power of at most one prime. Thus for all but `O(X^.05)` primes in this dyad, **every** positive rational of height at most `ℓ^(1/10⁹)` that is nonsquare modulo ℓ gives a sterile point. For one fixed rational, the exceptional prime count is only `exp(O_{α,β}(√log X))`. Without abc the latter two estimates hold as exclusions through the indicated finite ceiling `X^602` only. In particular for the point `1/2` at `ℓ≡3 mod 8` we obtain the simultaneous ordinary obstruction of §1 at all but the stated exceptional primes. Asymptotic only; no tested small ℓ falls under this onset.

Small exceptions really matter. The following Q data `(ℓ;a,b,c,d,e)` all have `4abd=ℓe+1`, `a+b=ce`, `ℓ∤abcde` and `ℓ|2a+b` or `ℓ|a+2b`, hence are actual level-one catches of 2 and its inverse by [Z66_UCOVER](../../Z66_UCOVER.md) §2 (F), allowing the swap:

    (11;4,9,1,1,13), (43;4,35,3,1,13), (59;9,41,2,1,25),
    (139;25,57,2,1,41), (211;59,498,1,1,557).

Thus (1) and the absence of all P hits do **not** give all-seven misses on arbitrarily long prefixes at these primes. No explicit ℓ is proved non-exceptional at all depths here. Among the open primes of [STATUS](../../STATUS.md) §2.5, 2 is nonsquare at `19,29,37,43,53,59,61,67`. After the catches at 43 and 59, §2 leaves **Q alone** to decide this point at `19,29,37,53,61,67`. EVIDENCE only: review A found no Q hit in either orientation at `k=1,3` for those six and also `k=5` at 19 and 29.

This controls prescribed rational square-mimicking data rather than proving a solution at one p. A genuine contradiction from simultaneous failure must still distinguish the prefix from the full arithmetic, including at near-squares. No transfer from large counts averaged over p or ℓ to a particular exceptional prime is used.

## 5. Both ends of a rational shift at one p

Start over with the same determinant D on **any** integer `q>1` negative at p; allow even `q>p`. All arithmetic in this paragraph holds at the prescribed prime. For positive `a,b` with `q|ap+b` we have

    ar ≡ b mod q,     bs ≡ a mod q.

If `q>max(a,b)` either `ar=b`, `bs=a`, or `ab(1+Dq)>q²`. Thus a trial at price `ab≤T` with `D≤H` and `q>2T(H+1)` comes from **one of just two** contacts:

    r≤T,  q m=p+r,                 m+pD≡0 mod r;                     (5a)
    s≤T,  q m=ps+1,                m+D≡0 mod s.                      (5b)

Here the complement `(ap+b)/q` is respectively `am` or `bm`. The congruences follow from `qD=rs−1`. This reduction is exact; it keeps the actual factors and orientations. For example, as soon as `(1+Dq)³<q⁴` the least price `ab` at q is `min(r,s)`: these two prices are available and anything smaller is ruled out by the same strict inequality `ab(1+Dq)>q²`. Compare [z127 WILD](../z127/WILD.md) §§1,3's activation by a negative divisor at either orientation and the large second determinant-two trial. Controlling the small trials alone does **not** control the large ones.

The next construction makes both (5) expensive when m is bounded, at the same time as all bounded q. This is a separate choice of the one-prime digit from §1; there is no assertion at a prescribed ℓ or at a prescribed p. Write

    Z₀<ℓ≤2Z₀,   ℓ prime,   H=⌊Z₀/(log Z₀)^4⌋,

with Z₀ sufficiently large, and take a one-prime profile π with component `g∈ℤ_ℓ^×` nonsquare mod ℓ, 1 elsewhere. We require g irrational over ℚ, just to keep every affine valuation finite. Write `ε(n)=(−1)^v_ℓ(n)` for the eventual sign of a fixed n at primes tending to π (realized by agreement on 8 and all odd primes dividing n, by reciprocity).

**Profile lemma.** For all but `o(Z₀/log Z₀)` choices of ℓ one can take π sterile for the seven ET families, with all three exclusions below, at once. All letters in the tests other than g and π are ordinary positive integers except `0≤D≤H`. Brackets of profinite units mean least positive residues.

* No `q>1` with `ε(q)=−1` has `D(q)≤H`, using π in both residues.
* No `r,m` have `m | π+r`, `r | m+πD`, `ε(rm)=−1`.
* No `s,m` have `m | πs+1`, `s | m+D`, `ε(m)=−1`.

The signs in the last two tests are necessary at (5): `(p+r)/m` has sign `χ(rm)` and `(ps+1)/m` has sign `χ(m)` for `χ=(·/p)`. A divisibility against π always means a congruence, not an integer factorization of π. In fact for a proportion `1−o(1)` of the auxiliary primes, the exclusions hold for normalized relative Haar measure `1−o(1)` among their nonsquare components. In §7 we only need existence.

### 5.1. Counting the first digits for all three tests

Discard `g≡−1 mod ℓ`. This excludes `D=0`: in the first test `r=s=1` implies `q|π+1`; in the last two tests coprimality from the first condition forces `r=1` or `s=1`, respectively, and the negative m would divide `π+1`. In each remaining test write `Z=ℓ^j` where j is odd positive as determined below.

**Small-label test.** Here `q=Z t`, `ℓ∤t`. As in [z126 WILD](../z126/WILD.md) §6 write `r+1=ta`, `s+1=tb`. Then

    t a b − a − b = D Z,       g≡−r mod Z.

Positivity and `ta,tb≥2` give `tab≤6DZ` since the sum of their reciprocals, strictly less than 1, is at most `5/6`. At `j=1`, pooled over all `ℓ∈(Z₀,2Z₀]`, there are only `O(Z₀H log² Z₀)` triples by harmonic summation. The positive integer `tab−a−b≤2Z₀H<Z₀²` determines at most one such prime, hence each triple costs at most one first digit in the pool.

**Remote, ℓ in m.** In the second test `(r,m)=1`, so ℓ occurs in precisely one of the two, to an odd exponent. In the third test `(s,m)=1` and ℓ occurs in m. In either case here write `m=Z b`, `ℓ∤b`, and write t for r or s. We have `b|t+1`, `t|m+D`. Thus for positive n,k,c,

    t+1=bn,    kt=Z b+D,    c=kn−Z,    bc=D+k.                       (6)

The digit g is prescribed modulo Z: `−t` or `−1/t`, respectively. We have `k≤3Z` as `b≤t+1` and `D<Z`, hence `kn≤5Z`. For `j=1` count k,n with `kn≤10Z₀`, then `D≤H` and positive `c|D+k`; b,t,Z are fixed. The cost is `O(Z₀H log² Z₀)`. Indeed it is at most a constant times

    Z₀ ∑_{k≤10Z₀} (1/k) ∑_{D≤H} τ(D+k).

On each dyadic k interval of scale K the double sum **without** `1/k` is `O(KH log Z₀)` by fixing the shorter variable, then summing the divisor function up to `O(max(K,H))`.

**Remote, ℓ in r.** Only (5a) is relevant. Write `r=Z b`, `ℓ∤b`. Now `m|r+1`, `b|D+m`, `g≡−m/D mod Z` (`D<ℓ`). Introduce positive integers

    mn=Z b+1,   kb=D+m,    c=kn−Z,    cb=Dn+1,    cm=DZ+k.            (7)

At `c≤Z` count k,n with `kn≤2Z`, then D and `c|Dn+1`. All other parameters including Z are fixed. For `j=1` the analogous sum with n weighted by `1/n` and inner divisor function `τ(Dn+1)` still costs `O(Z₀H log² Z₀)`. In a dyad `n∼N`, the unweighted double sum costs `O(NH log Z₀)`: fix the shorter-scale variable and count divisors through `O(√(NH))` by the hyperbola bound. Each divisor imposes at most one residue class on the larger variable, so the rounding costs at most `O(min(N,H)√(NH))=O(NH)`.

If `c>Z`, then `m<D+k/Z≤D+(D+m)/Z`, so `m≤2D`. At level one fix `D,m` and `b|D+m`. Since `Z b≡−1 mod m`, Z lies in one residue modulo m, costing `O(Z₀/m+1)=O(Z₀/m)` choices since `m≤2H<Z₀`. The sum is `O(Z₀H log² Z₀)` by `∑_{D≤H}τ(D+m)≪H log Z₀` for these m. This last case cannot be dropped just because r is a direct shift: it is r, not m, that carries the sign here.

### 5.2. The remaining digits

The total first-digit bound `O(Z₀H log² Z₀)=o(Z₀²/log Z₀)` gives the required density statement there by PNT and Markov. The margin is just one logarithm: `Z₀H log² Z₀ ≍ Z₀²/log² Z₀`, including the rounding allowance (the cruder `Z₀√(Z₀H)` also has this order). For `j≥3` work at each ℓ; the cost of a digit modulo Z among the nonsquare components is at most `2/φ(Z)`. At fixed D the small-label test has `O_η((DZ)^(1/3+η))` possibilities for each `η>0`. Fix the smallest of t,a,b: fixed t leaves `(ta−1)(tb−1)=tDZ+1`; fixed a leaves `b(ta−1)=DZ+a`; fixed b similarly.

The two remote tests together have `O_η(Z^(.5+η))` possibilities for fixed D. In (6) choose the smaller of k,n. At fixed k use `c|D+k`; at fixed n use `bn−1|Z+Dn` by multiplying `kt=Zb+D` by n. In (7) for `c≤Z` fix the smaller of k,n again and use `c|DZ+k` or `c|Dn+1`. For `c>Z` use `m≤2D≤2Z^(1/3)` and `b|D+m`. All divisor estimates use polynomial-size dividends. Consequently, taking e.g. `η=.01`, the measure lost over all odd `j≥3` is `O(∑ H Z^(−.49))=o(1)`. Independently the seven families cost `o(1)` for each ℓ by [Z66_UCOVER](../../Z66_UCOVER.md) Theorem T, also after restricting to nonsquares. Irrational g loses no measure. This proves the profile lemma.

## 6. From a profile to an actual obstruction

Fix any ℓ and π supplied by §5. For **each** positive integer T, select a finite progression through π imposing all periods through T, `1 mod 840`, the signs through ℓ, and enough further digits as follows. In this section the letters `a,b` refer to the shifts `ap+b`, not the split of `X,Y` in §1.

Let `K=∑_{a≤T}⌊T/a⌋` and take a fixed large cutoff `B>max(2K+2,840,T,ℓ)`. The part of `ap+b` supported through B is required to be

    S_{a,b}=(a+b)_{ℓ′} ℓ^{v_ℓ(ag+b)},      ab≤T,                      (8)

where the subscript removes all factors of ℓ. This is possible by the choice of π: all primes of `a+b` are ≤B and every indicated valuation is finite. Let `S_*` be the largest of these finitely many numbers. In (8) the exponent and hence `S_*` are fixed **independently** of any further increase of B. Increase B to exceed `S_*`. Prescribe enough digits of π to fix the two residues and the sign for every `q≤max(T,S_*)`, both congruences and all signs for `1≤m≤S_*`, `1≤r,s≤T`, `D≤H` in the profile lemma, and the valuations in (8). All these tests use only primes through B. Take the progression modulus M supported on all primes through B with sufficiently high exponents. Every sufficiently large prime p in the progression has the stated least nonresidue and avoids the tested periods.

**Actual factor test.** For each `a,b` with `ab≤T`, let `q>1` be a negative divisor of `ap+b`. If **either** q or `(ap+b)/q` is supported through B, then `D(q)>H`.

Indeed a small-supported q divides `S_{a,b}` and §5's first test applies. With small-supported complement, `q≥p/S_*` is greater than `2T(H+1)` eventually; apply (5). In the direct case `m=(ap+b)/(aq)` is a divisor of `S_{a,b}`, so (5a) would contradict the second profile exclusion, and likewise in the inverse case using the factor b and the third exclusion. This includes all `q>p` arising in the tests, since such q have bounded complement. No products of factors from unrelated shifts were used. The arithmetic tests can be run also near squares; no near-square representation is required or guaranteed for the constructed p.

**All three reduced numerators.** We can simultaneously impose the following further restriction. If an ES solution contains any of

    X_k=(p+k)/4,      p Y_k=p(pk+1)/4,       p(k+1)/4,     k≤T, k≡3 mod 4,

then for the remaining sum `k/N` with `N=pX_k, Y_k, p(k+1)/4` respectively, write `N=uvw`, `k|u+v` by reducing the ratio of the two remaining denominators. **At least two of `u,v,w` must contain a prime above B other than p.** In particular the static case is impossible. To check the criterion, if the denominators are `g u,g v` with `(u,v)=1`, `k g u v=N(u+v)` and `(N,k)=1` imply `k|u+v`, `uv|N` by coprimality; conversely the denominators are `w u(u+v)/k,w v(u+v)/k`.

For the proof use the polynomial obstruction of [z126 WILD](../z126/WILD.md) §8. If at most one of the three factors contains such a prime, then remove the known p from its specified slot (once if present). The other factors, apart from the one chosen residual slot, divide the fixed small part given by (8) or the fixed static integer. Hence all three factors are in finite polynomial lists, including the remaining factor by exact quotient against constants after removing p. This gives a finite list of polynomial triples in p, valid as a candidate list also if B increases with the prescriptions of (8). Each nonidentity can work at only finitely many p. A polynomial identity with eventual positivity has integral values on a union of residue classes modulo a fixed common coefficient denominator. None of these classes can agree with π: otherwise one gets a primitive progression solvable by polynomials, whose large primes lie in finitely many ET classes by ET Prop. 1.9. Refine through π to avoid those classes and use Dirichlet, a contradiction. Increase B and refine through π to exclude every such triple. The lists have not grown, so this is not circular.

## 7. Two extensions beyond fixed small factors

Still for each **fixed** ℓ,π,T as above, choose `R>T` integral, then a fresh prime `f≡−1 mod 4R` larger than B and every `|aR−b|` in (8), and impose `p≡−R mod f`. This is a reduced class, disjoint in support from M. The shift forms are units there since `aR>b`. It plants a separate ★ solution `p=4RCV−R−V`, `C=(f+1)/(4R)`, `V=(p+R)/f` for all large p. Indeed C and V are positive integers and `4RCV=(f+1)V=p+R+V`, giving denominators `CRV,CVp,CRp`.

* **Unconditional.** For `≫_{ℓ,π,T} P/(log P)^(K+1)` primes `P<p≤2P` as P grows, both §6 tests hold with the cutoff for prime factors raised from B to `p^(1/(10000K))`. Use [FORCE](../z132/FORCE.md) §4.2 with `P` for its X, `Mf` for its fixed progression modulus, and the coprime pairs `ab≤T` here. At each prime `B<q≤(2P)^(1/(10000K))` other than f exclude all residues causing a divisibility of some `ap+b`: at most K reduced classes, `K/(q−1)≤1/2`. The bin truncations and BV errors there apply unchanged, enlarging B for the Mertens bound before choosing f. Common factors of a,b are below B. On this sifted set no factor from the new range occurs in any tested integer; p itself is separate in the three faces. This is a statement on actual inventory, not on all divisors having one particular size. The onset need not be controlled as T increases.
* **Conditional on qualitative Dickson.** Require simultaneous primality of p and the stripped forms `(ap+b)/S_{a,b}` for the coprime pairs. They are distinct in slope-to-constant ratio. After increasing the prime powers in M as needed they are affine integral on the progression parameter, their values units at all primes through B and f. Outside this support every prime exceeds the number of forms and divides none of their slopes, so the system is admissible. Dickson supplies infinitely many simultaneous primes. A common factor of a,b only multiplies the fixed part. Now **every** divisor split in §6 has one side small-supported, and in the three faces at most one factor can contain the single remaining prime outside the fixed support and p. Thus `D(q)>H` for **every negative divisor of every tested shift**, and no solution contains any of the displayed denominators. Also `D(q)>H` for `q≤T` by the progression. All constructions are at soluble primes.

For the conditional construction one may even require that **all five** numbers `q,r,s,v=(p+r)/q,u=(ps+1)/q` exceed T at *any* negative trial with `D≤H`, not just on the chosen shifts. The identities `u=sv−D`, `r u=pD+v` follow by multiplication. First apply the construction with a larger fixed cutoff: D zero is ruled out by the shift `p+1`; `q≤T` is excluded as above. If `u≤T` then `s≤T+H`, and if `r` or `s` is bounded we use the appropriate shift `p+r` or `ps+1`. Finally `v≤T` places r and u on `pD+v`, with price `≤HT`. For all these finitely many shifts, one of r,u in this last split is at most its fixed part in (8), so either r or s is bounded in terms of T,H and π. With `S′=max_{1≤D≤H,1≤v≤T} S_{D,v}`, take the larger cutoff at least `max(T+H,HT,S′+H)` in advance, since (8) is independent of it. This proves the assertion. It extends [z126 WILD](../z126/WILD.md) §§8–9's method for fixed faces and fixed letters at determinant one to a growing range of determinants, with an unconditional two-sided prime-support version in the shift coordinates.

**Remaining gap.** At a prescribed prime the character and the existence of an active shift do not put its negative label into either of the paid classes. At the constructed primes, price and the least letter can escape simultaneously. To get a contradiction by this route one still needs to force a small determinant with an actual paid ratio, or a different hit elsewhere. The lower bounds are on selected soluble inputs, not lower bounds deduced from ES failure itself. No descent or genuine payment at a hypothetical counterexample has been proved. The extra step here is the classification and **joint** count (6)–(7) on adverse profiles: it controls remote labels, not just fixed residue tests on the small labels. It does not beat the tied-modulus barrier for positive existence ([FRONTIER](../../FRONTIER.md) §4). In particular there is no theorem here lowering a global unrestricted debt or funding the last divisor of an incoming lift.
