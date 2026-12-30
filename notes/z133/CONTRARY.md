# CONTRARY — a long simultaneous miss on a prime that mimics a square

## §0

Result: At almost every large auxiliary prime ℓ, **every** positive rational nonsquare cell representative of height at most `ℓ^(1/10⁹)` gives a point avoiding all seven Elsholtz–Tao families on the one-prime line (§§2–4, relative to abc). At the representative `2` even the joint direct/inverse determinant stays of order ℓ on an arbitrarily long ordinary prefix (§1).

Label: PROVED. §1 elementary and CRT, quadratic reciprocity, Dirichlet, fixed-progression PNT and Linnik; §§2–3 elementary plus the box reduction and quadratic ideal counts as indicated; §4 relative to [z99 ENDPOINT](../z99/ENDPOINT.md) §§1–3, hence ordinary integer abc at one fixed exponent (external Lean check reported there, unrefereed; transfer not formalized). No priority claim or effective onset.

Scope: A counterexample to a method at **soluble** primes, not a prime failure. The rational-point assertion is about designated points, not positive measure on the line nor an entire finite-depth cylinder. It does not settle ℓ=17. The simultaneous ordinary search is a prefix, not a global minimum or an exclusion on every divisor at every small shift. No proof of ES, even for large primes.

Review: none

Triage: BARRIER-SCOPED (compare [z126 WILD](../z126/WILD.md) §§1–2,6–7; rational rather than generic points in [STATUS](../../STATUS.md) §2.5)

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

**Ordinary realization.** Given any `T≥2ℓ`, take p congruent to π modulo `lcm(1,…,T)` (increase T to 840 if necessary). Impose also `p≡−1 mod f` for a prime `f≡3 mod 4`, `T<f≤2T`, possible for all sufficiently large T. All primes in this reduced progression are `1 mod 840`, exceed T and have least nonresidue ℓ by reciprocity and the supplements. Through T their negative trials are exactly the ones above, with their actual residues. And with `B=(p+1)/f`, `C=(f+1)/4`, one has the independent ★ hit `p=4BC−1−B`, giving denominators `BC,pBC,pC`. Dirichlet gives infinitely many such primes, and Linnik and Chebyshev give one with `log p≪T`. If π lies on no ET class, **no** ET period at most T can hit p, by agreement at its modulus (period convention of [z78 WILD_ES](../z78/WILD_ES.md) §6). This retains every orientation, not just one of the two divisor tests. Section 4 will supply such π relatively to abc. A solution with large period at a small k is not excluded by this argument.

## 2. A rational centre in the P boxes

Here ℓ is any odd prime, `P,Q` are the two **boxes**, not primes. Fix positive coprime weights `α,β`, `α≠β`, `u=αβ`, `ℓ∤u`. Use the one-prime line of [STERILE_EXPLICIT](../../STERILE_EXPLICIT.md) §3.1 / [z77 R17_F3](../z77/R17_F3.md) §2, in the notation of [z99 ENDPOINT](../z99/ENDPOINT.md) §1. At the point with `ℓ`-component `α/β` a nonsquare modulo ℓ and all other components 1, any of the seven families hitting requires, allowing either order of the weights, positive integers `a,b,c,d,e`, `ℓ∤abcde`, `m=4d`, `a+b=ce`, and one of

    P:   mab=ℓ B²+e,      βa+αb=ℓ B H,       B=ℓ^(L−1),  L≥1,
    Q:   mab=F e+1,       βa+αb=F H,         F=ℓ^k,      k≥1,

with H positive integral. These are necessary tests only; we need not impose all primitive conditions. They are unchanged as a menu under inversion.

**P exclusion.** If `ℓ≥max(8,u⁴)`, every P hit requires

    ℓ ≤ 6 |β−α|⁴ u^(4L−1).                                            (2)

For `{α,β}={1,2}` there is **no** P hit at any prime `ℓ≥11`, regardless of depth.

