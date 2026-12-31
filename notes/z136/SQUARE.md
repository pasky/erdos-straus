# SQUARE — what has to be released in a static projection

## §0

Result: Retaining a large complementary divisor in **any** in-range p-free slot forces a simple static class, except on the explicit set in §1. The proof uses a small integer remainder on the Type I branch, not just its congruence.

Label: PROVED §1 relative only to the elementary divisor bound (the finite guard is elementary).

Scope: At prescribed primes for the finite test; the exceptional-set upper bound tests a method, **not** a prescribed-prime ES supply. No priority claim.

Review: none.

Triage: BARRIER-SCOPED.

STATUS delta: none.

**Actual exit.** At prime `p≡1 (8)`, fix `s≡3 (4)`, `0<s<p`, `C=(s+1)/4`. Put `a` equal to the least positive representative of `−p/4 mod s`; a positive `a′≡a mod s` with `a′|C²` pays the slot `pC` (face S). Indeed `w=pC/a′` satisfies `w≡−1 mod s`, and its reduced numerator times denominator divides `pC`. The other denominators are `pC(1+w)/s,pC(1+1/w)/s`. At a prime `q` with `q⁴|C` this pays a repeated q as in [RECUR](../z135/RECUR.md) §0: orient w or its reciprocal with `l=ν_q(w)≥0`; reserve `q²/w` and two copies of q cost `2+|2−l|≤ν_q(C)` there, unchanged valuations elsewhere. No requirement of a restricted type of the other denominators. Conversely a payment at `pC` gives such an `a′`: the reduced ratio `u/v` of the other denominators satisfies `uv|pC`, `s|u+v` by clearing. Without p, `u+v≤C+1<s`, so orient with p upstairs and write it as `pC/a′`; then `a′|C²`.

Screens: F1, a static hit requires `(p/s)=−1` by Jacobi reciprocity (`(r/s)=1` for every prime `r|C`, also at 2); impossible at unit squares. No assertion for scaled solutions. F2, the budget `4C=s+1` is used exactly; no divisibility by 8 inferred, including at 241 and 131. F3, the indivisible p-letter and coprimalities use primality, with no inference at 4545. F4, no universal single line, type or field at 409, 2521 or 3361. Bounds over primes below are upper bounds for the reach of a construction, never a proof of supply at one p.

## 1. Keeping the large cofactor at X

Use `X<p≤2X`, `1≤T,W≤2X`, `TW<X`, `K≥1` fixed. Take **any**

    p+V=S m,       0<V≤W even,       1≤S≤T.

A payment is an ordinary positive solution containing a slot `p/4<x≤Kp`, `p∤x`, `m|x`. Then off a set of

    ≪_K X^o(1) (T²W + T^(7/2) W² / √X + T⁴W³ / X)                  (1)

primes, **all** such payments are Type II and the set of possible x is exactly

    x=(S′+1)(p+V)/(4S′),         S′|S,       S′≡−1 mod 4V.           (2)

In particular (1) saves a power at `T=W=X^(3/11−ε)`, or `T=X^(3/7−ε), W=X^o(1)`, with fixed sufficiently small `ε>0`. Compare [OPPOSITE](../z134/OPPOSITE.md) §§1–2: its pointwise subpower-V cofactor theorem has `T≤p^(1/5−ε)` and an inverse also for unpaying lifts; the wider statement here concerns **payments only and allows exceptions**. At a prescribed prime the same necessity below holds for each x under the guard `m>20 V² H⁴` in normalized notation, or one must check the explicit residual alternatives. This is not a conclusion for other slots merely sharing factors with m.

**Proof.** Sufficiency of (2) is elementary. Write `S′=4G V−1`, `m′=(p+V)/S′`. Then `x=G V m′`, `4x−p=V+m′`, so the other slots `pG V,pG m′` pay. Here `S′≥7`, `V<p`, `m′<p`, `V G<p` and `x<p` (or check directly in (2)).

For necessity put `H=x/m≤KS`, `n=4H−S`, `k=4x−p=n m+V`. Both m and S are odd and `m>V`, so `n≥1`. Divide n,S,H by `gcd(n,S)=gcd(H,S)` and multiply m by that gcd; from now on use the normalized letters. Thus `S=4H−n`, `(n,S)=1`, `H≤KT`, `m>X/T`. The new S is the prospective S′. As in §0 a reduced ratio at the remaining two slots has product dividing `px` and sum divisible by k. There are exactly the following two tests according as p is unused or used, since `(k,px)=1`:

* II: `x=A U B`, `U≤B`, `U+B=j k`;
* I: `x=G d v`, `(d,v)=1`, `p d+v=i k`.

The factors, quotients i,j are positive integers. In II, `B≥j k/2` gives `A U j n≤2H` and

    m(H−A U j n)=A U(j V−U).                                    (3)

A nonzero left side determines m given H,V and the factorization of `A U j n≤2H`, costing `≪_K T² W X^o(1)` primes. It requires `m≤2HV+4H²`. Otherwise `U=j V`, `B=j n m`, with `(U,B)=1` by reduction. Hence `j=1`; also `n|H` and `n|S` so `n=1`, `V|H`, as in (2).

In I define the **signed** integer `j=S d−n i`. We have

    j k=4VH d−n v.                                               (4)

If `j=0`, then `n|d` since `(S,n)=1`, and `d|n` since `(d,v)=1`. Thus `d=n`, `v=4VH`, `m=4nG V`, impossible by parity. If `j=−u<0`, multiplying (4) by `Gd` gives

    n m(H−G d u)=G d V(4H d+u).

Thus `G d u<H`. Fix H,V and a factorization of an integer `<H` as `G d u`, then take n among the divisors of the right side, recovering m,S,p. This costs `≪_K T² W X^o(1)` primes, and requires `m≤V(4H³+H)`.

Finally let `j>0`. Multiplying (4) by `Gv` gives

    r=4VH²−nGvj>0,     m r=Gv(nv+Vj),     r d=H(nv+Vj).

In particular

    r | VH(4H²+G j²),         1≤r≤(16 V² H⁴/(G j²) + 4 V² H²)/(n m).    (5)

The divisibility follows on multiplying `rd` by `G j` and using `nGvj=4VH²−r`; the inequality uses this last product bound twice. This finishes the finite guard. For fixed H,V split at `Z=W T^(5/2)/√X`. If `G j²≤Z`, choose this integer and its factorization, then r by (5); the factorization of `4VH²−r` gives n,v and hence m,S,p. The count is `≪_K Z X^o(1)` (zero if `Z<1`). If `G j²>Z`, the upper bound in (5) gives

    r ≪_K W² T⁵/(XZ) + W² T³/X = Z + W² T³/X.

Choose r, then factor `4VH²−r=nGvj`, again recovering p. All integers being factored are polynomially bounded in X. Summing over `≪_K TW` choices of H,V proves (1). ∎

For [RECUR](../z135/RECUR.md) (2)–(3) take `V=4q²E`, `S=s`, `H=(s+E)/4`. Here `n=E`, `(s,E)=1`, so nothing normalizes away. At that projected X even **unrestricted** payment therefore requires `E=1` and `4q²|H` off (1); the latter is automatic at `E=1` with RECUR's `16q^b|s+1`. At other multiples of m, (2) implies payment on S at `S′` with first representative `V/4`: `4V|S′+1` is even stronger than funding its square-root kernel. These deductions only use the displayed arithmetic and sizes, not RECUR's analytic supply.
