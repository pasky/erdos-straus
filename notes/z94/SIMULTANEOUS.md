## §0
Result: Splitting one shell modulus gives an aligned donor with a quadratic cutoff; a negative 11 forces restrictions on two individual slices with a common reserved 55. §5 pairs moving mixed moduli, with an exact one-sided win if the residual divisor cannot split across two specified factors. §7 bounds the initial unpaid part of a mixed point that can be rescued outside the reduced region; §8 gives a separate factorable-defect test and a failed supply lemma. Label: PROVED (elementary, rel. `notes/z84/GEOM_LATTICE.md` Thm 1 and for §8 Thm 3 and `Z68_U7O.md` Lemma N; §3 also rel. `notes/z91/HEIGHT.md` §10, hence its negative-word decoder); CONDITIONAL (§7 supply for general p,H on the specified negative Pell solution); CERTIFIED (§§2–3 finite lists, §6 cases stated, §8 at 3361 and 9601, author Python plus independent Opus engines); EVIDENCE (other stress tests)
Scope: Necessary restrictions at a fixed hypothetical prime failure; no conclusion of ES, even eventually.
Review: cross-model Opus §§1–4 at 8e1dcb128 (`01d5322a9:data/z94/xreview/REVIEW_SIMULTANEOUS_OPUS.md`, R1–3 addressed), §§5–6 and R1–3 at e1e41c3f3 (`17d703085:data/z94/xreview/REVIEW_SIMULTANEOUS_R1B_OPUS.md`); §§7–8 at 128d077b8 (`587475fd9:data/z94/xreview/REVIEW_SIMULTANEOUS_R1C_OPUS.md`, C1 addressed)
Triage: NULL
STATUS delta: none

## 1. Try to make the two factors cooperate

Keep p prime, 1 mod 24. The exact shell `GEOM_LATTICE` Thm 1, with positive integers e,b,d, has k=4ebd−p>0. Type II can use k|b+d, Type I can use k|4eb²+1. Try to win by splitting k between the two, not by manufacturing more negative factors. In particular allow the split to share prime powers. Put B=4eb. Suppose

    k=u v,    u | b+d,   v | 4eb²+1.

Then v is a unit mod B; u is too unless p|B, a case excluded here. Write

    z=(4eb²+1)/v,   f=(b+d)/u,    r=(p+4eb²)/u.

The latter is integral since p+4eb²=B(b+d)−uv. Then

    c=fz−b=(rz+1)/B,      t=(pc+b)/r=uc−bz,
    4ebc=rz+1,    b+c=fz,    pc+b=rt,    d=uf−b.

These are positive integer identities, using v+r=Bf (for t expand `r(uc−bz)=pc+b`). Conversely start with the first three equations in the last line; z divides 4eb²+1 since c≡−b mod z, r divides p+4eb² by multiplying pc+b by B. Multiplying z(v+r) out gives v+r=Bf, hence d=uf−b=(p+uv)/B. In particular the denominators ebf, ecf, rebc give a decomposition of 4/r (**Type I** when r is prime) with a prescribed ordered ratio b/c≡−p mod r. This is a partial match for Type II at p: of the modulus rz, r divides pc+b while z divides c+b. No minimal-counterexample assumption. This differs from `notes/z91/AMPLIFY.md` §§5,8,9: the input is not arbitrary, and the ratio at r is imposed *before* a transfer. The converse derivation nowhere uses r<p.

**Simultaneous exits.** Define x=(4ec²+1)/z and w=(1+4epc²)/r, integers by the same substitutions. Then

    v x = r²+4ef²,    u w = p z²+4et²,
    u=4ebt−p z,       w=4ect−z.

Expand using rz=4ebc−1. At a failure we necessarily have all of

* z∤t and, if (r,z)=1, z∤p−1. Otherwise rz divides pc+b, giving a Type II solution at e by the exact f,b criterion (or `GEOM_LATTICE` II.b with divisor rz). In the coprime case use z|b+c.
* z≢1 mod 4eb **and** z≢1 mod 4ec. Indeed rz=4ebc−1, and r divides both p+4eb² and 1+4epc². Use II.b or II.d respectively. In particular neither v nor x equals 1.
* For **every** divisor j of u, j≢pz mod 4eb: otherwise u/j≡−1 mod 4eb, paying II.b, since u is a unit mod 4eb. For every divisor j of w, j≢z mod 4ec by the analogous II.d test. These use actual complementary factorizations, not just v- or r-local character conditions.

