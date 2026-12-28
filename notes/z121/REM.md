# REM — exact remainder descent, and the last unit

## 0. Status

Result: At every sufficiently large prime 1 mod 4, both B exponents can change in ≫ log p literal remainder steps **inside (3) at fixed (q,z), stopping at r>1**; §6 forces one further signed reset at a different diagonal if χ(7)=1, but §7 constructs soluble inputs with other starts trapped against alternating the three reset rows, including a trapped output of a signed dyadic repair in §7.1.

Label: PROVED relative to [UNWIND](../z120/UNWIND.md) §§9,12 (activation and the short quadratic twist), [EISEN](../z114/EISEN.md) §§5–6,8, the classical second derivative estimate, Erdős–Turán, PNT in fixed progressions and Dirichlet. §4's least-nonresidue launch also uses Burgess. §6 uses §§2,4,5 and the §2 analytic inputs. §§7–7.1 also use Linnik, Siegel–Walfisz, Mertens and the lower linear sieve (ineffective onset via Siegel–Walfisz); §7.1 uses [PIVOT](PIVOT.md) §7 (7) as an identity only.

Scope: Pointwise signed active prefixes, not a chain to 1. In §3 even excess 1 can require an unbounded increase of the smaller Type II diagonal in terms of the small source data. §4 gives activation at `p>16r²` without a q cutoff; §5 classifies sufficiently large product-divisor resets. §6 gives a **single** further step to a fresh return, not iteration or payment. §7's traps concern specified starts, not the independent choices in PIVOT §7. The §7.1 predecessor meets `p>16r₀²`, not `p>16w₀²`. The constructed trap primes have ★. No proof of ES or eventual ES.

Review: cross-model [Opus §§0–3](../../data/z121/xreview/REVIEW_REM_OPUS.md) at `a9ee07be0`, [Opus §§4–6](../../data/z121/xreview/REVIEW_REM_OPUS2.md) at `b774e1d91`, [Opus §§7–7.1](../../data/z121/xreview/REVIEW_REM_OPUS3.md) at `c6caade75`, `b786c9e01` (accept with wording, prior-art and scope fixes, applied).

Triage: BARRIER-SCOPED / METHOD-CX (merge §3 into the least-nonresidue/WILD line in FRONTIER §6 and §§7–7.1 into one REM/PIVOT reset line); §2 alone NULL.

STATUS delta: none

|Screen|Where it enters|
|---|---|
|F1 odd squares|The signed source, §4's signed launch and §6 require χ(q)=−1; a square has no such Jacobi sign.|
|F2 8/131, 8/241|131 is outside the geometry; the decoder at 241 would need an extra even multiplier for 8 (EISEN §6). There is no such constraint here.|
|F3 4545|Prime level for activation, Burgess, Weil and Euler's criterion. §5 is divisor arithmetic, not forcing. There is no implication from winding 3 to Type II at 4545.|
|F4 restricted zeros|In §3 **all** positive exponents and both orders are tested, including composite diagonals. Neither B exponent is fixed at 1 in the general test (either restriction would reduce to ★ and fail e.g. at 409). The asymptotic §6 asserts nothing at the small ★ controls.|

## 1. Which remainder moves are legal?

Use the two normalized tapes of UNWIND §9 at fixed prime p≡1 (4). Their first complete run pairs are to be (u,v) and (s,t). Set

    q=4st−1,  Q=4uv−1,  w=qu−pt,  r=4vw−q=qQ−4vtp.

All letters are positive integers. The site conditions used in §§1–3 are `0<2w<q, p>200 v²q², r>0`; we also require `χ(q)=(q/p)=−1`. Thus u is the ceiling in UNWIND §12, (s,t) is compulsory given u, and the prefixes actually occur. At r>1 the minimum third run `a=⌈w/r⌉` on the first tape is attained with a further B, including on odd returns. At r=1 the minimum gives winding one, hence Type II. Conversely at winding one `st=vw`, by EISEN (7), with no size restriction needed for that direction.

**Exact arithmetic reset.** For any proposed fresh diagonal `m≡3 (4)` prime to p, and defect `R≡1 (4)` positive, put `U=(m+1)/4, V=(m+R)/4`. Choose a positive divisor

    z | U V,        4z ≡ −p mod m.                                   (1)

Split `z=S W`, `S|U, W|V` (always possible by valuations). Then

    T=U/S,   B=V/W,   I=(pT+W)/m

give the two new run pairs `(I,B),(S,T)` at defect R. Indeed `4ST≡1 mod m`, so (1) is exactly integrality of I. This exhausts the arithmetic choices. For the site test require in addition `2W<m, p>200 B²m², χ(m)=−1`. At R=1 no supplementary test is necessary for payment: `BW=ST`, `W≡−I mod T` give `T|BI` and the two three-run lists are `(I,B,W),(S,T,BI/T)`. Thus (1) there tests the **actual** moving divisor class, not an expectation over p.

