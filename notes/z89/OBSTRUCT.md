## §0
Result: Mixed incidences force four simultaneous exclusions from the divisors of (p−1)/4; from the least 3 mod 4 nonresidue q one can always force a coupled negative pair with defect <8q², not necessarily a payable incidence. Label: PROVED (elementary and quadratic reciprocity); EVIDENCE (finite tests)
Scope: Necessary consequences of a hypothetical prime failure; neither a global obstruction at an actual prime nor a proof of ES. No supply theorem for a payable triangle.
Review: none
Triage: NULL
STATUS delta: none

## 1. Three linked windows, not a prime T1

Keep a prime p≡1 (4) fixed, M=(p−1)/4. At any positive k≡3 (4) consider

    C_k=(k+1)/4,  X_k=(p+k)/4,  Y_k=(pk+1)/4.

The X and Y levels aim at Type II and Type I respectively (as in `notes/z81/B2_DUALITY.md` §1). If u,v are divisors of X_k or both of Y_k with u+v=0 mod k, divide by their gcd (prime to k) to get u′v′ dividing the corresponding budget N. For X_k, the remainder after 1/X_k is k/(pX_k), for Y_k after 1/(pY_k) it is k/Y_k. Thus writing L=pX_k or Y_k respectively, the two completing denominators are `(u′+v′)L/(k u′)` and `(u′+v′)L/(k v′)`. We use full divisor ratios, not just individual primes.

**Incidence.** Start by asking only that r|X_q and S|C_q and `r+S=0 mod q`, a *mixed* pair not assumed to be a solution. Write

    A=C_q/S,  T=(r+S)/q,  B=X_q/r,
    q=4SA−1,  Q=4TB−1,  h=4AT−1.

Then all three levels and the following factorizations are forced:

    p=qQ−4SB,   r=qT−S=hS−T,   s=QA−B=hB−A,
    X_q=Br,     X_Q=Ss,          Y_h=rs,
    qh=4Ar+1,   Qh=4Ts+1.

These are identities by multiplication, with r,s positive. Conversely the same incidence is reached from **either** X end or from the Y level: if `r|Y_h, T|C_h, r+T=0 mod h`, put `A=C_h/T, S=(r+T)/h, s=Y_h/r`. Since `4rs=1 mod h`, `s=−A mod h` so `B=(s+A)/h` is integral. This recovers the display. Thus mixed pairs at either family can be propagated into the other, including the complementary divisor at Y. All variables are allowed to move. We have `p≥(5/9)qQ` by `4SB≤(q+1)(Q+1)/4`, so q,Q<p; also `p≥(4A−1)(4T−1)−4` (minimize in S,B) implies h<p even at A=T=1.

**Sign.** In fact both r and s are nonresidues at p. Since `r|X_q`, quadratic reciprocity gives `(r/p)=(r/q)` (Jacobi on the right): for odd factors use p≡−q, and if 2|r then q≡−p mod 8. Also `(S/q)=1` since `4S|q+1` (reciprocity and the supplement at 2). Thus `(r/q)=(−S/q)=−1`; similarly for s. In particular these incidences are impossible at odd squares on unit levels. This uses actual divisors: no implication from a genus average or a bounded Brauer test (`Z56_PRIMET1.md`, `notes/z76/DISPROOF_DEEP.md`, `notes/z77/DISPROOF_KUMMER.md`).

## 2. Simultaneous restriction at every incidence

Reduce **both** ratios

    A/B = (q+1)/(qQ−p),     T/S = (Q+1)/(qQ−p).

These are independent of how any common factors are assigned to S,B. If **any one** of the four reduced entries divides M, we have a positive integral solution. In particular an all-miss prime must pay for four large entries, not just one large parameter. For λ the least positive integer not dividing M, this would require `S,A,T,B≥λ` and `p≥5 λ⁴` at every incidence (`q≥3SA`, `Q≥3TB`). This does not preclude an empty incidence set.

*Proof.* The four tests are

    B | MA  ⇔  B | SA²,       S | MT  ⇔  S | BT²,
    A | MB  ⇔  A | B² r,      T | MS  ⇔  T | S² s.

Indeed `M=Br−SA=Ss−BT`; reducing the corresponding expression gives all four. For the first two, `D=SB` divides `C_q²` or `C_Q²`, respectively, and `4D=−p` at that level. In general if `D|C_k²`, `4D=−p mod k`, split D into two factors dividing C_k to obtain two divisors of C_k with ratio `D/C_k=−p mod k`. Hence two opposite divisors of p C_k, completing after 1/(p C_k) since the remainder is k/(p C_k). For the third test, `D=Ar` divides `X_q²`, with `4D=−1 mod q`. Its divisor ratio `D/X_q=−1/p mod q` gives opposite divisors of p X_q and completes after 1/X_q. The fourth works at Q. This is the Type II and I payment, respectively, in one incidence. These are sufficient tests, not necessary tests for solving the three levels by another split.

The two asymmetric failures in each ratio are genuinely different: e.g. after reducing A/B, a prime with `v_ℓ(A)>v_ℓ(B)+v_ℓ(M)` and another with the opposite strict inequality are both required. One cannot charge their cost twice across *different* ratios without controlling the overlaps.

## 3. First stress test