**Size.** With m=min(b,c), M=max(b,c), we have `4emM−1=rz≤r(m+M)`, so `4em≤2r+1/M` and `2em≤r` (even left side, including at M=1). As z|4em²+1 with complementary factor >1, every such mixed split at failure has

    1<z≤(r²/e+1)/3.

The odd complementary factor is even ≥5 when e=1 (−1 is square mod each prime dividing 4m²+1). Both b,c can also be taken coprime for the donor search: dividing by their gcd g and replacing e by eg² preserves rz, because g is coprime to rz and divides f,t. The reduction can be done **before** applying the tests.

## 2. First falsifier

For odd prime r a necessary sign for an aligned donor is (p/r)=−1: indeed `p≡−4eb² mod r`, `rz≡−1 mod 4e` gives `(−e/(rz))=−1` by reciprocity, and `(−e/z)=1` by z|4eb²+1. For the reciprocity step each odd prime ℓ|e has `(ℓ/(rz))=1` by `rz≡−1 mod ℓ`; if 2|e then rz≡7 mod 8. This same argument gives the Jacobi sign at composite r. The hope was to obtain the aligned donor at every negative r and then force payment of z. Even with **all** e allowed, the ordered slopes −b/c exhaust the nonsquares at 3,5,7,11,13 but miss 5,7,10,12 at 17 and 2,3,10,13 at 19. These are compatible with hard-prime classes by CRT and Dirichlet. Enumeration: for m=min(b,c) use 2em≤r, then **all** z|4em²+1 including the full product, M=(rz+1)/(4em), keeping M≥m integral, (m,M)=1 and z|m+M; use both orientations. No assumption of p failing enters this enumeration.

Preflight: `Z62_INVERSE` §§2–3, `Z62_INVERSEF` §§2–3, `Z68_U7F` §6, `Z68_U7O` §4 and `notes/z81/S_U7_FORCE.md` §§3–4 rule out inferring a class from signs, bounded shift information or a class-field menu. `notes/z89/OBSTRUCT.md` §§1–2,9,11 and `notes/z90/JOINT.md` §1 already link several levels and count aliases; the new split is **inside the modulus**. `notes/z91/HEIGHT.md` §§5,10, `notes/z92/COVER.md` §§1–2, `notes/z93/CRITICAL.md` §§6–13 and `notes/z93/DIRECT.md` §10 warn against relying on small-level charges, counts or interpolation alone.

## 3. Force both complementary factorizations when 11 is negative

Assume ES fails at p with `(p/11)=−1`. Use `notes/z91/HEIGHT.md` §10 Five, Eleven, Cascade (relative to reciprocity and the negative-word decoder, `notes/z83/ES_JUGULAR.md` §5, `DEDEKIND_ES.md` Thm 4.5): testing the full two families forces `p≡1 mod 5` and `p≡2 or 6 mod 11`. The aligned slope in §2 for either residue uses the same z=13, e=1. In fact (b,c)=(4,9) for 2, (9,4) for 6: `4bc=11·13+1` and `11|pc+b`. Thus **p≢1 mod 13**. Define

    p mod 11     A                D                  relation
       2         (p+64)/55        (324p+1)/55        D=324A−377
       6         (64p+1)/55       (p+324)/55         A=64D−377.

Both numerators are divisible by 11 and 5, and are exactly ru and rw from §1, in one order or the other. The gcd of A,D divides 29: it divides 377=13·29 and 13 would force p≡1 mod 13.

**Restrictions at every prime factor (PROVED).** All but at most two prime occurrences of A are 1 or 7 mod 16. In particular apart from these two they all split in ℚ(√2). All but at most four prime occurrences of D are 1 mod 9, so split completely in ℚ(ζ₉). Moreover in the first row p≡1 mod 16, in the second p≢25 mod 36. These are restrictions on the entire integers, not on small factors only.