For the sign one has the useful formula

    χ(q) = −(w/r) = −(ar−w | r),                                     (2)

with Jacobi symbols on the right, using `(w,q)=(w,r)=1`. Indeed `p≡−w/t mod q`, and `(t/q)=1` by reciprocity from `q≡−1 mod 4t`. For each odd prime ℓ dividing w, `(ℓ/q)=(r/ℓ)=(ℓ/r)` since `q≡−r mod ℓ`; for 2 dividing w use `q≡−r mod 8`. Also `r≡1 mod 4`. Hence the excess does have a forced sign **modulo the old defect**, not automatically the necessary divisibility on a new tape.

**A solved class of moves.** Keep `m=q, z=sw` but allow every split. With `h=(r−1)/4, J₀=w/gcd(w,t)`, a smaller arithmetic defect R occurs precisely when

    R = r−4i J₀ ≥ 1,      i≥1.                                       (3)

Indeed `z/gcd(z,U)=J₀`, so `J₀|V` is the only divisibility condition, and `J₀|vw`. This includes the literal candidates `ar−w` and `w−(a−1)r` whenever they pass (3). Even unlimited re-splitting cannot get below `1+4(h mod J₀)`. A one-turn endpoint anywhere on these fixed data is equivalent to `J₀|h`.

## 2. A pointwise chain with compulsory opposite prefixes at fixed (q,z)

Write `M=4^J`. At the bottom (index 0) require

    M|s,    v≡−(M−1)/3 mod M,    2Mw<q,    1<r<4w.

For `0≤j≤J` form the sites

    s_j=s/4^j,  t_j=4^j t,   w_j=4^j w,   u_j=4^j u,
    v_j=(v+(4^j−1)/3)/4^j,   r_j=r+4w(4^j−1)/3.                       (4)

The congruence gives integrality throughout, q and z are unchanged, and `v_j≤v`. In particular the site conditions persist. Since `r_j<4w_j`, each `v_j` is the **least** possible first B given `u_j`. At each j≥1,

    r_j−r_{j−1}=w_j,     ⌈w_j/r_j⌉=1,     r_j⌈w_j/r_j⌉−w_j=r_{j−1}.

Thus reading downwards gives the literal positive excess as the next defect. It changes **both** B's (`t→t/4, v→4v−1` at the current indices) and both initial slopes. These are fresh active sites at the same p, not continuations of a single word. Each step is inside (3) with `i=4^{j−1}gcd(w,t)`.

**Supply theorem.** Take `ε=1/100000, ρ=1/10000, Z=p^.49`, and M the largest power of four at most `p^ε`. At every sufficiently large prime `p≡1 (4)` and every prescribed bottom `1≤t≤p^ε`, there are `≫ Z p^{−ρ}/(t v M)` distinct diagonals q in `[Z,2Z]` with these J-step signed descents, `v=2M−(M−1)/3` at the bottom. They have `1<h<J₀` there: **no further decrease at fixed (q,z)**. No effective onset is given here. This asymptotic supply is numerically vacuous at testable sizes: even `J≥1` requires `p≥4^{100000}`; the discrepancy saving below requires `log p=o(p^.00005)`. The algebra (4) applies at any size given the site.

*Proof.* Take `s=vM n, q=4t v M n−1`, and enforce

    χ(q)=−1,       {−pt/q} ∈ (1/(4v)+p^{−ρ}, 1/(4v)+2p^{−ρ}).           (5)

Then `w/q` is this fractional part. In particular `2Mw<q`, `r≍v q p^{−ρ}`, and `h≪v q p^{−ρ}=o(w/t)` by `3ε<ρ`. Also `p>200 v² q²` eventually. This verifies (4) and the stopping assertion by (3).

For completeness the extra factor M in the progression does not cost the saving of UNWIND §12.2. With step `L=4t v M≪p^{3ε}`, work on the interval of length `≍Z/L`. Through nonzero frequencies `|k|≤p^.001`, the second derivative of `−kpt/q` has size `≍|k|pt L²/Z³`; the two normalized second derivative terms are `O(p^{−.2})`. For the quadratic twist by χ(q) cut into intervals of `N=⌊p^.29⌋` integers. The Taylor error through degree two is `O(|k|pt (LN)^3/Z⁴)≪p^{−.08}`. The character is a constant sign times a translate of χ, so the short quadratic twist bound of UNWIND §12.2 gives normalized `O(p^{−.00015})`, also at zero frequency. The final shortened block costs `O(NL/Z)`. Thus the negative subsequence has asymptotically half the terms and Erdős–Turán gives discrepancy `o(p^{−ρ})` on it. This proves the claimed supply at p.

## 3. Even excess one can require a wholly new diagonal

**Theorem.** For every fixed `J≥1` there exist arbitrarily large prime diagonals f and bottom data `q=f, s,t,v,w` of (4), fixed **before** the next cutoff. For each `H≥f` there are infinitely many primes `p≡1 (840)` with least nonresidue f such that:

