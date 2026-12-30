# TURN — an exit through a proper divisor of the p-slot label

## §0

Result: For opposite errors a square discriminant of the **two errors and two jumps** splits the slot label along the entire Pell descent. A terminal test forces a positive Type II solution at a proper factor (`s²<34n/33` in the balanced test), even in examples where **the entire original inverse class is barren**. But at a positive lower relative density of the primes `1 mod 840` no marked opposite turn with that square discriminant descends even once, and none has both errors of magnitude `≤n/(log n)^64`.

Label: PROVED elementary relative to the slot identities of [z133 LOOP](../z133/LOOP.md) §§1–2 (re-derived as needed); §4 also Dirichlet, §5 also PNT in fixed progressions, Brun–Titchmarsh and elementary divisor estimates.

Scope: Prescribed prime `p≡1 (4)`, positive integral packets; the signed quantity is the **error**, not a denominator. The test in §1 is sufficient only. The supply in §4 is on constructed progressions, not for arbitrary p; §5 is a method obstruction, not ES exceptions. No priority claimed.

Review: cross-lab Opus [ACCEPT-WITH-FIXES](../../data/z134/xreview/REVIEW_TURN_OPUS.md), `3a01d3705` on `35940df7b`. §§0–5 checked by hand; R1–R7 include (10) at `g≤7`, depths 0–6, both numerical examples, sampled terminal tuples and lifts, the balanced bound and mod-13 period. No large CRT or asymptotic replay; analytic inputs and LOOP conditioning taken as cited. Post-review edits and inline replay not independently re-audited.

Triage: BARRIER-SCOPED (merge with LOOP). STATUS delta: none.

**Prior and screens.** The adjacent-axis test at errors `+1,−1`, the general two-error descent and its square-root counting range are LOOP §§2–5. Neither private slots nor ordinary double hits are new ([z116 WINDSEMI](../z116/WINDSEMI.md) §§11–13, [z133 CRUX](../z133/CRUX.md) §§1–3). The output is the classical Elsholtz–Tao Type II witness `f=4acd−1 | cp+a` ([adv_new_drivers](../../BRAINSTORM/adv_new_drivers.md) §3; compare the restricted [B1_LINE](../../B1_LINE.md)), not a new payment form. The point is to extract it with modulus a **proper divisor of the input label**, even when keeping none of the input slots. F1: the marking is a negative unit character, unavailable at odd squares; the unmarked implication (3) still requires an actual Type II witness at its output. F2: the new label has the form `4Gcd−1`; neither G even nor a numerator-8 conclusion at 131 or 241 follows. F3: prime-level inversion and marking; no composite forcing at 4545. F4: neither ★, López nor `II₁` is required in the general test. No turn is assumed at 409, 2521 or 3361 or near squares. B2 remains in the supply, not the implication; only the obstruction varies p analytically.

## 1. The fixed-p exit

Use LOOP's slots `x,pA,pB`, positive integers `x,A,B`, with

    n=4A−1,  m=4B−1,  k=4x−p,  E=kA−x>0,  kB−x>0,
    F=(4AB−A−B)/p ∈ ℕ,       error z=xF−AB.

Call a packet **marked** if `(n/p)=−1` (Legendre; symbols with an odd composite denominator below are Jacobi). At fixed `pA`,

    EF=A²+n z,   4E≡−p,   4F≡−1/p  (mod n),   nm=1+4pF.         (1)

These follow by multiplication. Conversely the positive E,F of (1) give `x=(pA+E)/n, B=(A+pF)/n`; check `B²+m z>0` for positivity at B. Zero error pays. A path keeping a p-multiple cannot leave `{n,n⁻¹} mod p`.

Take a **turn** of opposite errors. Order the two axes so the positive error occurs at the smaller first coordinate; the ordered axes can be `(E,F)` or `(F,E)`. The points are

    (e,f+u n) at +δ,     (e+v n,f) at −β,     e,f,u,v,δ,β>0.

