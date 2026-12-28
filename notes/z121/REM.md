# REM — exact remainder descent, and the last unit

## 0. Status

Result: Both B exponents can change in a literal remainder descent for ≫ log p consecutive steps at every sufficiently large prime 1 mod 4; separately, at any fixed chain length, ending with defect 5 and excess 1 can require an unbounded change of modulus for the last step.

Label: PROVED relative to [UNWIND](../z120/UNWIND.md) §§9,12 (activation and the short quadratic twist), [EISEN](../z114/EISEN.md) §§5–6,8, the classical second derivative estimate, Erdős–Turán, PNT in fixed progressions and Dirichlet.

Scope: Pointwise signed active prefixes, not a chain to 1. The obstruction is for Type II with a bound on either terminal diagonal in terms of the small source data; the constructed primes actually have ★. No proof of ES or eventual ES.

Review: none

Triage: BARRIER-SCOPED

STATUS delta: none

|Screen|Where it enters|
|---|---|
|F1 odd squares|The signed source needs χ(q)=−1; a square has no such Jacobi sign.|
|F2 8/131, 8/241|131 is outside the geometry; the decoder at 241 would need an extra even multiplier for 8 (EISEN §6). There is no such constraint here.|
|F3 4545|Prime level for activation and for character sums. There is no implication from winding 3 to Type II at 4545.|
|F4 restricted zeros|In the last-step obstruction **all** positive exponents and both orders are tested, including composite diagonals. Neither B exponent is fixed at 1 in the general test (either restriction would reduce to ★ and fail e.g. at 409).|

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

## 2. A pointwise chain with compulsory opposite prefixes

Write `M=4^J`. At the bottom (index 0) require

    M|s,    v≡−(M−1)/3 mod M,    2Mw<q,    1<r<4w.

For `0≤j≤J` form the sites

    s_j=s/4^j,  t_j=4^j t,   w_j=4^j w,   u_j=4^j u,
    v_j=(v+(4^j−1)/3)/4^j,   r_j=r+4w(4^j−1)/3.                       (4)

The congruence gives integrality throughout, q and z are unchanged, and `v_j≤v`. In particular the site conditions persist. Since `r_j<4w_j`, each `v_j` is the **least** possible first B given `u_j`. At each j≥1,

    r_j−r_{j−1}=w_j,     ⌈w_j/r_j⌉=1,     r_j⌈w_j/r_j⌉−w_j=r_{j−1}.

Thus reading downwards gives the literal positive excess as the next defect. It changes **both** B's (`t→t/4, v→4v−1` at the current indices) and both initial slopes. These are fresh active sites at the same p, not continuations of a single word.

**Supply theorem.** Take `ε=1/100000, ρ=1/10000, Z=p^.49`, and M the largest power of four at most `p^ε`. At every sufficiently large prime `p≡1 (4)` and every prescribed bottom `1≤t≤p^ε`, there are `≫ Z p^{−ρ}/(t v M)` distinct diagonals q in `[Z,2Z]` with these J-step signed descents, `v=2M−(M−1)/3` at the bottom. They have `1<h<J₀` there: **no further decrease at fixed (q,z)**.

*Proof.* Take `s=vM n, q=4t v M n−1`, and enforce

    χ(q)=−1,       {−pt/q} ∈ (1/(4v)+p^{−ρ}, 1/(4v)+2p^{−ρ}).           (5)

Then `w/q` is this fractional part. In particular `2Mw<q`, `r≍v q p^{−ρ}`, and `h≪v q p^{−ρ}=o(w/t)` by `3ε<ρ`. Also `p>200 v² q²` eventually. This verifies (4) and the stopping assertion by (3).

For completeness the extra factor M in the progression does not cost the saving of UNWIND §12.2. With step `L=4t v M≪p^{3ε}`, work on the interval of length `≍Z/L`. Through nonzero frequencies `|k|≤p^.001`, the second derivative of `−kpt/q` has size `≍|k|pt L²/Z³`; the two normalized second derivative terms are `O(p^{−.2})`. For the quadratic twist by χ(q) cut into intervals of `N=⌊p^.29⌋` integers. The Taylor error through degree two is `O(|k|pt (LN)^3/Z⁴)≪p^{−.08}`. The character is a constant sign times a translate of χ, so the short quadratic twist bound of UNWIND §12.2 gives normalized `O(p^{−.00015})`, also at zero frequency. The final shortened block costs `O(NL/Z)`. Thus the negative subsequence has asymptotically half the terms and Erdős–Turán gives discrepancy `o(p^{−ρ})` on it. This proves the claimed supply at p.