* (4) is a signed active descent with the stated compulsory prefixes, ending at `r=5, ar−w=1`. Even `χ(Q)=−1` at the bottom.
* No Type II payment has **either** terminal diagonal `4ST−1` or `4IB−1` at most H, for any output exponents. Nevertheless ★ holds.

This excludes any bound on the smaller terminal diagonal depending just on the small data in (4), even allowing nonmonotone steps, both signs of intermediate lifts and unlimited changes to both B's. It does not exclude using the large data such as u or p in an unbounded reset. For the sterile single-prime line and the fresh prime enforcing ★ compare [WILD](../z86/WILD.md) §4, [R17_PUSH](../z78/R17_PUSH.md) §§2,8 (prime keys and tail counts), and the unpaid records at least nonresidue 73 in [RECORDS](../z99/RECORDS.md) and [RECORD](../z102/RECORD.md). Here the first digit is **prescribed by the descent data**; we handle all higher digits without invoking the sterile-measure theorem. Only the odd Type II diagonal test (1) is at issue; no avoidance claim for the other six ET periods.

### 3.1. Planting and reducing the exclusions

Take a prime `v>max(25,4M)` with `v≡−(M−1)/3 mod M, v≡1 mod 5`, by Dirichlet. Then `v≡3 mod 4`. Take f among the primes in the reduced progression

    f≡−1 mod lcm(16,4M),    f≡−5 mod v,    f≡1 mod 5.                 (6)

We will discard a zero proportion. Prescribe

    p≡−5/(4v) mod f,       p≡1 mod every n≤H with (n,f)=1.             (7)

The digit at f is a nonsquare: `(5/f)=1` and `(v/f)=−(f/v)=(5/v)=1`. Take `s=(f+1)/4, t=1, w=(f+5)/(4v)` and `u=(p+w)/f`. These meet §2's conditions for large f and sufficiently large p, with `w≡−1 mod 5`, so the last excess is 1. Since `qQ≡5 mod p`, both signs are negative at the bottom.

A payment at `m≤H` needs `χ(m)=−1` by (2), so `m=F y, F=f^k`, k odd positive, `(f,y)=1`. This classical Mordell-type obstruction handles `m` prime to f; the work below is for the f-part. In (1) at R=1 the chosen divisor of `U²` is `a²D` with `U=abD`: reduce its ratio to U and use prime valuations. We may order `a≤b` if we test both orientations. From (7) and `4abD=m+1`, the necessary conditions are

    4Dab=F y+1,          a+b=c y,                                    (8)
    p≡−4Da² or −4Db² mod F,       α b≡β a mod f,
    (α,β)=(5,4v) or (4v,5), respectively.

Indeed the two target residues equal `−a/b,−b/a` modulo m, and p is 1 modulo y. In particular `f∤abcD`: if `f|c` then `f|(α+β)a`, impossible for large f. We also have

    E=4Dca−F>0,     b E=F a+c,     E≤F+2,      Dca≤F,                (9)

by (8) and `c≤a+b≤2b`. In particular `(E,4Dc)=1` and `E|4Da²+1` by substituting `F=4Dca−E` in `bE`. We exclude all (8), without any upper bound on y.

### 3.2. The prescribed digit at k=1

Write `f∈[X,2X]`, constants allowed to depend on v and J, and `η=1/25`. We show that only `o(X/log X)` primes in this interval satisfying (6) can have (8) at k=1.

First, if `α b=β a` then `a=α n, b=β n` since α,β are coprime. Thus `y|α+β=4v+5` by `(n,y)=1`. Also `5y≡1 mod v` by (6) and (8). Hence `(4v+5)/y≡25 mod v`, yet `y≥(v+1)/5` and this quotient is less than 25, impossible.

Otherwise write `α b−β a=j f`, `j≠0`. Then `b≫X, E≪a` by (9). Two nonzero integers divisible by f are

    4β D a²−α,             β E²−4α D c².                              (10)

The first follows by multiplying the congruence in (8) by `4Da`, the second using `E≡4Dca mod f`. The first is nonzero by coprimality. For the second, `(E,4Dc)=1` by (9), so vanishing would require `E²|α`; E is odd and α is 5 or 4v, forcing E=1 and then `α|β`, impossible.

