# CROSS — what survives in a Type II → I switch?

## §0

Result: At the HUB arrivals a Type I payment covering the preceding debt can keep at most `p^(.86+o(1))` of the old uncredited `v=p^(.95+o(1))` as a common divisor with its **entire new direct denominator**, or `p^(2/3+o(1))` with its new uncredited factor. A strict debt drop instead of payment still costs a power in each bound.

Label: PROVED elementary (§§1–2, application uses only the displayed parameter ranges in [HUB](../z132/HUB.md) §§1,5, not a population lower bound).

Scope: At each prescribed prime `p≡1 (4)`, both types use the direct-level convention below. The switch can release old credit and replace every denominator. No bound on a switch with small overlap and no ES conclusion. No claim about the other, possibly nondirect, denominator of a Type I payment unless explicitly indicated.

Review: none

Triage: BARRIER-SCOPED (cofactor recycling; compare [FREE](../z131/FREE.md) §§1–4, which bounds common divisors of **levels**, not these denominators).

STATUS delta: none

|Screen|Where|
|---|---|
|F1 odd squares|No launch split prime `3 mod 4` for `−p` at an odd unit square. No positivity via the elementary bounds.|
|F2 numerator eight|The numerator 4 occurs in the levels, labels and split; no analogous payment for `8/131,8/241` is asserted.|
|F3 composites|Primality is used for the unit and type tests; no prediction for 4545.|
|F4 restricted|Neither ★ nor the López or single-field lines are inferred, including at 409,2521,3361.|

There is no averaging, also near squares. The intended new step would be a forced *actual* complementary divisor paying at a second level. The bounds instead restrict which part of the old factorization can supply one.

## 1. Interface at fixed p

All parameters positive integers. A direct level `k≡3 mod 4`, `0<k<p`, has `x=(p+k)/4`. Use [CHARGE](../z129/CHARGE.md) §1 with `x=Gdv, u=d y, (v,y)=1`, credit `Gd`, debt y. For the input Type II lift, `k|p+4Gu²` is equivalent to `k|v+d y²` by `p≡4x mod k` and `(k,xp)=1`. Write

    S=d y²,    k h=v+S,    n=4Gd h−1,    n v=h p+S.                   (1)

Take **any** other direct level `q`, `X=(p+q)/4=F i b`, root `i z`, `(b,z)=1`, of Type I: `q|1+4F i² z²`. Then `q|b+p i z²`, so

    q j=b+p i z²,    L=(1+4F i² z²)/q,    i z²+j=b L,
    p L+1=4F i j,     credit F i,          debt z.                      (2)

These are equalities, by substitution. At `z=1`, the paid denominators are `F i b, F j b, p F i j` and the opposite orientation swaps i and j, leaving b unchanged. Equivalently, on the primary `L` the split uses the **exact** complementary pair `i,j` of `(pL+1)/(4F)`, with `i+j=b L`. Conversely those data with `4F i b−p` direct give (2) at `z=1`. In fact any Type I payment has a direct orientation: writing the denominators as `X,Z,pD` with `p∤XZ`, the equation gives `4D=pL+1` and `1/X+1/Z=L/D`; sorting `X≤Z` gives `X≤2D/L=p/2+1/(2L)` with `L≡3 mod 4`, hence `X<p/2`. Reduce `X/Z=i/j` with `(i,j)=1`. From `D(i+j)=L i j (X/i)`, `ij|D`, so `D=F i j` and `X=F i b` with `i+j=b L`. No character bit gives the pair. For an alternative test at a fixed `q,X` see [CRTWIND](../z115/CRTWIND.md) §1: here the exact divisor `F i²` of `X²` has complement `F b²`, since `qL−1=4F i²`. Only `F i`, not all of X, is credited in (2).

## 2. A two-sided overlap bound

Suppose `S>h` and `y>1` in (1). In (2) require `y|F i`, but **no** retention of `Gd`, minimality or price bound. Let

    A=(v,X),      B=(v,b)=(A,b),       R=A/B.

Then

    B³ ≤ max(S³, 2 h p² z²),       A⁵ ≤ 8 h³ S² p⁴ z⁴.                (3)

In fact the estimates need only `h q≠S`, in place of `y|F i`: coverage implies `(q,y)=1` and thus this inequality since `y|S` and `(h,y)=1` by (1). The latter coprimality follows from `(v,y)=1`.

**Proof.** From (1), `A|h q−S`. If `h q<S` then `B≤A≤S`; (3) follows from `S=kh−v<hp`.

Otherwise set `r=(h q−S)/A>0`. From (2) and `X<p/2`,

    F b² q L = F b²+4X² z² ≤ 2p² z².

Thus `r A F b² L≤2h p² z²`, proving the B bound. To retain part of v in **any** factor of X, not just b, use the other orientation in (2): `R|F i`, so `R|p L+1`. Since `R|hp+S`, we obtain two positive integers

    I=F i/R,     Z=(S L−h)/R.

Eliminate q using `(S+r A)L=h(1+4F i² z²)` and `A=B R`:

    R (4h S I² z²−F r B Z) = F (S Z+r h B).                          (4)

In particular the coefficient on the left cannot vanish. Put `U=2h S p² z²/A²`. Since `Z≤S L/R` the size bound gives `r F B Z≤U` (use `B²≤b²`). Hence

    A ≤ F B (S Z+r h B) ≤ S U + h U² ≤ 2h U²,

because `U≥S`. This proves (3). ∎

**Application.** Either the second or the third displayed lift of [HUB](../z132/HUB.md) §§1,5 has `h=1`, `G=p^o(1)`, `d,y=p^(.05+o(1))`, `v=p^(.95+o(1))`, `S=p^(.15+o(1))`; this follows from `n=4Gd−1` and (1). In particular all side conditions above hold eventually. At every such input (3) gives the §0 payment bounds, and `A≤p^(.90+o(1)), B≤p^(.70+o(1))` even for `z≤y`. This is uniform in the post-arrival choices of (2) and does not infer a scarce success merely by comparing populations. A proposed switch using the same uncredited factor v as b cannot do it; letting b change but carrying v into the **credited** part is not enough either. Even carrying the old second denominator `pGdh` into a Type I payment is impossible when `n<p`, since it would require `p|n` by (2). Nothing here limits routes with small A.