Indeed the divisors of 55A cannot be −1 mod 16, and those of 55D cannot be −1 mod 36, by II.b, II.d at b,c. Reserving 55, no subproduct of A may be in `{15,3,13,9}` mod 16; none of D may be in `{35,7,13,17}` mod 36 (negate the inverses of divisors of 55). In particular A≡7 mod 16 since in the first row p≡9 mod 16 would give A≡15, and D≡19 or 31 mod 36 since in the second row p≡25 mod 36 would give D≡7. Outside 1,7 the only allowed residues on A are 5,11, and neither can repeat. For D the only possible residues outside 1,19 are 5,11,23,25,29,31. Their respective maximum individual multiplicities are 2,1,2,1,1,3 by powering into the forbidden set. Among 5,23,25 at most one **kind** can occur (pair products 7,17,35 mod 36). Without 31 this gives at most two of that kind plus one each of 11 and 29. A 31 excludes both 11 and 29 by multiplication. With just one 31 the bound is thus three; with two or more, `31²≡25` excludes 5 and 23, so at most three copies of 31 and one of 25. This proves four without computation. For the finer lists the script starts at S={1}, extends by each allowed a in nondecreasing order with `S←S∪aS`, deleting a branch if it meets the forbidden set. Track the total product separately and at the end optionally append one 19 (even pairs may be deleted); require total 19 or 31. The lists only record multiplicity of 19 modulo two: not every reinstatement of pairs is permissible.

**Scope.** These are two single-slice Type II tests at e=1, II.b at 4 and II.d at 9 (or II.d at 4 and II.b at 9), valid independently of p mod 11. The donor and `HEIGHT` supply the common reserve 55. The linear relation is only elimination of p, used for the gcd remark; it does not combine the two tests. In the Opus replay, 252 of the 1344 primes p≤3·10⁶ with p≡1 (120), p≡2 or 6 (11) pass both tests and p≢1 (13). This is broader than the script's `stress()` which takes p≡1 (840).

**Pressure.** At 5212561 the first numerator has divisor 223≡−1 mod 16; at 963481 it has divisor 17519. In contrast 3361 passes both tests and the p≢1 mod 13 test. Thus even the two entire restrictions do not give a contradiction. This is neither a failure of ES at 3361 nor a test of every consequence of `HEIGHT`.

## 4. Replay and scope

`ulimit -v 2000000; timeout 30 uv run --offline --no-project python scripts/z94_simultaneous.py` (from repository root, exact integer loops, single engine). Screen profile for the last tests only: n≡1 mod 120, n≡2 or 6 mod 11. Source panels `data/z58/screens/`.

|Screen|Check|
|---|---|
|F1 odd squares|No aligned donor by the Jacobi sign of §2 on units. This is about the split of the strict shell, not all solutions at composite squares.|
|F2 numerator 8|The 4 in `4bc=144` is used with e=1, not an even normalized level. No 8/p claim (131,241); none of the 12 R₈ controls in profile.|
|F3 composites|Of the 285 controls, four in profile; 539281 passes the §3 tests. No prime-type exhaustion at composites.|
|F4 restricted primes|Of the 14 star and 38 G-star zeros, one and two in profile, respectively, all caught by the two displayed divisors. No implication from a line miss to a full miss.|

**Assessment.** B1–6: no fixed finite collection of donors can be assumed to suffice; the exact tie `r|pc+b, rz=4ebc−1, z|b+c` still requires an aligned donor, then a genuine exit. No count-to-pigeonhole, averaged lower bound, sign-to-class move, or growth extrapolation. §3 uses the failure of both types through `HEIGHT`; (only) the new two complementary exits there are Type II. The projected supply failed in §2 and each individual donor is a fixed congruence test, so enlarging the small-prime cascade does not look like the next attack.

## 5. R1b: force a shared divisor between two moving moduli

For this attempt discard the sign seed and the special prime 11. The algebra and tests in §§5–6 apply more generally to primes p≡1 mod 4, p≥13. A mixed point of §1, even without choosing its split, satisfies

    (b+c)(b+pc)=h(4ebc−1),       h=tf.

Conversely this equality gives the split by allocating the prime powers of 4ebc−1 between b+c and b+pc. Payment by Type II is exact if `b+c | h`, equivalently the entire modulus divides `b+pc`. For v=h/(b+c) the actual relation is `4ebcv=pc+b+v`, giving denominators ebv, pebc, pecv. The conic is

    b²−Lbc+pc²=−h,   L=4eh−p−1.