* If `aD≤X^{1−η}`, enumerate these pairs in (10), costing `O(X^{1−η} log X)` possible f by the divisor sum and O(1) prime factors of size X per nonzero polynomially bounded integer. Otherwise `c≪X^η`. If `ED≤X^{1−2η}`, enumerate `E,D,c` in the second test at the same cost.
* Hence assume `ED>X^{1−2η}`; then `|j|≪b/f=(a+c/f)/E≪a/E≪X^{2η}` by (9) and `c≪X^η`, including E=1. Put `K=α a−j E`, so `K f=β a E−α c` by (9). If K=0, `E|α` by `(E,c)=1`; writing `α=C E` gives `a=C n, c=β n` and `f=4D β C n²−E`. For `α=4v`, E divides v and `f≡−E mod 4` forces E=1; this contradicts `f≡−5 mod v`. For `α=5`, E=1 gives the same contradiction and E=5 contradicts `f≡−1 mod 16`.
* If `K≠0, D>X^{10η}`, then `|K|D≪X^{1−10η}` from the formula for K and (9). Also `E|4D K²+α²` since `E|4D a²+1` by (9) and `(E,c)=1`. Enumerate `K,D,c,j` and then the divisors E, recovering a and f. This costs `O(X^{1−7η+o(1)})` by the elementary divisor bound.
* Finally `D≤X^{10η}`. For each `D,c,j`, substitution of (9) gives

      4α D c a² − (α+β+4jDc)aE + j E² = −α c.

  Put `Δ=(4jDc+β−α)²+4αβ>0`, `Y=2jE−(α+β+4jDc)a`. Then `Y²−Δa²=N=−4jα c≠0`. There are `O(N² log X)` solutions in the polynomial box: if Δ is square factor N; otherwise group by `(Y,a) mod |N|`. Within a class the ratio of two `Y+a√Δ` belongs to `ℤ[√Δ]` by multiplying by the conjugate, and has norm 1. Its absolute value, if greater than 1, is at least `2+√3` by its integral half-trace. The values and their reciprocals are polynomially bounded, so there are `O(log X)` per class including signs. Since `|N|≪X^{3η}`, the total cost is `O(X^{19η} log X)`.

This proves the exclusion for almost all f in (6) by the fixed-progression PNT.

### 3.3. All higher digits at once

For odd `k≥3`, the number of oriented data (8) retaining `f∤abcD` but before the digit tests is `≪_δ F^{2/3+δ}` for every δ>0. Indeed one of `aD,ac,cD` is at most `F^{2/3}`. Each pair leaves only divisor-many choices: respectively use

    E | 4D a²+1,     E | F a+c,     E(4Dcb−F)=F²+4D c².

Each E fixes the missing coordinate by (9). Thus for `k≥5` the fraction of lifts lost **within** the digit (7) totals `≪∑_{k≥5} f^{1−k(1/3−δ)}=o(1)` with e.g. `δ=1/50`; each oriented datum specifies a single residue mod F.

At `k=3`, if any pair product is at most `f^{2−1/10}`, the same argument costs `O(f^{2−1/10+o(1)})`. Else `a,D,c≤f^{1+1/10}` by (9). For fixed a, (10)'s first congruence determines D mod f, so only `O(f^{1+2/10})` pairs `a,D` remain, before the divisor bound. These losses too are `o(f²)` among the `f²` lifts.

Consequently for any H we can fix a lift through all powers needed up to H. Append `p≡−1 mod L` at a prime `L>H`, `L≡3 mod 4`, then take arbitrarily large primes by Dirichlet. This gives ★ with outer letters `1,(p+1)/L` and multiplier `(L+1)/4`. All other requirements hold, since exchanging the tapes exchanges the two payment diagonals. ∎

**Gap.** The descent of §2 works at a prescribed prime because the supply phase forces digits **before** the minimum at fixed (q,z). The last equality requires a divisor with `4z≡−p mod m` inside `((m+1)/4)²`. Even when the next literal excess is 1, §3 shows why one must allow m to escape every bound in terms of the displayed small data, not just repair a residue modulo 4. Finding a new such m at each prime remains open.

## 4. Large resets: no activation loss at small defect (PROVED rel. UNWIND §9; application also Burgess)

A reset escaping §3 need not keep a short q. Here is a different regime for (1). Drop both `2w<q` and `p>200 v²q²`; impose only

    p>16r²,     r=qQ−4vtp>0,     u,s,v,t positive.                   (11)

**Theorem.** Both first pairs are realizable together. Given both pairs, the first tape's minimum third run is `⌈w/r⌉`, attainable with a further B unless r=1, when precisely the minimum is terminal at winding one. The second tape's (s,t) is compulsory given the first tape's **three** runs at that minimum, also at the minimum with a further B. If `p>16w²` then just (u,v) compels (s,t). These are not compulsion given u alone. There is no sign hypothesis; (2) still sorts the sites.

*Proof.* Now `w=(q+r)/(4v)>0` and `gcd(w,q)=1` since `p∤r`. Use the Cantor set K, `φ_i(x)=1/(2i−x)`, and `p x+y=2u` of UNWIND §9: x reads Q's runs up to the last B and y reads P's after u, where P,Q here denote the two tapes. Given both pairs, `x≥2t/q` and at third run a, `y≥2a/(4va−1)` with strict inequality for a further B. This gives `ar≥w`, and equality implies `r=1`; the payment follows from §1 and EISEN §6 (7).

For the extension take `a=⌊w/r⌋+1, d=ar−w, C=4va−1`. Thus `1≤d≤r` and `q=r C−4v d`. On `x∈φ_s φ_t(K), y∈φ_v φ_a(K)` the equation becomes

    G(X)+(y−2a/C)=ζ,    G(X)=p X/[q(q−2s X)],   X∈K,
    ζ=2d/(q C),         length of the y hull λ=1/[C(C−2v)]≤3/C².