Use [z99 DESCENT](../z99/DESCENT.md) §§1–3's reflections with general weights. Put `D=β−α` and `K=D²+ℓ m H²`. Then `e|K`: reduce `m(ℓBH)²` modulo e using `b≡−a` and `ma²≡−ℓB²`. At the start set `x=βa`, `R=B`. Throughout maintain positive rational x,R satisfying

    m x² + ℓu R² + u e = ℓ m H xR.                                  (3)

Maintain also `ℓβHR−D x ≡ 0 mod e` in the following **scaled** sense: multiply the left side by `T=u^i` where i is the number of Y moves so far; the result is an integer multiple of e. Initially the expression is `u(a+b)`. At each step **swap** α and β after using the old weights to make the indicated move:

* X: if `2x>ℓHR` replace x by `ℓHR−x`.
* Y: if `2uR>mHx` replace R by `mHx/u−R`.

Positivity and (3) follow by reflection in the respective roots. Both tests cannot hold, and after a move the same test cannot immediately hold again. The unscaled marker `C=ℓβHR−D x` is preserved by X and transforms to `(α K x−α² C)/u` under Y by substitution. Thus `Tx,TR,TC` stay integral and `e|TC` (no cancelling u against e).

After any Y immediately followed by X, the old and new R satisfy `R_old=(mH/u)x_old−R_new>(ℓ m H²/(2u)−1)R_new≥(ℓ/u)R_new` for `ℓ≥u⁴`. After i such pairs `u^(−i)≤R_new≤B(u/ℓ)^i`. Hence `i≤2(L−1)`. Initial X and final Y, if present, add at most one Y. In particular the walk must stop with `T≤u^(2L−1)`.

At a stop, `x/(ℓHR)` and `uR/(mHx)` are each at most `1/2`, with product `u/(ℓmH²)≤1/8`. Their sum is at most `3/4` by multiplying the two nonnegative differences from `1/2`. Thus `ue≥ℓmHxR/4`. On the other hand

    D² C + D x K = ℓH (D mH x + D² β R).

The right parenthesis is nonzero: for negative D use `|D|β<u` and `mHx≥2uR`; for positive D this is immediate. Its absolute value is at most `(1+|D|/2)|D|mH x` since `β≤u`. After multiplying the identity by T the left side is divisible by e. As `gcd(e,ℓH)≤D²` by `ℓ∤e`, `e|K`, we get

    e ≤ |D|³(1+|D|/2) T mH x.

Thus `ℓ≤6u|D|⁴ T²` by `TR≥1`, giving (2). With `{1,2}` the termination proof is unchanged (the pairwise decrease holds already at `ℓ≥11`), but T may be held at **one** in the marker argument: all moves are integral because `u|m`, and e is odd so division by two preserves the marker. Here `|D|=1`, giving `ℓ≤6u=12` directly. In fact the sum estimate above is `≤1/2+1/ℓ` since the product is at most `1/(2ℓ)`, so `ue≥(ℓ−2)mHxR/2` and `ℓ≤8`.

## 3. Sparse moduli in the Q boxes

Let the weights be at most `W≥2`. For Q, set `h=cH`, `V=4dh−α−β`. As in [z80 R17_WALK](../z80/R17_WALK.md),

    βa²+αb²+h=Vab,    h(4dab−1)=(βa+αb)(a+b).                        (4)

We bound **both** d and h, and then count F rather than enumerate them at one modulus. The prime power requirement on F is unnecessary in this section.

At `F≤N`, one has `max(a,b)≤2N²` for `N≥2`: orient `a≤b`, then `mac−F=(ma²+1)/e=(Fa+c)/b≤F+2`, so `ma≤2F+2` and `b=(Fe+1)/(ma)≤Fa+(F+1)/(ma)`. Fix an integer `n≥1`. Unless `dh≤2W`, `V≥2dh` and `V≥4√u`. Apply the two rational reflections, replacing either a by `Vb/β−a` or b by `Va/α−b` when the replacement is strictly smaller. Positivity follows by (4); the first i steps introduce denominators dividing `u^i`. In the weighted coordinates `√β a, √α b` each move acts on the larger coordinate (it exceeds `V/(2√u)` times the other) and the moves alternate.