The b-Vieta exchange preserves integrality but exchanging c usually costs p. Rather than iterate that exchange, use a **translated basis** and allow the level to change. Write

    L=a+d,   p=ad+k,   b=ac+s,    h=(d−a)cs−s²−kc².

Suppose a,d,k,e,c,s are positive integers with these relations and **k | e s²**. No primality or coprimality of k or assumption of a canonical level. Choose `g|gcd(k,s)` with `k|eg²` (take gcd(k,s), or the least such g). Then g|h. Define

    X=(a+1)c+s,   Y=(a+1)s+kc,   J=4ecs−a−1,
    F=4ec²+1,     G=4es²/k+1,   j=J/gcd(J,k).

**Overlap lemma (elementary).** We have two genuine mixed candidates, at

    (b,c,e,h)  and  ((as+kc)/g, s/g, eg²/k, kh/g²).

Of these the first pays the whole Type II cost iff `j|G`, the second iff `j|F`. In particular a prime j, or j=1, forces an actual exit. For every hypothetical failing p and **every** such tuple, there must be a division of j across F and G with **both** necessary, even after reassigning any shared factors. Concretely j has at least two prime occurrences; if it is a prime power, its prime divides both F and G.

**Proof.** In the new coordinates the second point takes `(c,s)→(s/g,kc/g)`. The quadratic expression for h is multiplied by k/g² and eh is unchanged, so the conic holds at the new integer point too. Expansion gives

    X Y = h J,       J(d+1+4ecs) = k F G.

For the first identity collect the cs term using `4eh=(a+1)(d+1)+k`; for the second use `J(d−a)=4e(s²+kc²)+(a+1)²+k`. In particular J>0 and j|FG. The first point pays iff `X|h`, i.e. `J|Y`; the second iff `Y/g|kh/g²`, i.e. `J|(k/g)X`. Now

    Y = kcG−Js,       X=sF−Jc.

Thus the tests are `j|cG` and `j|(s/g)F`, respectively. Since j|FG, (c,F)=1 and (s/g,G)=1, these are exactly `j|G` and `j|F`. This is a shared divisor test, not the addition of counts from two labels. It still needs a source of paired points. Compare `notes/z84/CAP_TO_ZERO.md` §1 (Vieta exchange on rational packets); here the two points have different levels but each buys the same product eh.

**Search region.** Write D=d−a, Δ=D²−4k>0. To test the proposed source, require a **reduced** pair

    2s≤Dc,    2kc≤Ds,   (c,s)=1.

The first two inequalities say neither unscaled reflection of `s²−Dcs+kc²` decreases the reflected coordinate. This is a test region, not a purported integral fundamental domain. From `2kc/D≤s≤Dc/2` and h increasing in s on this interval one gets `c²≤D²h/(kΔ)`. For H=eh, the condition `k|es²` implies `k|H²`, since gcd(k,s) divides h and `k|e gcd(k,s)²|e h²|H²`. Thus try all `1≤a<d`, `ad<p`, integral `H=(p+1+a+d)/4`, `k|H²`, then all e|H and c within the bound, and solve the quadratic by the smaller root. These loops are finite at one p and do not cut off large factors.

## 6. R1b: how far can the overlaps move?

**Forced proximity (PROVED).** Over the whole reduced region,

    k |F−G| ≤ 4H,   F≡G≡1 mod 4.

Here the vertical bars mean absolute value. Indeed the two reduction inequalities together say exactly `|s²−kc²|≤h` by substitution. In particular k>H forces F=G, hence c=1 and k=s² by primitivity. Both mixed points are the same after taking g=s (which is allowed when c=1 and k=s²). This also applies if trying **nonpositive translates** a≤0, N=a+d>0 with k=p−ad. All of §5 still applies for positive s,c with h>0: b and the other first coordinate are positive since `b²−Nbc+pc²=−h` forces b>0, likewise after swapping. For a<0, k≥p+N+1=4H; for a=0, k=p is nonsquare, and k|H² implies H≥p. The latter case actually cannot be reduced: N≥3p−1 and `h/(cs)=N−s/c−pc/s≥(N²−4p)/(2N)` by bounding the convex function x+p/x at the endpoints `2p/N,N/2` (D=N). This would give `p+1+N≥2(N²−4p)/N`, impossible for N≥3p−1, p≥13. So moving beyond the positive strip will not supply distinct reduced partners.

