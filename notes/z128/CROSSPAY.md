# CROSSPAY — spend a signed square residue, not the failed square

## §0

Result: An exact test on the old level and its common inverse residue can turn failed Type II starts into Type I triples at **different** additive levels, without factoring the new budgets.

Label: §1 PROVED, elementary; see also [SIGNED §1](../z127/SIGNED.md), [LIFT §2](../z127/LIFT.md) and [REMDESC §1](../z116/REMDESC.md) for the payment and state dictionaries.

Scope: Sufficient condition at one prime. No assertion that the condition holds somewhere for each prime; no ES or large-prime proof.

Review: none.

Triage: NULL for master promotion (pointwise mechanism with a remaining incidence condition).

STATUS delta: none.

| Screen | Check |
|---|---|
| F1 odd square | A unit II start at an odd square p is impossible: each prime of X has Jacobi sign + at k by reciprocity from `4X=p+k`, including 2 by `k≡7 (8)` if it occurs. But `X/G≡−u²` has sign −. Not about scaled triples. |
| F2 numerator eight | The transfer uses the actual factor 4 in `nk−1=4m`, `nf−1=4kQ` and `4X=p+k`. It does not impose an extra factor of two. No implication for 8/131, 8/241 or C-even zeros. |
| F3 composites | The exhaustive payment dichotomy uses prime p; no prediction for II at 4545. |
| F4 restricted | No assumption of ★, López or a fixed-gcd solution, in particular none at 3361 or 2521. |

## 1. The transfer at a prescribed prime

Take a prime `p≡1 (4)`, `3≤k<p`, `k≡3 (4)`, `X=(p+k)/4`. Suppose `G|X` is squarefree and `u` is **any** root of `4G u²≡−p mod k` (as in [BANK §8](../z127/BANK.md)). Paying II with this lift requires `u|X/G` for positive u. Instead choose **any** `a|X/G`, not necessarily a divisor of u. Put

    Q=G a²,   R≡(u/a)² mod k,   f=k+4QR,   N=X+QR.                  (1)

Allow either sign of R, requiring `f>0`. All divisions modulo k are by units. In particular `Q|X²` and `k|N` since `QR≡−X`. As `Ga|N`, we already have `kGa|N`. Thus the new owner `D=kQ` is fully funded: `D|N²`.

**Test.** For any positive `n≡3 (4)` with `pn≡−1 mod k`, put `m=(nk−1)/4`. If

    Q | m,           4kQ ≡ −1 mod n,                                (2)

then one of the two representatives `−k<R<k` in (1) gives a genuine Type I solution containing N. The test only uses the old factors and n. In fact take

    R = (k−m/Q)/n,          f=(4kQ+1)/n.                            (3)

Conversely a payment on this owner, i.e. `f|4kQ+1`, yields exactly (2)–(3) with this quotient n. The **same n** may work at many different Q. Equivalently, if the owner can vary, try the divisors `Q|gcd(X²,m)` at `−1/(4k) mod n` (retaining only the G with a root if a II start is required). This is still a tied class condition; `Q|X²` is equivalent to `Ga|X` on writing Q uniquely in this way.

**Proof.** From (2), `m≡kQ mod n` and `(Q,n)=1`, giving integral R. We have `k+4QR=(4kQ+1)/n` and `QR≡−1/(4n)≡−X mod k`, proving (1). In particular R is nonzero and `R=k/n−k/(4Q)+1/(4Qn)` has absolute value less than k. Conversely `nf=4kQ+1` gives `n≡3 (4)`, `pn≡−1 mod k`, `m=Q(k−nR)`. Hence the case `R>0` uses the unique n below k in its residue class, if it exists. Negative R can use the same n. No sign has been changed on a denominator.

For the promised payment put `d=kG`, `c=N/(da)`, `b=nc−a`. Then

    4dab=n(p+f)−4kQ=pn+1,          a+b=nc.

Thus b is positive and `N=dac, dbc, pdab` solve `4/p` by substitution. They are Type I since `p∤dab` and `p∤c` (otherwise all three denominators would be multiples of p, impossible). The multiple of p is **always** `p(pn+1)/4`. The inverse label n here is not the old II level k. If `n<k`, a negative displacement requires `4Q<n` and there is at most one such Q by (2). ∎

For comparison the direct Type I test at X with this same n asks for `m|X²`: indeed `nk=4m+1` and the candidate owner is m. The point of (2) is to spend only a **funded divisor** Q of a failed m, multiplying by the old level k at the new slot. It need not obtain a new funded factor from a different shift by assumption.
