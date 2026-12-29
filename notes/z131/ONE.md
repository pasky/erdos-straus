# ONE — locking the other type with a small rational residue

## §0

Result: An elementary Type I lock at a large direct level gives the **unrestricted** minimum and excludes Type II ties (§1); two strict whole-debt drops ending there on a worked example (§2).

Label: PROVED relative to [z129 CHARGE](../z129/CHARGE.md) §3 for the Type II steps and elementary arithmetic. The Type I lock adapts that proof, but is proved here.

Scope: At each selected level the minimum ranges over both types, all credits and all lifts. Not a minimum over levels or a compactness assertion. The example is not an asymptotic supply theorem. No ES proof or disproof.

Review: none.

Triage: NULL (partial transfer).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split Type II launch prime 3 mod 4 for a unit square. No exit asserted from a lock.|
|F2 numerator eight|The numerator 4 enters the lifts and complementary labels; no even-factor condition, numerator-eight exit or conclusion at 131,241.|
|F3 composites|Prime p throughout; no extension to 4545.|
|F4 restricted|Not even an integral triple, much less ★, López or II₁. No restricted prediction at 409,2521,3361.|

The lock uses the actual divisors of one x at fixed p including near squares. It neither finds an ES divisor in a moving class nor infers one from parity. The final tied divisor problem remains.

## 1. An unrestricted Type I lock

Fix a prime `p≡1 (4)`. At a direct `k≡3 (4)`, `0<k<p`, set `x=(p+k)/4`. Minimize the debt over

    T=1 (I) or p (II),     G|x,   u>0,    k|T+4Gu²,
    D=(u,x/G),   credit GD,   debt h=u/D.

All coordinates are positive integers. Debt 1 suffices for ES as in [z128 SWAP](../z128/SWAP.md) §1. Credit is for the exhibited lift, not every minimizer.

**Theorem.** Suppose `d y|x`, y odd, `H>1`, `(H,x)=1`, and

    q=d H²,       k | p q+y,
    1+16q³ x² H²/k² + y < k,
    16q² y² H⁴ x²/k² + y² H² < k.                                 (1)

Then `G=x/(d y), u=d H` gives a Type I lift of credit `x/y`, attaining the unrestricted minimum H. Every minimizer is Type I. In particular these conditions are automatic **as to the size inequalities only** if `d,y,H,x/k≤p^.05` and p is sufficiently large.

**Proof.** Multiplication of `1+4Gu²` by y gives `y+p q` modulo k, and `(x,k)=1`. Also `D=d` for this lift. For a competitor with debt `h≤H` write `x=G D V, u=D h`, reusing G now for the competing coefficient. Multiplication by V shows

    I: k | q V−y D h²,           II: k | V+D h²,                     (2)

using `p q≡−y (k)` in I. Equality `qV=yD h²` in I forces `H²|h²` since `yD` is coprime to H, so it only gives ties. Otherwise either `V≥k/(2q)` or `D≥k/(2y H²)`.

In the first case `4Gu²=4xD h²/V ≤16q²x²H²/k²`, excluding I by size. In II use `k|4qGu²−y`; by (1) equality is required, impossible by oddness of y.

In the other case `G V²=xV/D ≤4y² H⁴ x²/k²`. Multiplying (2) by `4qGV` yields

    I: k | 4q² G V² + y² h²,      II: k | 4q G V² − y h².

Again (1) excludes I. In II equality implies `H²|h²`, hence `h=H`, giving `4d G V²=y`, impossible. Finally the size check follows from `q≤p^.15`, `k≥p^.95/4` and left sides `O(p^.7)`. ∎

Unlike CHARGE §3, the numerator in the small rational residue `−p≡y/q (k)` is not a multiple of the square of the debt. The **denominator** contains this square, with H absent from x. The coefficient, not the root, now holds most of x. In the case `d=y=1` the credit is all of x, so this configuration can absorb any of its divisors.

## 2. A two-drop check

Use the prime from [z130 FAN](../z130/FAN.md) §4:

    p = 61160948997075243844593554620623245978519108195450881.

For replay `840·2^140|p−1`, `11^((p−1)/2)≡−1 (p)` and `p<2^280`, proving primality by the order at any prime divisor. Take

    k₀=(p+4·26²)/163,   k₁=(p+4·26²·22²)/103,   k₂=(p·13²+1)/470.

All are integral direct levels. At `k₀,k₁` use II with `G=1`, `u=26,26·22` respectively. The two gcds are 1 and 26; substitution in CHARGE §3 (2) with `R=u², W=26,22` gives the two locks. At `k₂` use (1) with `d=y=1, H=13`:

    x₂ = 20788216175069723838667702873711837329932824540900592,
    22|x₂,     (13,x₂)=1.

Both size inequalities follow directly. Thus the (credit, minimum debt) pairs are `(1,26)→(26,22)→(x₂,13)`. The preceding debt enters the next credit in full on both steps. No earlier credit retention is required.