For **k|D**, reduction does not need to be assumed for existence: if either inequality fails, reflect s to Dc−s or c to Ds/k−c, respectively. These are positive by the norm equation (product of roots positive), integral, preserve gcd and `k|es²`, and decrease c+s. This is descent to a pair, not transport of a solution along an orbit. In particular if a case has `k|D` and no reduced pairs, no point there supplies a pair even at an arbitrarily high translate along this conic. When (c,s)>1 divide both by their gcd and multiply e by its square, preserving all required conditions. I have no such descent proof for general k.

**Pressure, CERTIFIED (the cases stated here only; independent Opus replay, not 908041).** Test the conjectured source: among the positive reduced pairs at p there is one with j=1 or prime. At p=9601, a star zero, `a=84,d=114,k=25,e=14,c=1,s=10` give `g=5, F=57,G=225, j=19`. Only the **second** pays. It has b=173, c=2, e=14 and h=175, so v=1; this is a full integral Type II, not the star line. The swapped tuple gives that same solution, not a second one. At 1201 the state `(a,d,k,e,c,s)=(19,59,80,5,1,4)` has g=4 and `j=3|F=21` but `j∤G=5` and changes the level. Conversely `(21,57,4,5,1,2)` has j=9 with F=G=21: a prime power can need both factors. At 2521 the state `(42,60,1,1,3,19)` has j=185, F=37, G=1445: even a squarefree j can need both. Neither example asserts that another solution is impossible.

More seriously, **no positive reduced pair at all**, before asking for the exit, occurs at 409, 577, 1621, 3361 or 76441. The last two are 1 mod 840. Thus the proposed unconditional forcing inequality in this region fails. The script checks the two whole divisor conditions independently of the j test, including the exact integral equation when either succeeds. Replay: `ulimit -v 2000000; timeout 30 uv run --offline --no-project python scripts/z94_simultaneous_overlap.py`. No assertion of exhaustive coverage outside these reduced pairs.

**Screens and gap (Assessment).** §4 applies; F1 the mixed point itself forces Jacobi sign −1 by §2 (use the split, without needing p∤B for this sign); F2 the normalized levels eg²/k, e need not be even; F3 no claim of prime-type exhaustion on composites; F4 includes an actual star-zero rescue and empty regions. B1–6: p stays fixed and both moduli and all their factors can move. The tie is now `H=e(Dcs−s²−kc²)` with the integrality cost `k|es²` and actual mixed-divisor alternatives for j. No density inference. The prime-j win comes from a whole divisor of a product, not from either individual slice having enough negative factors. It is not a proof of supply. Outside the reduced cone a promising test would have to survive **k∤D** while exploiting the failed reflection, rather than invoke another independent Pell orbit or accumulate fixed-conductor restrictions.

## 7. R1c: a height bill outside the reduced region

**Attempt.** Generate mixed points from a norm −1 solution of a negative Pell equation instead of an integral reflection. Fix N=4H−p−1>2√p with H=eh, A=(N+2)/4. From any primitive mixed point, meaning (b,c)=1, set

    X=b+c,    X/h=z/t  reduced,    S=N+2=4A.

Here z is the smallest possible residual from §1, t is the remaining part of h. The norm equation and its rational negative-norm form are

    X²−ScX+4Hc²=−h,
    e ( (2c−A z/(et))² − (A²−H) (z/(et))² ) = −1.