## 3. Even excess one can require a wholly new diagonal

**Theorem.** For every fixed `J≥1` there exist arbitrarily large prime diagonals f and bottom data `q=f, s,t,v,w` of (4), fixed **before** the next cutoff. For each `H≥f` there are infinitely many primes `p≡1 (840)` with least nonresidue f such that:

* (4) is a signed active descent with the stated compulsory prefixes, ending at `r=5, ar−w=1`. Even `χ(Q)=−1` at the bottom.
* No Type II payment has **either** terminal diagonal `4ST−1` or `4IB−1` at most H, for any output exponents. Nevertheless ★ holds.

This excludes any bound on the smaller terminal diagonal depending just on the small data in (4), even allowing nonmonotone steps, both signs of intermediate lifts and unlimited changes to both B's. It does not exclude using the large data such as u or p in an unbounded reset. The proof uses the single-prime-line idea of [R17_PUSH](../z78/R17_PUSH.md) §8, but needs avoidance **inside a specified first digit**, not just positive mass somewhere on the line. Only the odd Type II diagonal test (1) is at issue; no avoidance claim for the other six ET periods.

### 3.1. Planting and reducing the exclusions

Take a prime `v>max(25,4M)` with `v≡−(M−1)/3 mod M, v≡1 mod 5`, by Dirichlet. Then `v≡3 mod 4`. Take f among the primes in the reduced progression

    f≡−1 mod lcm(16,4M),    f≡−5 mod v,    f≡1 mod 5.                 (6)

We will discard a zero proportion. Prescribe

    p≡−5/(4v) mod f,       p≡1 mod every n≤H with (n,f)=1.             (7)

The digit at f is a nonsquare: `(5/f)=1` and `(v/f)=−(f/v)=(5/v)=1`. Take `s=(f+1)/4, t=1, w=(f+5)/(4v)` and `u=(p+w)/f`. These meet §2's conditions for large f and sufficiently large p, with `w≡−1 mod 5`, so the last excess is 1. Since `qQ≡5 mod p`, both signs are negative at the bottom.

A payment at `m≤H` needs `χ(m)=−1` by (2), so `m=F z, F=f^k`, k odd positive, `(f,z)=1`. In (1) at R=1 the chosen divisor of `U²` is `a²D` with `U=abD`: reduce its ratio to U and use prime valuations. We may order `a≤b` if we test both orientations. From (7) and `4abD=m+1`, the necessary conditions are

    4Dab=F z+1,          a+b=c z,                                    (8)
    p≡−4Da² or −4Db² mod F,       A b≡B a mod f,
    (A,B)=(5,4v) or (4v,5), respectively.

Indeed the two target residues equal `−a/b,−b/a` modulo m, and p is 1 modulo z. In particular `f∤abcD`: if `f|c` then `f|(A+B)a`, impossible for large f. We also have

    E=4Dca−F>0,     b E=F a+c,     E≤F+2,      Dca≤F,                (9)

by (8) and `c≤a+b≤2b`. In particular `(E,4Dc)=1` and `E|4Da²+1` by substituting `F=4Dca−E` in `bE`. We exclude all (8), without any upper bound on z.

### 3.2. The prescribed digit at k=1

Write `f∈[X,2X]`, constants allowed to depend on v and J, and `η=1/25`. We show that only `o(X/log X)` primes in this interval satisfying (6) can have (8) at k=1.

First, if `A b=B a` then `a=A n, b=B n` since A,B are coprime. Thus `z|A+B=4v+5` by `(n,z)=1`. Also `5z≡1 mod v` by (6) and (8). Hence `(4v+5)/z≡25 mod v`, yet `z≥(v+1)/5` and this quotient is less than 25, impossible.

Otherwise write `A b−B a=j f`, `j≠0`. Then `b≫X, E≪a` by (9). Two nonzero integers divisible by f are

    4B D a²−A,             B E²−4A D c².                              (10)

