# PRIMITIVE — many square multipliers, without losing the credit

## §0

Result: A short list of CRT orientation switches, together with a bank of square multipliers, covers short intervals even requiring coprimality for the unrestricted lock (§1).

Label: §1 PROVED (elementary, relative to [CHARGE](../z129/CHARGE.md) §3 only for the lock interpretation).

Scope: A spacing input, not a way to force splitting at a prescribed label. No ES conclusion.

Review: none.

Triage: NULL (partial descent input).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The spacing lemma itself does not distinguish squares. The required negative unit bit in its intended use would be impossible at a square.|
|F2 numerator eight|The lift uses the square 4 and `4bs−1`; no even-factor condition or claim at 131,241.|
|F3 composites|Primality in the gcds and locks; no prediction at 4545.|
|F4 restricted|Not a result on an integral triple, much less ★, López or II₁ at 409,2521,3361.|

All sampling holds p fixed, including near squares. The large counts concern unpaid states; the last tied divisor is not inferred.

## 1. Primitive arcs

Let `T=exp(Z)` with Z sufficiently large, and D the product of `⌈10000 Z⌉` distinct primes in `(Z²⁰,2Z²⁰]`. Write `𝕋=ℝ/ℤ`. Take

    K ≥ 10⁵ log Z,       r_i ≥ exp(Z(log Z)³),     1≤i≤K,

and independent shifts `U_i` uniform on the nonzero fractions of respective denominators `r_i` (primes). Fix any integer `1≤M≤T` and integer `0≤e<M`.

**Lemma.** Except with probability `≤T^(−300)`, for **every** `x∈ℝ` and every open interval I of length `≥T^(−8)` contained in `[0,2]`, there are i, `a|D`, `(a,M)=1`, and integer j such that

    a(x+U_i)−j ∈ I,           (Mj+e,a)=1.                           (1)

Representatives of shifts or translations may be changed freely since the resulting change in j is a multiple of a. Only the K single switches are needed, not their subset sums.

**Proof.** Discard primes dividing M (`≤Z/(20 log Z)` of them). Put `m=⌈4000 Z⌉`, take m disjoint pairs of remaining primes, and form a by choosing one prime of each pair. Restrict to a family 𝒜 of at least `T^500` choices differing pairwise in at least `m/4` positions. Indeed greedy deletion of Hamming balls costs at most `(4/3)^m 3^(m/4)` per choice by weighting the binomial sum with `3^(−j)`. Here `4000(log 2−log(4/3)−(log 3)/4)>500`.

Fix any interval J of length `λ=T^(−10)`. For uniform `t∈𝕋`, the event `E_a` that `at−j∈J` with `(Mj+e,a)=1` has measure `λφ(a)/a≥λ/2`, since `m/Z²⁰=o(1)`. To bound covariance for two different a and b, expand by Möbius on `d|a, f|b`. At d the test on j fixes one residue `j_d mod d`; the resulting condition is

    (a/d)t ∈ (J+j_d)/d   mod 1.

Likewise at f. For integers `A=a/d, B=b/f`, the overlap of these two circle tests differs from the product of their measures by at most

    2 (λ/f) (A,B)/B ≤ 2λ (a,b)/b.

In fact condition on `Bt mod 1` in its arc; `At mod 1` then runs on a translated uniform grid of order `B/(A,B)`. Summing the error gives covariance in absolute value at most `2λ 4^m Z^(−20m/4)` by the code distance. Thus the complement of `⋃ E_a` has measure at most `T^(−400)` by the second moment (divide the variance by `(|𝒜|λ/2)²`). This step would not follow by discarding nonprimitive j at total cost `O(m/Z²⁰)`.

The union has at most `O(D²)` components. Hence for any fixed x the miss probability with `t=x+U_i` is `≤T^(−200)` by the grid count since `log D≤220000 Z log Z` and `r_i≥exp(Z(log Z)³)`. Use a circle grid for x of mesh at most `λ/(10D)` with `O(D/λ)` points, and test the intervals `(hλ,(h+1)λ)⊂[0,2]` for integral h. Every I in the statement contains one such interval with margin `≥λ`. Perturbing x from the nearest grid point changes the left side in (1) by at most `λ/10`, after changing j by a multiple of a if necessary. Independence and the union bound give total failure probability `O(D λ^(−2) T^(−200K))≤T^(−300)`. ∎

**Use.** Let p be prime in the six Mordell classes, `F=bs`, `n=4F−1`, `(M,n)=1`, `g D²|F` with g squarefree. Suppose `−4pg` is a unit square modulo n and `r_i` distinct primes dividing n just once. Choose one root z with fixed local orientations, and switch its sign separately at each `r_i`. For `x=[M⁻¹z]_n/n`, these switches add

    U_i = [−2z_i M⁻¹ (n/r_i)⁻¹]_{r_i}/r_i                            (2)

on the circle, where brackets denote least residues and `z_i=z mod r_i`. In a complete CRT model with independent uniform unit digits `n/r_i mod r_i` these shifts have exactly the lemma's law when the local roots are fixed; x need **not** be independent. Fix a desired class v mod M and take `−e n≡v mod M`, `0≤e<M`. For an open interval `I₀⊂(1,b)` of length `≥Mn T^(−8)`, apply (1) to `I=e/M+I₀/(Mn)` using the actual e. It suffices that the lemma's conclusion holds for all e, at a union cost M. Taking representatives with `n(x+U_i)` integral gives

    c=Ma n(x+U_i)−(Mj+e)n ∈ I₀,      c≡v mod M,
    c²≡−4pg a² mod n,                (c,a)=1.

The last gcd uses `(n,a)=1`. Take `G=g a²`, `d=F/G`, `u=d c`, `k=(p+4Gu²)/n`. Then `4F≡1 mod n` gives integrality, and `x_k=(p+k)/4=F V` with `nV=p+d c²`. If `F,c≤p^(.05+o(1))`, then `0<k<p`, `k≡3 mod 4`, `(c,V)=1`. The displayed Type II lift has exact credit F and debt c. In its squarefree reduction `(g,a u)`, the gcd `(a u,x_k/g)=a d(c,aV)=a d`, so the debt is unchanged. This is the reason for requiring primitive arcs. [CHARGE](../z129/CHARGE.md) §3 (2) applies with `R=Gu²≤p^(.2+o(1))`, `x_k/k≤p^(.05+o(1))`, `k≥p^(.95−o(1))`, debt `≤p^(.05+o(1))`; both left sides are `≤p^(.7+o(1))`. Thus c is the unrestricted minimum and the **displayed**, not necessarily reduced, lift pays b.