Indeed `X/h=z/t` and the second equation is the first divided by h. At e=t=1 the first identity reduces to `H z²−4Acz+4c²=−1`, forcing H≡3 mod 4 and z odd. In particular there are no such points for H even. Supply in general is **conditional** on H odd and a positive solution with z odd of the negative Pell equation `U²−(A²−H) z²=−1`; norm +1 units alone do not supply a point. Put `2c=U+Az, b=Hz−c`. Modulo 2 one has U≡1+(A²−H)z, so c is integral. This gives the conic and the norm identity forces b>0. Every positive odd power of the norm −1 element preserves the norm and both coefficient parities, since its square is 1 modulo 2. Unconditionally, for example p=3361, A=47, H=887, `U=29851,z=821` give `b=694008,c=34219`. Here the Pell norm is −1 and `(U+z√1322)²≡1 mod 2`, so the odd powers give infinitely many genuine mixed points at this same p and H. Primitivity follows from `H z²−4Acz+4c²=−1`. A norm −1 unit need not exist in every order. The intended gain was to exchange such a large solution at an unreduced translate; this fails for a height reason, even granting supply.

**Proposition (elementary).** Consider **any** translation with `0≤a<d`, `a+d=N`, `k=p−ad>0`, `s=b−ac>0`, `k|es²` as in §5. No reduction inequalities. If its partner pays then

    z < 8 e² t³.

If e=t=1 then **z=1**: the input already pays, even allowing a negative a. Thus large powers solving the displayed Pell equation cannot pay this way. This concerns one exchange, not arbitrary compositions.

**Proof.** Write `m=a+1, n=d+1, S=m+n, 4H=mn+k`. Take any allowed g from §5 and put `v=k/g`, `e′=eg/v`, `W=e′Y/g`. Then `g|s,h`, `(c,h)=1` by the norm equation and primitivity, and `h|tX`. Hence `g|tm` since `X=s+mc`. Payment says `W|H`. Two identities are

    vW=e m X−e(m²−k)c,    W=e′m(s/g)+egc.

As `m²−k=mS−4H`, multiplying the first by t gives `W|e m S t c`, and hence `W|e m S t` since any prime of c is absent from h so its valuation in W is already bounded by its valuation in e. In fact

    W | e² g S t.

At any prime ℓ of h, compare valuations of m and v. If ν(m)≤ν(v), use `v|eg`. Otherwise the second identity gives `ν(W)=ν(eg)` since c is a unit and `e′=eg/v`. Other primes are already covered by e.

If `m²≥k`, use `c<X/m` in the first identity to obtain `W≥eg X/m`. Combining with divisibility yields `X≤e m S t`. If `m²<k`, then `W≥em X/v` and the first divisibility gives `X≤v S t≤eg S t≤e m S t²`, using g≤tm (here a≥0 is needed). In both cases use `h>mn/(4e)` and S<2n to obtain the claim.

For e=t=1 the first norm identity divided by h gives `h z²≡−1 mod 4`, so H=h is odd. We have `g|m`, `k|g²`, including at negative a by the same divisibility proof. If m=0 then k=4H is even but g|h is odd, impossible. Otherwise `m²≥k`. With negative a this is impossible since `k−m²=p−1−aS>0`. For the remaining a we have `W|g A` instead of `W|g S`. Thus `X≤m A`, giving `z=X/H<(m+n)/n<2`. This proves the assertion.

## 8. R1c pivot: split the entire hyperbola polynomial

**Attempt.** Abandon donors and reflections. For a fixed prime p≡1 mod 24 try to land in the exact surface by intersecting it with a *different*, explicitly factored level of the integer determinant

    Δ(x,y,z)=4xyz−p(xy+yz+zx).

Unlike `notes/z92/COVER.md` §8 (projecting a Gram matrix of defect −1), here use common **edges** (x,y) and take all nonzero integral defects δ at which the whole hyperbola polynomial in x splits over ℚ. No denominator fixed to a special greedy triple; cf. the trap in `notes/z85/DESCENT.md` §§3–4. At any first x>p/4 set `k=4x−p`, `L=px`. Then

    Δ=δ   iff   (ky−L)(kz−L)=L²+δ k.

**All split levels.** The quadratic `p²x²+4δx−pδ` splits iff `4δ(4δ+p³)` is a square. Thus `8δ+p³` is the half-sum of two signed factors of p⁶: indeed `(8δ+p³)²−4·[4δ(4δ+p³)]=p⁶`. The negative pairs would require `16δ=−p^i(1+p^{3−i})²`, impossible modulo 8. The positive pairs give precisely

    δ_i=p^i ((p^{3−i}−1)/4)²,     i=0,1,2,
    16(L²+δ_i k)=(p²k+p^i)(k+p^{4−i}).