Here u,v are integers by (1). Set `H=δ+β`. Require

    4H²+uv = T₀²,    c/d=(T₀+2H)/u  in lowest terms,
    u=g a d,   v=g b c,   (a,b)=1.                              (2)

Take the positive integer root T₀. The integers exist since `c/d=v/(T₀−2H)`; use positive g. Call (2) resonance.

**Balanced test.** Call `b<c≤2b` the balanced range. In this range, if `(a−d)/(4c)` is a positive integer square, the marked turn forces a Type II payment at a **proper divisor** `s>1` of n with `s²<34n/33`. No size, depth, minimality or other slot test is needed. More generally, **even without the mark**, use the terminal integers j,D of §2: it suffices that

    j | D,                    D ≡ 1 (mod 4).                       (3)

The resulting `s=4Gcd−1` satisfies `s|pd+c` in the first ordering (ET's `(a,c,d)=(c,d,G)` in our notation) or `s|pc+d` in the second. In the first put `A₀=Gcd`, `E₀=Gc²`, `F₀=Gd²`; in the second exchange c,d in these instructions. Then `s|p+4E₀`, `E₀F₀=A₀²`, and (1) gives **positive** integers `x₀,pA₀,pB₀` satisfying `4/p=1/x₀+1/(pA₀)+1/(pB₀)`. The second endpoint is positive since `B₀²>0`; `p∤x₀` since otherwise the sum after multiplying by p is at most 3. This is a new static label, not a claim that the input class pays. The direct level is `(p+4E₀)/s`.

## 2. Split the whole descent

For the proof allow the auxiliary sign `σ`, initially `−1`. Set

    n=4A+σ,   D=(16ef−1)/n=4r−σ,   Q=(A²−ef)/n=(A−r)/4,
    ef=D Q+r²,    Q+δ=ue,    Q−β=vf.                              (4)

These identities follow from (1) and expansion; `r≥0`, `Q>0`. In particular `ue−vf=H`. While `f−Du>0`, descend by

    (A,n,σ,e,f,δ,β) ← (r,D,−σ,e−Dv,f−Du,β,δ),                     (5)

keeping u,v. Indeed `e(f−Du)=r²−Dδ`, `f(e−Dv)=r²+Dβ`. Thus r is then positive and smaller than A. The new Q is `Q+δ−β−Duv`; adding β gives `u(e−Dv)` and subtracting δ gives `v(f−Du)`. These verify (4) at the next state, including integrality by `16ef≡16r²≡1 mod D`. This is LOOP's step with axes interchanged to keep the positive error first. The inverse from a smaller state, in its own notation, has

    e'=e+n v,  f'=f+n u,  Q'=Q+δ−β+nuv,
    A'=A+4Q',  σ'=−σ,  n'=4A'+σ',  (δ',β')=(β,δ).                (6)

These formulas preserve (4) by direct substitution, with `Q'>nuv`. This is a Pell-type recurrence: the linear part on `(Q,n)` is `[[1,uv],[16,1+16uv]]`, of determinant one and trace `2+16uv`, with eigenvalues `1+8uv ± 4√(uv(1+4uv))` of norm one; the additive term alternates. **No congruence with p is assumed at intermediate states.** For a marked turn the symbol `(e/n)=1` holds initially by reciprocity and (1) in either ordering. It persists: `(e/n)=(e/D)` since `nD≡−1 mod 16e` (for odd primes dividing e the reciprocity sign cancels the −1, and the supplement at two agrees), and `e−Dv≡e mod D`. Use symbol +1 at modulus 1.

At every state, (2) gives `4H=g(ac−bd)`, so

    X=(4de−c)/b=(4cf−d)/a,     Y=(4ea+b)/c=(4fb+a)/d,
    XY=16ef−1=n D.                                                 (7)

Both entries are integral by the two coprimalities in (2). In the inverse step (6),

    X'=X+4g c d n,     Y'=Y+4gab n.

In particular a splitting

    n=s h,    X=s V,    Y=h W,    D=V W

lifts, not just as a product, but by the rule

    s'=V+4g c d h,    h'=W+4gab s,    V'=s,    W'=h.               (8)

Indeed `n'=X'Y'/n`. Two inverse steps preserve `s mod 4g c d`.

**Terminal parameters.** The descent stops, and `f−Du=0` is impossible: it would imply `D|r²`, hence `D=1`, `r=0`, contrary to δ positive. At the terminal state put

    i=Du−f>0,   t=e−Dv>0,    j=4g c d D−X.

Then

    4dt=c−bj,   4ci=aj−d,   0<j<c/b,   c=bj+4dt,
    j | 16it+1,   J=(16it+1)/j,   a=dJ+4bi,
    D | 16it+1,   X=4g c d D−j,     Y=4gab D+J.                   (9)

Indeed `(j,d)=1` by `(c,d)=1`, and `aj=d(1+16it)+4bij`. Also `ef≡−it≡r² mod D`. All identities are integer ones. For a marked turn the persisting mark gives `(t/D)=1`, whence `(i/D)=(−1/D)` by (9).

Choose `V=(D,j)`, `W=D/V`, so `W|J`, and take

    s=4g c d W−j/V,        h=4gab V+J/W.

This is a positive splitting as in (8), with both factors greater than one by `j<c/b`. If (3) holds then `V=j` and the terminal `s≡−1 mod 4g c d`. The terminal `σ=−1` because `D≡−σ mod 4`, so the number of steps back to the original slot is even. By (8) the same congruence holds at the original n, still with both factors greater than one. There `s|4de−c` by (7); (1) gives the promised divisibility, proving (3)'s exit. In the balanced range, `j=1` by (9), so `i=(a−d)/(4c)`. Only here does the balanced test use the mark: it makes a square i certify `D≡1 mod 4` by its symbol.

**Size in the balanced range under (3).** Here `V=1, W=D` at the terminal. The ratio `s/h` is strictly below `cdD/(ab)` there. Also `D≤16it+1` and `c≤2b` gives `4dt=c−b≤b`, hence `a−d=4i(4dt+b)≥32d`. Thus

    cdD ≤ 4ci(c−b)+cd ≤ ab+(c−b)d ≤ (34/33)ab.

The bound persists: after two applications of (8), the ratios `s/h, cd W/(ab V)` are each strictly positive weighted averages of their previous values. Indeed the new first ratio is `((1+16uv)s+4g c d W)/((1+16uv)h+4gab V)`; the second is `cd(W+4gab s)/(ab(V+4g c d h))`. Thus `s²/n=s/h<34/33` at the input. ∎

## 3. Excluding the entire input class

The **inverse class** of n consists of all labels congruent to `n` or `n⁻¹` modulo p. Here is a useful check for the examples. For an original turn with `e,f<n`, if neither e nor f divides `A²`, there is no ordinary payment on `pA`: one of the two paying coordinates would be at most `A<n` and hence e or f by (1). In fact if `p>n³` then there is no Type II triple **anywhere in its inverse class**.

To see this, in an ordinary triple with slot cofactors `C≤B` one has `p/4<x<p/2` by the identity. The smaller label `q=4C−1` is less than p: `qk=p+4C x/B<3p`, `k≥3`. Thus if q is not n it is the inverse representative `q=(1+p w)/n`, `1≤w<n`. The other label must equal n or be `n+4p l` with positive l. The former would pay at n, so `B>p`. Hence `E=Cx/B<C/2` and

    0<4E=kq−p<q,      4wE=(kw−n)q+1.

Write `L=kw−n`. Then `0≤L<w`, and `L=0` is impossible by integrality. Since `E|C²`, `4E|(q+1)²` and therefore `4E|(L−1)²`. But `4E>q/w>p/n>n²`, forcing `L=1`. This gives `kw=n+1` and `4|w` since k is odd. Now `w≡−1/p mod n`, so `F=w/4` divides A and pays at n after all. Type I cannot use a p-slot of nonzero label by reduction of its reciprocal identity modulo p.

## 4. Real escapes and a false variant

**Supply, not universal.** Given any positive integers M, R, any `ε>0` and any depth threshold, infinitely many primes `p≡1 mod 840` have least nonresidue `>R` and at least M marked turns passing the balanced test, beyond the depth threshold and with both error magnitudes `≤n^ε`. The original inverse classes are all barren. The M paid classes are distinct from each other and all original classes; even the new least denominators differ from both old x's at every turn.

Start (4) at the terminal data

    (a,b,c,d,i,t,D)=(161,6,10,1,4,1,5),  σ=−1, r=1,
    u=161g,  v=60g,   e=300g+1,   f=805g−4,
    δ=240g+1,   β=161g−1,   n=(200g−1)(3864g+13).                 (10)

Use any positive g. Indeed `Q=(ef−1)/5`, `A=1+4Q`; these give (4) and (2) (`T₀=g(ac+bd)/2`). The terminal symbol is +1 since `t=1`. Take an arbitrarily large **even** number of inverse steps (6). At all these even depths the errors are as in (10). Since `n'>16nuv`, a sufficiently large fixed depth and large g give the stated error bound. Throughout, `4e,4f<n` (true at (10) and preserved by (6)); at even depths also `δ<e, β<f`. Neither e nor f divides `A²` by (1)'s product equations and `(ef,n)=1`.

Here are details ensuring the prime congruences can coexist. For `g=1` modulo 13 choose the even depth to return to the initial state modulo 13: (6) on `(Q,n,δ,β,σ)` is an invertible affine update at fixed u,v (`n'=n−2σ+16Q'`), so one may take arbitrarily large multiples of a period. Initially `n=771523` is prime to 13. At every other prime where we ask for `g≡0`, the even-depth n is `−13` modulo that prime. Indeed `Q=ue−δ` is polynomial in g; at formal `g=0` the n's alternate `−13,5` by (6). Choose M large g's successively, each 1 modulo 13 and 0 at all other primes up to `max(840,R)` and at all prime divisors of earlier n's. Then the final n's are pairwise coprime and avoid the small primes.

Require p to be 1 modulo 840 and every prime through R, and `p≡−4e mod n` at each final row. CRT and Dirichlet give infinitely many such primes. They have the claimed least-nonresidue property by reciprocity. For all sufficiently large ones (1) realizes both packets at every row: in particular the B's tend to infinity with p, so the negative-error endpoint test holds. The original symbols give the marks by reciprocity. Apply §§1–3. The labels n and their chosen proper divisors s are all distinct, and for p above all their pairwise products none are inverse to each other. Finally each old x is affine in p of slope `(1+1/n)/4`; each new x has slope `(1+1/s)/4`, so omit finitely many coincidences. This proves the assertion. **The congruences plant the turns and hence the solutions**; this is not a construction at a general p.

**Small replay.** For (10) at `g=1`, depth zero, take `p=4424683201` (trial division through 66518), `n=771523`. The two packets `(x,A,B;z)` and the extracted packet at `s=199` are

    (1106172234, 192881, 712378589095; 241),
    (1106172294, 192881,      4593734; −160),
    (1111729450,     50,    111172945; 0).

Here p need not exceed `n³`: check both possible smaller labels directly as in §3. They are `n` and `18374935`, with least residue pairs `(E,F)` of (1) respectively `(301,801)` and `(10106501,801)`; the remainders of the corresponding squared slot cofactors modulo the pair are `(289,769)` and `(7868255,1)`. Thus neither smaller label pays.

**The depth parity matters.** In the balanced range `j=1`, so (3) is exactly `D≡1 mod 4`, equivalently even depth. A square i certifies this for a marked turn, but is not required if the depth is known. Dropping the parity condition can leave every divisor label barren. Start instead at `(g,a,b,c,d,i,t,D)=(1,73,5,9,1,2,1,3)`, terminal `σ=+1`, `n=157397, e=136, f=217, Q=9837, δ=91, β=72`. One step (6) gives

    n=8273101411=29·5387·52957,  e=7083001, f=11490198,
    u=73, v=45, δ=72, β=91.

Take large primes `p≡1 mod 840, p≡−4e mod n` as before; the mark holds since `t=1`. For the four divisors `l≡3 mod 4` of n in increasing order, the remainders of `((l+1)/4)²` modulo `e mod l` and `f mod l` respectively are

    (3277,4053), (3302,51129), (3853026,5018340), (2916506,2965243).

The three prime factors can be checked by trial division through 230. Thus (1) rules out payment on every such slot, and §3 rules out their inverse classes for `p>n³` (its argument only needs the slot congruences). No conclusion on other exits.

**Exact toy replay** (run `uv run --offline --no-project python -B` on this block). Checks (10) at `g=1,…,7`, depths 0–6, the displayed prime packets and the odd-depth arithmetic, not the general supply or density.

```python
from math import isqrt, gcd
from fractions import Fraction as R

def prime(p): return p > 1 and all(p % q for q in range(2, isqrt(p)+1))
def rem(n, e, f):
    z = ((n+1)//4)**2
    return z % (e % n), z % (f % n)

for g in range(1, 8):
    u,v,e,f = 161*g,60*g,300*g+1,805*g-4
    delta,beta,s,h,V,W = 240*g+1,161*g-1,200*g-1,3864*g+13,1,5
    n,Q,sig = s*h,u*e-delta,-1
    for _ in range(7):
        A = (n-sig)//4
        assert A*A-e*f == n*Q and Q-beta == v*f and Q+delta == u*e
        assert 4*(delta+beta)**2+u*v == (808*g)**2
        assert n == s*h and 16*e*f-1 == n*V*W and 4*e-10 == 6*s*V
        if sig == -1: assert (s+1) % (40*g) == 0 and 33*s*s < 34*n
        s,h,V,W = V+40*g*h,W+3864*g*s,s,h
        Q += delta-beta+n*u*v
        e,f,n,sig,delta,beta = e+n*v,f+n*u,n-2*sig+16*Q,-sig,beta,delta

p = 4424683201
assert prime(p) and p % 840 == 1 and pow(771523, (p-1)//2, p) == p-1
for x,A,B,z in [(1106172234,192881,712378589095,241),
                (1106172294,192881,4593734,-160),(1111729450,50,111172945,0)]:
    k = 4*x-p
    assert (4*A*B-A-B) % p == 0 and k*min(A,B)>x
    assert R(4,p)-R(1,x)-R(1,p*A)-R(1,p*B) == R(z,x*A*B)
for n in (771523, pow(771523,-1,p)):
    print(n, rem(n, -p*pow(4,-1,n), -pow(4*p,-1,n)))

q = 157397
n,e,f = 16*(9837+91-72+q*73*45)+q-2,136+q*45,217+q*73
assert n == 8273101411 == 29*5387*52957 and all(map(prime,(29,5387,52957)))
assert gcd(n,840)==1 and (e,f)==(7083001,11490198)
assert 16*e*f-1 == n*q and 73*e-72 == 45*f+91
for l in (5387,29*5387,5387*52957,n): print(l, rem(l,e,f))
```

## 5. Why forcing resonance even with large budgets fails

**Theorem.** At a positive lower relative density of primes `1 mod 840`, every marked opposite turn satisfying (2), if any, is already terminal in (5) **even with unlimited errors**, and has `max(δ,β)>n/(log n)^64` at that slot alone. There is no deletion of ordinary solutions, no test at the other endpoints, and no restriction to the balanced range or (3).

**Count before imposing p.** All resonant opposite turns have `4e,4f<n` and `n<p/2`. Indeed at the terminal, (9) gives `u,v≥5`, `vD<e≤5vD/4`, `3uD/4≤f<uD`, so `Q≥uvD/2` by `r≤D/2`. Thus `4e,4f<n` there and (6) preserves it. At the original slot `3n≤p+4E< p+n` using the packet with the smaller E. Put `Λ=uv=g²abcd`. At terminal height `n₀` we have

    n₀ ≍ Λ D,    Λ ≥ 16(g b d)² i t,     H ≍ g a c.                 (11)

Indeed `a>4bi, c>4dt`, and `4H=g(ac−bd)`. Given `g,b,d,i,t`, the choices of j,D divide `16it+1`; then (9), (4) and the terminal `e=vD+t,f=uD−i` determine everything, including the errors. If at least one inverse step was taken, original `n≫Λ²` by (6). Hence on `T≤n<2T` there are `O_ρ(T^(1/2+ρ))` such states for every `ρ>0`: `gbdit≪√T`, divisor bounds and `O(log T)` possible depths.

For terminal rows themselves (depth zero) put `P=g b d D`. By (11) and the budget, `P≍n/H≫(log T)^64`. Group `P∈[L,2L)` dyadically. Then `g b d i t≪T/L`. Count **distinct** pairs `(n,e)` from this group, with `c_n` pairs at n. The two orderings cost a constant since `f<n` is determined by `16ef≡1 mod n`. With `U=log(2T)`,

    N_L=Σ c_n ≪ (T/L) U^12.

Indeed at `it≤Z` the two divisor choices cost in total at most `Σ_{w≤Z} τ(w)τ(16w+1)² ≪ Z log^9(2Z)` by Cauchy and the elementary moments `Σ_{m≤Z}τ(m)^k ≪_k Z log^(2^k−1)(2Z)` (majorize by the `2^k`-fold divisor function). Sum harmonically over g,b,d. For the loss from conditioning at small primes, `c_n≤Σ_{D≤2L}τ(1+nD)` by (4). Hölder at exponents 4 and 4/3 for each D, using the fourth moments through `O(TD)` and `2T`, gives

    Σ c_n τ(n)^3 ≪ T L^(5/4) U^15,
    Σ c_n τ(n) ≤ N_L^(2/3) (Σ c_n τ(n)^3)^(1/3) ≪ T L^(−1/4) U^13.

Here `L≪T` by (11). Summing dyadically from `L≫U^64`, and adding the nonterminal bound with `τ(n)≪_ρ T^ρ`, gives `≪T U^(−3)` for all pairs with this weight.

**Prime restriction.** Work in prime dyads `(Z,2Z]` and condition on `p≡1 mod 840` and positive symbols at every prime `≤Y`, for a sufficiently large fixed Y. This union of reduced classes modulo `B_Y=lcm(840,∏_{q≤Y, q prime}q)` has fixed positive density by the PNT in progressions and rules out marked `n≤Y`. For `T≤√Z` each pair prescribes at most two unit residues of p modulo n. Their relative cost in this union is `≪2^ω(n)/φ(n)` with absolute constant once Z is large in terms of Y. Indeed the conditional probability on uniform units is at most `2φ(840)·2^ω(n)/φ(n)` by independence on prime powers; use Brun–Titchmarsh on the compatible classes modulo `lcm(B_Y,n)≤2B_Y√Z` and fixed-modulus PNT for normalization. Since `2^ω(n)≤τ(n)` and `n/φ(n)≪log log(3n)`, the total over these dyads from `Y/2` is less than half for large Y. For `√Z<T≤Z`, even the integer count `O(Z/T)` per residue gives unconditional prime proportion `≪(log Z)^−2` per dyad, so `o(1)` in total also after dividing by the fixed density. No larger n are possible. This proves the theorem.

**Remaining gap.** The absence of Type II at a prescribed prime forbids every marked turn passing the balanced test and, more generally, every resonant opposite turn satisfying (3), marked or not, even with unlimited errors. This is not a contradiction: the square condition is an additional arithmetic restriction, not a consequence of straddling zero. At fixed p even the split (8) only yields `s|pd+c` or its dual; it is the residue of s that (3) supplies. I cannot force that configuration without planting it, or force a usable incidence among the nonsplit turns. No fixed-p existence theorem follows.