The key is to use ζ **after** the third run. Put `β=max(ζ,λ)` so `q² β≤3r²`. Choose the largest j with `Γ=G(1/(2j−1))≥β`. This exists by (11), and `Γ≤2β` since consecutive reciprocals increase by `2q²/p<1/(2β)` using `4q²β≤12r²<p`. On this left child interval the largest gap of the image of K is at most `Γ² q²/p` by the split formula of UNWIND §9 (the first gap has endpoints at inputs `1/(2j+1),1/(2j)`). This is `<λ`: for β=ζ use `4ζ²q²/p=16d²/(C²p)<1/C²`, for β=λ use `4λq²<p`. The other largest gap is `<λ≤Γ`. The hulls `[0,Γ]` and `[ζ−λ,ζ]` overlap in their interiors. The linked-hull, irrationality and ray completion arguments of UNWIND §9 now give the actual extension, of either parity.

For compulsion at this a, `p(x−2t/q)∈[ζ−λ,ζ]`; the same inclusion with `ζ=0, C=q` holds at `r=1,a=w`. Thus `|x−2t/q|<1/(2q²)`. The preceding open gap of K has length `1/[q(q+2s)]>1/(2q²)` and the right cylinder hull length exceeds `1/q²`. Hence x must read (s,t). With just (u,v), `1/(2v)≤y≤1/(2v−1)`, so

    −1/[2v(2v−1)] ≤ p(x−2t/q) ≤ r/(2v q).

The negative magnitude times `q²` is `<8w²`; the positive bound times `q²` is `<2rw`. This gives the last assertion. ∎

**A short-defect signed launch at every large hard p.** At `p≡1 (8)` take its least nonresidue nₚ, `w=2nₚ, u=t=1, q=p+w, s=(q+1)/4, v=⌈q/(4w)⌉`. Then `χ(q)=−1`, and `1≤r<8nₚ`, with (11) and `p>16w²` for all sufficiently large p by the classical Burgess bound `nₚ=o(√p)`. Thus even beyond diagonal p there is an activated signed start with the other pair forced at (u,v). Dropping the sign altogether gives the misleadingly small uniform `r=5` at these primes by the same construction with `w=2`, since `p+2≡3 mod 8` and `χ(2)=1`.

This removes the size test on m for activation, not the need for the divisor.

## 5. Reset through the opposite diagonal (PROVED, elementary)

ESCAPE observed (via the director) that a large diagonal already pays at the §3 plant. Here is a general dichotomy and a way to **force a strict drop to another diagonal** without the full divisibility needed to pay. For the one-diagonal small-divisor observation at R=1 compare [SHORTCORE](../z120/SHORTCORE.md) §13.1. We now retain the product `qQ`, allow either diagonal to contribute factors, and allow nonterminal R.