Here the missing i=3 gives zero. This uses p prime; it does not assert three choices at composite inputs.

**Exact overlap test.** At any of the three defects ask for a hyperbola factor `a≡−L mod k` dividing `gcd(L²,δ_i)`. Then a gives the actual y, and the two second factors `L²/a` and `(L²+δ_i k)/a` give the two last denominators provided they too are −L mod k (automatic for p∤x, since (L,k)=1). Conversely for *any* x,y with positive exact completion z the same edge also has δ_i-completion iff `a=ky−L | δ_i`: the two completions differ by `δ_i/a`. This converse includes p|x and x beyond the smallest-denominator interval.

Assume every prime dividing p+1 has positive character mod p, a necessary condition at an exception (`Z68_U7O.md` Lemma N, or pair a negative divisor at p+1 on the star line). Then every prime other than p in the three δ_i is positive: p−1 and p³−1 have this property since the order of p at an odd prime dividing them is odd, and use reciprocity and (2/p)=1. Thus the intended intersection mechanism is exactly equivalent to the following rigid target:

    Type II with e b² | ((p²−1)/4)² for one orientation of b,d.

In fact at an exact triple a=pxy/z. Use `notes/z84/GEOM_LATTICE.md` Thms 1 and 3. For Type I, denominators ebf, ecf, pebc give only the possibilities `ef², p²eb², p²ec²`. None divides a δ_i since e is negative at p. For Type II, denominators ebd, pebf, pedf give `peb², ped², p³ef²`. The third is impossible by p-valuation. The first two can use only δ₁ or δ₂, and the p-free support with multiplicities in δ₂ divides that in δ₁. So δ₁ alone suffices, with x=ebd≤3p/4 since this is the only denominator below p and at least one must be ≤3p/4. In particular every shared-edge success has a solution in the small-x test; this restriction did not assume Type I always takes its smaller x on the common edge.

**Pressure, CERTIFIED at 3361 and 9601** (author gcd-divisor test and independent Opus full-solution, all-edge enumeration). At 9601 this wins with `x=2406,y=1008105,z=269500070`, δ₁ and a=86409. At 3361 **no edge** works: p+1=2·41² with positive factors; all `p/4<x≤3p/4` and all divisors of each gcd tested. The Type II tuples `(e,b,d,f)=(29,1,29,10),(5,5,34,1)` show the two different losses. In the first, 29 is negative; in the second, 5³ overspends the 5-budget of two and 17 does not divide p²−1. No absence of ES claimed.

**Replay and screens.** `ulimit -v 2000000; timeout 25 uv run --offline --no-project python scripts/z94_simultaneous_defect.py` (unit example and direct gcd test, integer trial division, one engine). F1: the §7 point has the §2 Jacobi obstruction; §8 uses primality in the split classification and exact type restriction, not a local-global statement. F2: the conic parity and determinant use 4, not a proof of 8/p; at 9601 §8 uses `e b²=9`, necessarily odd e. F3: no exhaustion over composite inputs. F4: 3361 defeats **both** the reduced supply of §6 and the unrestricted split-edge test despite the infinite unreduced supply of §7. B1–6: the new mechanism tries to remove the tied modulus by splitting in x *before* selecting x; it never uses a count heuristic, reflection of a signed triple or an average over p. What remained was an actual divisor of a gcd; its support restriction shows why this family does not suffice. The §7 height bill concerns no chain of multiple exchanges.

**Guard on the next step (elementary).** Constant δ is essential. If δ can be affine in x, taking any positive u,v gives

    (p²x+u k)(x+v k)=L²+k[(u+p²v+4uv)x−puv].

Even one such polynomial can have *all* exact edges in the small-x test as shared edges: take u and v multiples of the lcm of `(px)²` over the interval. This does not produce an edge. On the small-x range the two displayed factors have residues p²x and x, both +px up to the p-power redistribution, whereas the required residue is −px. Taking the whole first or second factor as a would require k|p+1, impossible under the §8 hypothesis: every odd prime ℓ of p+1 then has `(−1/ℓ)=1` by reciprocity, yet k≡3 mod 4. The support loss can thus disappear without buying the class.
