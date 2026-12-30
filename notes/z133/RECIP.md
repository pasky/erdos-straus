# RECIP — fixing p and moving a second prime through the root test

## §0

Result: After inserting an extra split prime m in the small part of a label, a reciprocal moment confines failure of the *pooled* root estimates to lists of `Q^{o(1)}` translations mod q on average. The lists use the roots mod m but do **not** test any root mod q. Avoidance by the actual roots is open.

Label: PROVED (list size and transfer §§1–3, elementary CRT, Fourier orthogonality and Erdős–Turán); Assessment on progress toward ES.

Scope: Prescribed sufficiently large p, not varying p or averaging over alternative discriminants. A quantitative first-extra-prime estimate **off explicit lists** on a modified label family. No bound proved on the number of q with the actual translating root on the list. This does not prove (A), (B), a new descent or ES. No adoption of any GLN clause or priority claim.

Review: none.

Triage: NULL

STATUS delta: none.

**Screens.** F1: the supply of split labels `4bs−1` for `−pg` with `g|b` fails at odd unit squares (reciprocity gives `(g/(4bs−1))=1`). The list bound itself need not. F2: the literal 4 in this interface gives no numerator-eight output, in particular none at 131,241. F3: no positivity at composite 4545. F4: no ★, López or II₁ lower bound at 409,2521,3361. The root mod q is retained also near squares. B1–6: the free m family grows, and the large counts are of *unpaid* observations; no sign or reciprocity law is asserted to give a tied divisor at p. The new thinning below concerns the auxiliary error, not the last move.

## 1. Size and arithmetic interface

Use [z132 SMOOTH](../z132/SMOOTH.md) §§1–2 and [z132 QUADRATIC](../z132/QUADRATIC.md) §1. Fix the large hard prime p, step i, `L=log p, w=log L, X=p^.05`, squarefree `g|D`, `F_g(c)=c²+4pg`. Set

    T = exp(L exp(−.9 w^.98)),    Y = exp(L exp(−.8 w^.98)).

Add exactly one auxiliary prime `Y<m≤Y²` to each profiled part P, so that the full label is `m P q=4bs−1` with **q still prime**. The m must split for `−pg`. Restrict q to dyads `Q<q≤2Q` with `Q=p^{.05+o(1)}`, and m to dyads `M<m≤2M` intersecting this range. In applications `M Q ≍_r X S/P`, where S is the multiplier dyad. Enlarging the final z132 tests by such dyads must be done before taking a signed expansion. For one or several tags with the **same m**, each allowed progression test now has the form

    m q ≡ v  (K),      E | c,     m q W | F_g(c),     0<c≤2X.          (1)

Indeed `P_a m q≡−1 mod 4Ds_a` and the incoming polynomial marks involve only `m q` through `(P_a m q+1)²+64pf s_a²`. As there, W is the product P or PU for a single tag, or the lcm of the P's for a crowd, not including m. Both `K` and `A=EW` are ≤T by the `O(w^{1.1})` factors of log size `≤L exp(−w^.98)` and smaller bank and multiplier costs. This includes shared primes of U and K. The q range here is **not** the lower cutoff `X/T` of SMOOTH (Q).

Before counting anything, a success in the actual intervals and with the required label identity gives the same lift as SMOOTH §7. Write `a=bs, u=(a/g)c, k=(p+4gu²)/(4a−1)`. It is integral by `4a≡1 (4a−1)` and (1); `k≡3 (4)`, `0<k<p`. Then `x=(p+k)/4=aV`, `(4a−1)V=p+(a/g)c²`, `(V,c)=1`, so the Type II lift has credit `a` paying all of b, and debt c. When `b∈V_{i−1}, c∈V_i`, these are a strict decrease and an unrestricted minimum at k relative to [z129 CHARGE](../z129/CHARGE.md) §3: `x/k≤p^{.05+o(1)}, gu²≤p^{.2+o(1)}, c>1`, so the left sides in its (2) are `≤p^{.70+o(1)}` against `k≥p^{.95−o(1)}`. This does not retain previous credit or require an earlier paid slot. The enlarged observation (1) by itself does not impose all the requirements on b and c.

## 2. Reciprocal list theorem

Write `e_d(x)=exp(2πi x/d)`, bars denoting inverses at the indicated modulus; take the factor at modulus one to be 1. At each q allow **all** `A,K≤T`, any classes y mod A and v mod K. For a translation `z mod q`, count over the indicated m-dyad with `m q≡v (K)`, and over `r²≡−4pg (m)`, the positive c up to `2X` with

    c≡z (q),   c≡y (A),   c≡r (m).

Call this number `N_q(z)`, retaining the implicit parameters. Assume `2X≤q A M`, as automatically holds for (1) since `q A M/X ≫_r S`. For fixed g there are lists `𝔈_q⊂ℤ/q` such that

    ∑_{q prime in dyad} |𝔈_q| ≤ Q exp(O(L exp(−.1 w^.98))) = Q^{1+o(1)},           (2)
    z∉𝔈_q  ⇒  N_q(z) = ∑_{m in test} 2X ρ_g(m)/(q A m) + O(M T^−110).             (3)