`p=1724209` (a prime (★) zero) admits `(S,A,T,B)=(9,7,14,123)`. All three labels `251,6887,391` are negative at p; `r=3505,s=48086`. Nevertheless even testing **all four** direct budgets `X_k,Y_k,pX_k,pC_k` for opposite divisors at *each* of the three labels gives no hit. Moreover there is no other incidence sharing any of the three labels, even on switching roles. This does not obstruct ES for p. For completeness, enumerate all incidences up to swapping q,Q by `3≤q≤√(9p/5)` and the divisors r of X_q: necessarily S is the least positive residue of −r mod q, so nothing else is free. See `scripts/z89_obstruct.py` (single lane, no independent review).

**Open step.** Neither sign nor transposition gives a new payable edge at the isolated triple. A proof needs to force a payable incidence or some exit beyond this closure at the prescribed p. A disproof needs to exclude *all* completions, not only the mixed incidences. In particular p never varied in the argument, but `r|X_q` and `−r mod q | C_q` remain tied (B2).

## 4. Forcing two negative ends: dyadic lift

Here there is an unconditional supply step, instead of assuming a mixed edge. Let p≡1 (24), χ the Legendre symbol mod p, ℓ the least positive nonresidue and q the least **3 mod 4** positive nonresidue. We have `q≤3ℓ<p` (use ℓ or 3ℓ; if ℓ>√p then division of p by ℓ has quotient and nonzero remainder both <ℓ, contradicting χ(−1)=1). There exist positive `Q≡3 mod 4, v<8q²` with

    p=qQ−4v,     χ(q)=χ(Q)=χ(X_q)=χ(X_Q)=−1,   χ(v)=1.

If `3∤q`, we may take `v<32q`. Compare the first identity in §1: here S=B=1, but there is a price v. With `A=C_q, T=C_Q, r=X_q, s=X_Q, h=4AT−v` the other identities become

    r=qT−v=h−T, s=QA−v=h−A, 4rs=ph+v, qh=4Ar+v, Qh=4Ts+v.

In particular `v|A²` or `v|T²` is an actual Type II hit by §2's `D|C_k²` decoder. The third budget is **not** Y_h unless v=1. It is not permissible to apply the Type I decoder to this shifted level without repair.

*Proof of supply.* Start with `c=−p/4 mod q` in `[1,q)`. If χ(c)=1 take v=c. Otherwise **any** negative integer below q must have a prime nonresidue factor ≥ℓ≥q/3, hence be that prime or twice it; the prime is 1 mod 4 by minimality of q. Remove the possible factor 2 to get d₀ and put m₀=c/d₀. While d_j is negative, set

    d_{j+1}=(d_j+q)/4,    m_{j+1}=4m_j.

The negative d_j are primes 1 mod 4: initially by construction and subsequently since the new integer is <q/2, precluding twice such a prime. Also `m_j d_j≡c mod q`, so `(d_j,q)=1`, and a negative d_j has `3d_j>q` strictly. The positive integer `3d_j−q` divides by four at each such step. Thus the chain ends at some J with χ(d_J)=1 and `4^J≤4(3d₀−q)`. If m₀=2 use d₀<q/2, otherwise d₀<q, to get `m_J<8q`. If 3∤q then `d_{j+1}≡d_j+q mod 3`, so at most two successive negatives occur, as 3 is positive. Take `v=m_J d_J` and `Q=(p+4v)/q`. Now χ(v)=1 since m_J is dyadic, and χ(Q)=−1 by reduction mod p. This proves all four signs; the identities are elementary.

**Unpaid even after rerooting.** At `329617` one gets `q=11,c=5,d₁=4,v=16,Q=29971`; neither q nor Q allows any of the four full exits in §3. The same is true at `1724209` with `(q,v,Q)=(23,8,74967)` and `183783601` with `(19,9,9672823)`. Conversely at `7909441` the lift from c=13 at q=23 gives `v=36=A²`, hence a genuine hit. This is not a new assertion of ES for these primes. The lift enforces a global coupling via the least sign, not an obstruction to other solutions.

## 5. Checkpoint screens

Replay from the repository root: `ulimit -v 1000000; timeout 30 uv run --offline --no-project python scripts/z89_obstruct.py`. Trial division, literal divisor residue sets, no external tables except the indicated `data/z58/screens` inputs. §4 itself is pointwise and does not depend on these runs.

| Screen | Outcome |
|---|---|
| F1 odd squares | No least negative ℓ; the unit mixed incidence also contradicts §1's Jacobi sign. |
| F2 numerator 8 | The sign alone would not force an 8-slot. The identity `q+1=4SA` and the resulting integral budgets use 4, and the lift preserves 3 mod 4, not 7 mod 8. Literal smallest-denominator tests confirm failure at 8 over 11,17,131,241. Six 1 mod 24 inputs from `r8_zeros_1e10` exercise §4 only for numerator 4. |
| F3 composites | The proof uses primality (e.g. nonzero remainder in the least-sign bound); no assertion on `composite_zeros_le8e6` or strict Type II at 4545. |
| F4 line zeros | §4 checks the 14 star zeros and 30 G-star zeros in 1 mod 24. No reliance on a fixed cofactor or on success of either line. 1724209 gives failures of both proposed sufficiency tests. |

**Assessment (B1–6).** The ratio prices constrain *every* mixed incidence, not a local model for p. No signed reflection, pooled factors, fixed menu, averaging over p, or claim that parity or a positive main term supplies divisors. A proof still needs the exact tied factor or an exit off its own incidence. Next: allow new decompositions at the shifted `ph+v`, and seek a strict decrease in v by refactoring either end before returning. Reducing v modulo q alone loses the sign at Q already at 329617.