From here on `b=4vt` (not §3's letter), so `qQ=bp+r`. Choose any `m≡3 (4)` dividing this product, `m` prime to p, and put `n=qQ/m`. For desired `1≤R≡1 (4)` again let `U=(m+1)/4, V=(m+R)/4`. In (1) write `z*=UV/z`.

**Large-divisor classification.** If `m>rb(r+bR)`, the following list exhausts every arithmetically possible pair `(z,z*)`. In each row require both entries integral and `m|4z+p`; the list subject to these tests is sufficient even without the size hypothesis.

    z                z*                  extra prerequisite
    r U/b            b V/r
    r V/(b R)        b R U/r             R|r
    4r U V/(b R)     b R/(4r)            r|vt R                          (12)

Indeed write

    4b z=r+i m,        4r z*=b R+j m.

For the second congruence multiply the first by `4z*`: `4r z*≡16b z z*≡b R mod m`, with no cancellation. By size `i,j≥0`, and i cannot vanish by parity. If j vanishes we get the last row. Otherwise

    (ij−rb)m=rb(R+1)−b R i−r j.

Thus `ij≤rb`, then `i,j≤rb`, ruling out `ij<rb` too by the same size hypothesis. Substituting `ij=rb` gives `(i−r)(R i−r)=0`. This proves the list. In particular **for literal excess or complement** R, `(R,r)=1`; the second row is redundant or absent, the third absent unless `r|vt`.

**Whole opposite diagonal.** At `m=Q`, the first row is equivalent to

    4t|u,         r/gcd(r,vt) | Q+R.                                   (13)

Indeed `m|4z+p` asks for `b|r+n`, i.e. `t|w`, equivalent to `t|u`. Integrality of `z=r u/(4t)` then requires `4t|u` since r is odd; `z*` gives the other condition. Thus when `r∤vt, Q>rb(r+bR)` and `(R,r)=1`, (13) is **necessary and sufficient**, including at R=1. In particular if `4t|u` the terminal test there reduces to `r|v²u` (use `(t,r)=1` since `t|w`). More generally the first row already gives a drop when `4t|u, gcd(r,vt)≥5`: take R least positive congruent to `−Q mod 4(r/gcd(r,vt))`.

## 6. A forced escape from the fixed-product minimum (PROVED rel. §§2,4,5)

At every sufficiently large prime `p≡1 (4)` with `χ(7)=1`, thus including every sufficiently large hard prime, one can realize §2's signed J-step literal chain and then a **further** strict signed descent changing q and z. This last drop need not be the literal remainder. It is a decrease of the defect at a fresh return at the same p, not continuation of a single word. All four exponents change, and at the new site the opposite pair is compulsory given the first two runs, not asserted given just the first run. One can prescribe any dyadic bottom t (`t=2^i≤M`), with M, J, v, Z, ε and ρ as in §2. Use the same chain formula (4), not the specific sampling `s=vM n`.

**Choice of progression.** Pick `1≤α≤4Mt` with `7(vα)²≡−1 mod 4Mt`, possible since `−1/7≡1 mod 8` is a square at all dyadic precisions (lift an odd root modulo `2^k` by adding `2^{k−1}` if needed). Put

    c=7v α²,     q=v c D,      D≡1 mod 4Mt,      Z≤q≤2Z.

Then `q≡−1 mod 4Mt`, so `s=(q+1)/(4t)` is a multiple of M. Force

    χ(q)=χ(D)=−1,   {−p/(4q)} ∈ (1/(16vt)+p^{−ρ}/(4t), 1/(16vt)+2p^{−ρ}/(4t)).

Indeed the step `4Mt v c≪p^{8ε}` still permits exactly §2's estimates with `t` in the phase replaced by `1/4` (the Taylor exponent is at most `.001+1+3(.29+8ε)−4(.49)<−.08`). The normalized discrepancy `O(p^{−.00015} log p)` is smaller than the interval width since `ρ+ε<.00015`. This gives (5) with `4t|u` by multiplying the fractional part by `4t`, without wrap. The bottom still satisfies `1<h<J₀` by §2, while now `v|r`.

**An actual larger reset.** Choose `δ=1` if `χ(Q)=−1`, else `δ=D`, so `m=Qδ` has negative character either way. Put

    W=r/v,     I=q/(vδ),      T=4t,       S=(m+1)/(16t),
    B=⌈m/(4W)⌉,                R=4BW−m.                                (14)

All are positive integers: `Q≡−1 mod 16t`, `δ≡1 mod 16t`. In fact `m I=p T+W` by the product identity, and `z=S W=r U/b`, the first row of (12). We have `1≤R<4W=4r/v<r`, since m is odd. Also `m≥Q≍vt p/Z`, so both initial and both B exponents differ from the old: `I≤q/v≪Z/v, S≫v p/Z, T=4t`, and `B≫m/W≫v`. The divisor product changes since `SW/(sw)=(S/s)(W/w)≫(vt p/Z²)·v p^{−ρ}→∞` by (5). By §4, `W≍q p^{−ρ}` gives the claimed activation and compulsion at this new minimum (`p>16 max(R²,W²)`).

**Arithmetic check (EVIDENCE, independent Opus replay in the §§4–6 review; not the asymptotic sampling parameters).** At `p=6780139385444881`, take `M=4, t=2, v=7, c=1225, D=97`. Then `q=831775, u=16302820800, w=30238, r=14889`, with `p−200v²q²=12809319881`. The preceding literal step is `135841→14889` by (4). Both q and `m=Q D=44278461292703` raise to `−1 mod p` at exponent `(p−1)/2`. Formula (14) gives `I=1225, T=8, W=2127, B=5204332545`, and `R=157`; neither the literal excess 14429 nor its complement 460. Primality can be checked by the order of 29: `p−1=2⁴·3·5·7·13·191·131641·12347` (trial division); `29^{p−1}=1 mod p`, and for each prime factor ℓ displayed, `gcd(29^{(p−1)/ℓ}−1,p)=1`.

**Why not repeat it?** The new first pair really is active, but the new residual product has `z/U=W/T` with W odd and T dyadic ≥4. Hence (3) is already at its floor (`(R−1)/4<W`), and even after **any** re-split of these new (m,z) at R one has the same nonintegral `W/T`. Thus `T∤W`, equivalently `T∤I`: (13)'s first condition fails **for row 1 at the whole opposite diagonal**. At R=1 we are done, equivalently `W|(m+1)/4` in (14). At R>1 this does not exclude row 1 at other divisors, let alone unrelated diagonals.

**Size check.** At the sampled bottoms of §§2,6 we have `r²b≫p^{.98−2ρ}≫Q`, since `Q≍vt p/Z`. Thus neither exhaustivity of (12) nor necessity in (13) applies at `m=Q`. At `m=QD` in §6 the size test holds for `R≤r` since `QD≍tp/c≫p^{1−5ε}` and `rb(r+bR)≪p^{.98−2ρ+6ε}`. At the **new** site's whole opposite diagonal `Q′=4IB−1` there is again no general guarantee of exhaustivity. For example in the arithmetic check `Q′<3·10¹³`, but even testing defect 1 with `b′=4BT` gives `R b′(R+b′)>10²⁴`. Arbitrary other divisors z in (1) may matter there. No iteration to an endpoint or Type I rescue at arbitrary p is established.

## 7. Alternating the rows: a persistent obstruction

Notation local to §7: A,B are the reduced numerator and denominator, not run exponents; `B_new` is the new first-tape B exponent. F,L,C,Y denote the progression modulus, auxiliary prime, exponent bound and sieve cutoff below.

**Invariant (PROVED, elementary).** Write `r/b=A/B` in lowest terms, `b=4vt`, so A is odd and `4|B`. In **any** of the resets (12), the new B-exponent product is `T B_new=z*` in the notation of (1). Thus row 3 preserves `r/b` exactly. Either of the other rows requires

    M₀ | Bp+A,        M₀≡−g mod 4B       for some g|A.                (15)

Indeed in row 1 one has `z/U=A/B`, so `B|U` and `m | Bp+A` by (1). In row 2 set `g=gcd(A,R), K=R/g`. Then `z/V=(A/g)/(B K)` in lowest terms. Thus `B K|V`, `m=K M₀` with `M₀≡−g mod 4B`. Also `m | K(Bp+A)` by multiplying `m|4z+p` by `B K`. This proves (15), with **no size hypothesis to apply this necessary condition to the rows themselves**. Splitting differently, or exchanging tapes, cannot change the reduced ratio.

**Trap theorem (PROVED rel. Dirichlet/Linnik, fixed-progression PNT, Siegel–Walfisz, Mertens, lower linear sieve, §1 activation and (2), §2 (4), §5 (12); ineffective).** Infinitely many ★-soluble primes `p≡1 (840)` have signed chains (4) of length `≫log log p` ending at defect 5 with excess 1, both diagonal signs negative, and the following properties **from this bottom**:

* No succession of the three row formulas (12) subject to (1), in any order, even allowing arbitrarily high intermediate defects, reaches 1. This part needs no `m|qQ` restriction and allows interleaving arbitrary moves preserving `r/b`, e.g. `(q,v,u)→(d q,d v,u/d)` with t fixed, whenever integral and legal.
* Even use the whole arithmetic reset (1) at **any divisor of the current `qQ`**, recomputing that product after each step. Without any sign or activation restrictions, every nonincreasing path is stationary in `(r,b,qQ)` at `r=5`: no divisor of that product pays. No path reaches 1 even allowing defects up to `H∼log log p` if at each output either at least one of its two diagonals has negative character or `2W<m`. This includes signed §4 resets **at divisors of the current product, with defects ≤H**, without a cutoff on m.

The obstruction does not cover arbitrary resets to unrelated diagonals, or general (1)-resets at product divisors that leave the H budget, where (12) need not be exhaustive, and then return. It does not say all upper sites in the chain, or the specific §6 starts, are trapped.

**Scale.** These are chosen thin families with `b≍(log p)^5` and `q≤(log p)^{O(1)}` at the bottom, not a typicality claim or a trap in the `q≍p^.49` regime of §2. In this first construction ★ already pays at `L≤2H`; §7.1 uses `3H<L≤6H` instead.

*Proof.* Take large X, `H=⌊log log X⌋`, M the largest power of four at most `log X` and `L∈(H,2H]` a prime 3 mod 4. Set `t=2` and take `v≍(log X)^5`, `v≡−(M−1)/3 mod M, v≡1 mod 5`, divisible by L and every odd prime through H except 5. This CRT modulus is `(log X)^{2+o(1)}`. Put `b=8v` and take a prime q satisfying

    q≡−1 mod 8M,     q≡−5 mod 4v⁴,     q≡−4v mod 5.

These are compatible reduced classes; `4v⁴−5≤q≤(log X)^C` by Linnik, increasing C if needed. Put `w=(q+5)/(4v), s=(q+1)/8`. Consider primes `p∈(X,2X]` with

    p≡1 mod lcm(1,…,H),    p≡−1 mod L,    bp≡−5 mod q,

using one fixed lift modulo `q²` with `q²∤bp+5`. This is a reduced class of modulus `F=L q² lcm(1,…,H)`, polylogarithmic in X. It gives ★ as at the end of §3. Also `u=(2p+w)/q` is integral and odd. The hypotheses of (4) hold, with `r=5, w≡−1 mod 5` and both signs negative by (2) and `qQ≡5 mod p`. Here `A=5, B=b`.

We can require **all** prime factors of `Q=(bp+5)/q` to exceed `Y=(log X)^{C+10}`. Indeed primes dividing `5bF` are already absent. At each other prime ℓ through Y one forbids one unit class of p. Siegel–Walfisz on all squarefree products up to `Y⁴` gives densities `1/φ(d)` on these products with total remainder smaller than `X/(F log² X)` by taking the arbitrary log saving sufficiently large. The dimension-one lower linear sieve at level `Y⁴` gives `≫X/(φ(F) log X log Y)` primes: Mertens gives the dimension bound and product `≫1/log Y` even on including every odd prime in the product.

We now exclude (15), i.e. divisors of `qQ` congruent to `−1` or `−5 mod 4B`. Neither q nor Q works: q is `−1 mod 8` and `−5 mod 4v`; Q is `−1 mod 4v` but `8v∤Q+1` by odd u. Nor do 1 or `qQ≡1 mod 4` work. Thus some `Y<d≤√Q` dividing Q must lie in one of at most eight fixed unit classes modulo `4B` (take out the possible q, then take the complement inside Q if necessary; Q is fixed and invertible modulo `4B` since `p≡1 mod 4`). Each such d is prime to `bF`, so it costs at most `X/(Fd)+1` integers in the progression. Their total is

    ≪ (X/F)(1/Y + log X/b) + √(bX),

negligible against the sieve lower bound. This proves absence of (15). Hence arbitrary row paths can never change `A/B`, and so cannot pay since `A>1`.

Finally as long as that ratio is unchanged the current defect, coefficient and product are `5λ,bλ,λ qQ` with λ integral. For an attempted step within the H budget, if the chosen m contains any prime of `qQ` then it exceeds `5λ·bλ·(5λ+bλH)` by the lower bounds on q and Y. Thus (12) is exhaustive and the ratio stays fixed. Otherwise `m|λ`, impossible for a nonincreasing path (`λ=1`). Here `m≤H` gives `p≡1 mod m`, so `W≡−T mod m` with `T≤(m+1)/4`; this contradicts `2W<m`. Both new signs are positive as well, since m and R are at most H and their Jacobi signs at p are positive by reciprocity, while the new diagonal product is R modulo p. This proves both assertions by induction. ∎

### 7.1. A trapped output even after repairing the dyadic residue (same inputs)

**Corollary.** In another construction with `t=4` instead of 2 the same theorem holds, and its bottom is also reached by one strict signed first-row reset of [PIVOT](PIVOT.md) §7 (7) with `δ=13` from odd `u₀`, where (13) fails. This concerns the reset formula with activation by (11), **not** PIVOT's specific simultaneous rounding construction or its stronger preceding-site bound on w.

Here are the changes to the proof. Keep H and M but prescribe `p≡1 mod lcm(1,…,3H)`, `3H<L≤6H`, retaining `p≡−1 mod L` to enforce ★. Use `b=16v` and `q=13f` with f prime. Keep v's size and residues modulo M and 5, take `v≡2 mod 7, v≡7 mod 13², v≡1 mod L`, and make v divisible by all odd primes through 3H other than 5,7,13. The CRT modulus is now `(log X)^{4+o(1)}`. Require

    13f≡−1 mod 16M,   13f≡−5 mod 4v⁴,   13f≡−4v mod 5,
    f≡−1 mod 7,       13f≡−1 mod L.

As before Linnik gives a polylogarithmic f, now `f≥(4v⁴−5)/13`. Use the old lift condition on `bp+5` at f, not q: `13∥bp+5` already since `16·7+5=117`. Also impose that p be a square unit at every prime divisor ℓ of `w=(q+5)/(4v)` above 3H, avoiding `bp+5≡0 mod ℓ`. This costs at most w in the modulus and is possible since neither f nor L divides w. Run the sieve separately on any one reduced class in this union of classes. Thus `χ(w)=1`, and the same sieve applies: at 7 and L the values of `bp+5` are respectively 37 and −11 modulo those primes, both units. Take C large enough to dominate q, w and all primes of the new F. The additional possible divisors for (15) with no proper factor of Q are f and `13Q` (others are 1 mod 4); neither works modulo `4v` since `13f≡−5, 13Q≡−13`. For proper factors of Q allow sixteen classes instead of eight. In the induction the small alternative is now `m|13λ`, so `m≤13H/5<3H`, and with `λ=1` no such m is 3 mod 4.

Finally `s=(q+1)/16`, `u=(4p+w)/q` and `w≡3 mod 4`, so `u≡1 mod 4`. Take

    q₀=91u,    Q₀=f,    u₀=(f+1)/28,    s₀=(q₀+1)/4,    v₀=7,    t₀=1.

These are integral with `u₀` odd (`f≡11 mod 16`), `w₀=(13u+w)/4`, `r₀=7w`, `χ(q₀)=−1` by `χ(f)=−1` and `χ(7w)=1`. We have `5<r₀<4w₀`, `p>16r₀²`, and `13Q₀≡−1 mod 16`. Since `w₀≍p/q≫√p`, the stronger `p>16w₀²` fails: only (11) activation is used at the predecessor. Formula (14) with this δ gives precisely the trapped site: `I=u, T=4, W=w, B_new=⌈q/(4w)⌉=v`. In particular bypassing (13) need not retain any outgoing row of the first two kinds.