The first follows by multiplying the congruence in (8) by `4Da`, the second using `E≡4Dca mod f`. The first is nonzero by coprimality. For the second, `(E,4Dc)=1` by (9), so vanishing would require `E²|A`; E is odd and A is 5 or 4v, forcing E=1 and then `A|B`, impossible.

* If `aD≤X^{1−η}`, enumerate these pairs in (10), costing `O(X^{1−η} log X)` possible f by the divisor sum and O(1) prime factors of size X per nonzero polynomially bounded integer. Otherwise `c≪X^η`. If `ED≤X^{1−2η}`, enumerate `E,D,c` in the second test at the same cost.
* Hence assume `ED>X^{1−2η}`; then `|j|≪a/E≪X^{2η}` by (9). Put `K=A a−j E`, so `K f=B a E−A c` by (9). If K=0, `E|A` by `(E,c)=1`; writing `A=C E` gives `a=C n, c=B n` and `f=4D B C n²−E`. For `A=4v`, E divides v and `f≡−E mod 4` forces E=1; this contradicts `f≡−5 mod v`. For `A=5`, E=1 gives the same contradiction and E=5 contradicts `f≡−1 mod 16`.
* If `K≠0, D>X^{10η}`, then `|K|D≪X^{1−10η}` from the formula for K and (9). Also `E|4D K²+A²` since `E|4D a²+1` by (9) and `(E,c)=1`. Enumerate `K,D,c,j` and then the divisors E, recovering a and f. This costs `O(X^{1−7η+o(1)})` by the elementary divisor bound.
* Finally `D≤X^{10η}`. For each `D,c,j`, substitution of (9) gives

      4A D c a² − (A+B+4jDc)aE + j E² = −A c.

  Put `Δ=(4jDc+B−A)²+4AB>0`, `Z=2jE−(A+B+4jDc)a`. Then `Z²−Δa²=N=−4jA c≠0`. There are `O(N² log X)` solutions in the polynomial box: if Δ is square factor N; otherwise group by `(Z,a) mod |N|`. Within a class the ratio of two `Z+a√Δ` belongs to `ℤ[√Δ]` by multiplying by the conjugate, and has norm 1. Its absolute value, if greater than 1, is at least `2+√3` by its integral half-trace. The values and their reciprocals are polynomially bounded, so there are `O(log X)` per class including signs. Since `|N|≪X^{3η}`, the total cost is `O(X^{19η} log X)`.

This proves the exclusion for almost all f in (6) by the fixed-progression PNT.

### 3.3. All higher digits at once

For odd `k≥3`, the number of oriented data (8) retaining `f∤abcD` but before the digit tests is `≪_δ F^{2/3+δ}` for every δ>0. Indeed one of `aD,ac,cD` is at most `F^{2/3}`. Each pair leaves only divisor-many choices: respectively use

    E | 4D a²+1,     E | F a+c,     E(4Dcb−F)=F²+4D c².

Each E fixes the missing coordinate by (9). Thus for `k≥5` the fraction of lifts lost **within** the digit (7) totals `≪∑_{k≥5} f^{1−k(1/3−δ)}=o(1)` with e.g. `δ=1/50`; each oriented datum specifies a single residue mod F.

At `k=3`, if any pair product is at most `f^{2−1/10}`, the same argument costs `O(f^{2−1/10+o(1)})`. Else `a,D,c≤f^{1+1/10}` by (9). For fixed a, (10)'s first congruence determines D mod f, so only `O(f^{1+2/10})` pairs `a,D` remain, before the divisor bound. These losses too are `o(f²)` among the `f²` lifts.

Consequently for any H we can fix a lift through all powers needed up to H. Append `p≡−1 mod L` at a prime `L>H`, `L≡3 mod 4`, then take arbitrarily large primes by Dirichlet. This gives ★ with outer letters `1,(p+1)/L` and multiplier `(L+1)/4`. All other requirements hold, since exchanging the tapes exchanges the two payment diagonals. ∎

**Gap.** The descent of §2 works at a prescribed prime because the supply phase forces digits **before** the minimum at fixed (q,z). The last equality requires a divisor with `4z≡−p mod m` inside `((m+1)/4)²`. Even when the next literal excess is 1, §3 shows why one must allow m to escape every bound in terms of the displayed small data, not just repair a residue modulo 4. Finding a new such m at each prime remains open.