Here and below `m in test` includes primality, the indicated range, and the progression; `ρ_g` counts roots. Lists can be simultaneous in all the m-dyads. Their definition needs p only for the size parameters and for the roots at m, **not** for its residue at q. In particular for any fixed ε>0 all but `O(Q^{1−ε/2})` primes of the dyad have `|𝔈_q|≤Q^ε`. At a typical q this reduces a space of q possible translations to a subpower list, but there are just two *actual* translations at a splitting q.

**Proof.** By CRT the phase of a representative divided by `qAm` has exponential at frequency h

    e_q(h z overline{A m}) · e_A(h y overline{q m}) · e_m(h r overline{q A}).      (4)

After summing over r and inserting the m-mask, the last two factors form coefficients `b_{qm}` with `|b_{qm}|≤2`. The only z-dependence is now a reciprocal frequency in m modulo the prime q. This is the finite additive reciprocity step, not an independence assertion on the two roots. We bound large values uniformly even with q-dependent coefficients.

Take `1≤h≤T^260`, `k=⌈log Q/log M⌉`, and any initial segment I of the m-dyad. Form the sum of `b_{qm} e_q(h z overline{A m})` on I. Expanding its `2k`-th absolute moment over z forces

    ∑_{j=1}^k 1/m_j − ∑_{j=k+1}^{2k} 1/m_j ≡ 0  (q).                           (5)

Here `q>h,A,2M`. If the rational sum is zero then the two prime multisets agree: clear the product of **distinct** primes and reduce modulo each, using `k<M`. Thus at most `k! (2M)^k` tuples are diagonal. Otherwise the numerator after clearing is nonzero of size `≤2k(2M)^{2k}` and is divisible by only `O(1)` primes of this dyad, since `k log M≤log Q+log M`. Orthogonality thus bounds the summed moment over q and z by

    ≪ Q 4^k [ Q k! (2M)^k + (2M)^{2k} ].                                      (6)

This also works for the **maximum over I**, with a factor `(C log(2M))^{2k}`. Pad the integer interval by zeroes to a power of two, dominate a prefix by the sum of at most `O(log(2M))` binary blocks and use Hölder. At each block size sum the expanded absolute tuple costs over the disjoint blocks before applying the same diagonal and nonzero-numerator bounds: a tuple is charged at most once at that size.

Put z on the list if any prefix sum for any of the stated parameters has absolute value `> M T^−260`. Markov, `M^k≥Q` and a union over `≤T^{265}` parameter choices per m-dyad give (2): the log cost beyond Q is

    O(k(log T + log(2k) + log log(3M))) = O(L exp(−.1 w^.98)).

The `O(L)` choices of M are harmless. This estimate sums over actual prime denominators, not all residues of p.

For (3) the required interval on the circle at m is `(0,δ_m]`, `δ_m=2X/(qAm)≤1`. Round these lengths up and down to multiples of `1/⌈T^115⌉`. They are monotone in m, so this gives `O(T^115)` subintervals of the m-dyad. On each, ordinary Erdős–Turán with the two fixed rounded intervals and cutoff `⌊T^260⌋` costs the number of orientations divided by the cutoff, plus `O(M T^−260 log T)` by taking differences of prefixes. The summed cost is `O(M T^−140)`, and the mesh error `O(M T^−115)` gives (3). ∎

## 3. First-extra-prime transfer

Here is the remaining incidence test, **not proved**:

    #{Q<q≤2Q prime : some z∈𝔈_q satisfies z²≡−4pg (q)}  ≤ Q T^−120.            (RL)

Use the same g and lists in §2. For `W=P,PU` or a crowded lcm, take `y` through the `WΛ(W)` compatible classes mod `A=EW`, `z` through the roots mod q, and m as in (1). Under (RL) the resulting count summed over m,q is

    WΛ(W) ∑_{q,m in test} 2X ρ_g(m)ρ_g(q)/(q E W m) + O(Q M T^−100).           (7)

Indeed `δ_m<1` in this range, so for each y and q even a failed test costs `O(M)` on counting all orientations. There are `≤T` choices of y. This uses the actual root before any model replacement. For the comparison between `PU` and P, keep the same mask on m,q. The main terms in (7) are in ratio `Λ(U)` identically, even for marked primes shared with K. At `Q M≍_r XS/P`, `W≤T`, `K≤T`, the absolute error is `≪X T^−98`, smaller than `exp(−w^.99) X Λ(W)/(E L φ(K) log M)` for nonzero density. This applies to one extra medium prime or the entire allowed product of them. There is no claim of an individual estimate for each m.

For a crowd, at fixed `(c,q)` at most `log F_g(c)/log Y ≪ exp(.8w^.98)` choices of the new m can occur. Thus one may group the tags by the same m before counting high multiplicities; passage from support on `(c,q,m)` to support on c loses only `exp(O(w^.98))` since there are also `O(1)` choices of q. At this stage no analytic statement about forward supply of the modified labels or about a full induction is used.