* If stopped by step n, the same sum-of-two-ratios argument as in §2 gives `h≥Vab/4`, so `ab≤2/d`, `d≤2u^(2n)` and both coordinates in the original unweighted variables are `≤2u^n`. The positive **gap** `4dab−1` is at least `u^(−2n)`. By the second equation of (4), `h≤16W u^(4n)`, giving `dh≤32W u^(6n)`. This last use of the gap controls h as well as d.
* Otherwise, in each of the first n moves the new larger weighted coordinate was the previous smaller one, since another move occurs. Thus `(V/(2√u))^n≤2√W N² u^n`, by the denominator bound. It follows that `dh≤u^(3/2)(2√W N²)^(1/n)`.

For fixed weights, `n=⌈√log(2N)⌉` gives `dh≤exp(O_{α,β}(√log(2N)))`. For later uniformity take `W≤(2X)^(1/10⁹)`, `N=X^602`, `n=100000`: then `dh≤X^.013` for all large X. Indeed the stopped exponent is `≤(1+12n)/10⁹+o(1)` and the long-walk exponent `≤3/10⁹+(1204+1/10⁹)/n+o(1)`.

For each choice of `α,β,d,h`, count integral points of (4) via

    (2βa−Vb)² − (V²−4u)b² = −4βh.

The coefficient `V²−4u` must be positive since `Vab>βa²+αb²`. For a square coefficient use ordinary divisor pairs. Otherwise each solution gives an algebraic integer in the real quadratic maximal order of norm `−4βh`. At most `τ(4βh)` ideals occur by prime ideal factorization. The two conjugates have size polynomial in N and W for the choices above, and the nonzero integral norm bounds them below by reciprocal powers. Generators of one ideal differ by units, giving `O(log(2NW))` choices uniformly: a unit larger than one in the real embedding has size at least the golden ratio, by integral trace and norm `±1`; allow both signs. The point determines `F=(βa+αb)/H` up to choosing `H|h`. Thus:

* For fixed weights there are at most `exp(O_{α,β}(√log(2N)))` distinct Q-hit moduli `F≤N`.
* At the uniform parameters above, even pooling **all** such weights, the number is `≤X^.05` eventually: count `≤W² X^.026` choices of weights,d,h and use the divisor bound in the remaining factors.

## 4. Consequence for prescribed endpoints (relative to abc)

Take `X<ℓ≤2X`. Use integer abc as in [z99 ENDPOINT](../z99/ENDPOINT.md) (1), with `δ=1/100000` and any fixed constant K there. Its (2) gives `ℓ^L` or `ℓ^k ≤(10000ℓuK)^600≤X^602` for all large X uniformly through `W=(2X)^(1/10⁹)`. In particular `L≤602`. The stopping proof in §2 gives no P hit since the upper bound there is at most `6 W^(4+8L)=o(X)`. For Q each exceptional ℓ requires one of the sparse F counted in §3, and each F is a power of at most one prime. Thus for all but `O(X^.05)` primes in this dyad, **every** positive rational of height at most `ℓ^(1/10⁹)` that is nonsquare modulo ℓ gives a sterile point. For one fixed rational, the exceptional prime count is only `exp(O_{α,β}(√log X))`. Without abc the latter two estimates hold as exclusions through the indicated finite ceiling `X^602` only. In particular for the point `1/2` at `ℓ≡3 mod 8` we obtain the simultaneous ordinary obstruction of §1 at all but the stated exceptional primes. Asymptotic only; no tested small ℓ falls under this onset.

This controls prescribed rational square-mimicking data rather than proving a solution at one p. A genuine contradiction from simultaneous failure must still distinguish the prefix from the full arithmetic, including at near-squares. No transfer from large counts averaged over p or ℓ to a particular exceptional prime is used.
