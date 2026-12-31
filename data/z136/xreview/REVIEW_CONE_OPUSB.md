# Hostile cross-lab review B of z136 CONE (`notes/z136/CONE.md` at `8aab7c44c`)

Reviewer: Opus (Claude), independent of the Astra author. Base diff `fe0055107..8aab7c44c`: the only lane file is
`notes/z136/CONE.md` (219 lines). The commit has no scripts or data. The other two files in the diff are z135
review files and are not part of this lane.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error. Every main deduction I checked by hand holds, including all
of §§1–6. The exact replays below agree with the identities, the minimality claims and the sharpness asymptotics. The
fixes concern framing, scope and form. **Triage:** BARRIER-SCOPED, as the note proposes. **STATUS delta:** none.
Nothing here is a CLAIMED proof of ES.

## 1. What was checked by hand, line by line

* **§0 setup and screens.** The triple `GdU, pN, GdV` sums to `4/p`. The normal form (1) is recovered from coprime `U,V`
  with `UV|N²`, using squarefree part × square, with `hb|N` and `ja|N`. The payment condition `ab|S` is equivalent to
  `N|E`. F1: `−H` is a square mod R, so `(H/R)=−1`. The reciprocity step `(l/R)=(p/l)` holds for odd `l|N`. When `2|N`,
  we have `R≡7 (8)` and `(2/R)=(2/p)=1`. Together these give `(H/p)=−1` and `p∤Rd`. All correct.
* **§1.**
  * `L√UV = 4SHabd = (pR+1)d`, so `L>2p` and D is an integer. `HD` is a nonsquare because primes of odd valuation in H
    do not divide D, and `(H/p)=−1`.
  * The parity alternation of `z_n` holds: `L√h=4Sdh√j`.
  * Invariant (2) holds at n=−1 and propagates by exact multiplication by `p²`, which gives positivity.
  * In (3), the invariant equals `ce(τ²−4)=4Dce/p²`, so `ce=pd/(4D)`. Also `c,e>0`.
  * In (4), `yz−x²=ce(ρ−1/ρ)²p^{2m}=dp^{2m−1}`. The inequality follows from `(y−x)(z−x)≥0`. The bracket identity is
    the quadratic satisfied by either root. The gap holds: `pBxv−p^{2m+1}≡−1 (mod 4)`, so it is ≥3.
  * (5): both identities hold, and `X=2Sd²R−2pab`. Positivity of X holds via `p<L/2`.
  * (6): `Y=(ρ−1/ρ)(e²ρ−c²/ρ)`, so `η=ρe/c`. The two inequalities are exactly `w_{m±1}≥w_m`.
* **§2.**
  * `η²` is a norm-one unit, and even powers are excluded by irrationality of `η+η⁻¹`.
  * `√ε=ηε^{−i}` has positive integral coordinates. This uses the conjugation fixing √H, under which
    `σ(ε)=ε⁻¹`.
  * `ε=1+2DY₁²+2X₁Y₁√HD` preserves X mod D and both parities. `D≡3 (4)` gives `R≡3 (4)`. `0<Y<R`, and
    `EUV=N²`. `S|N` follows from `S²|N²`, and H squarefree gives `H|N/S`.
* **§3.**
  * `pY>d` (I verified the chain numerically for `H≥2`, `R≥3`), and hence `pX/(2S)>d²`.
  * `HX₁X₂≡d² (mod D)`, since `4S²H` is invertible mod D. So `d²(u−1)∈Dℤ_{>0}`, `X₂>(1+D/d²)X₁`, and `a₂b₂>S`.
    Correct. This ordering argument does **not** need coprimality; see fix C3.
  * The reduction mod `n²`: `gcd(X,Y)=ν` holds case by case. The quotient of two class-mates is integral. The window
    uses `ε²` because only the scalar part of `ε²` is guaranteed ≡1 mod D when no d=1 launch is given. That is correct
    and a nice point. The reconstruction controls common primes, including the even-d argument via `Dab=px+Sd²`.
* **§4.**
  * The initial identity holds. The step `(A,B,s,t,k)→(B,A,t,r,k−2)` preserves the identity, with `p²|4SBt−s` and
    `p∤r`. The final `u`-step gives `1+p(Au²+Bt²)=4SCut`.
  * `z_{m+1}=q√C>p` gives the strict unique minimum.
  * Minimality: η is an odd power `η₁^k`, so `m₁≤(m+1)/3`. But `p^{2m₁}≥L−2p≥2p(√(p^i+1)−1)>p^{i/2+1}`, using AM–GM
    `L=(p²+q)√C≥2p√(qC)`. Together these force `i<0`, a contradiction. Correct.
  * Same-L payment: `R k=4GU²+1` with `0<k<p`. Also `L²/4=p(p+k)²/(4k)+Gd²(p+k)/k`, which is at most `5p³/16+o(p³)`,
    below `3p³/2`, which is below `p²(p^i+1)`. Correct, and `R≤p²+1` follows.
  * Field variation: `l|p^i+1` holds by Euler's criterion and reciprocity, since `(l−1)/2` is odd. `q≡3 (4)` follows
    from `p^i+1≡2 (8)`. The formula `4HD=(p^i+Cp²+1)²−4Cp²` holds. The quartic in `z=p^{(i−1)/2}` has roots
    `pz²=−(p√C∓1)²`, which are distinct and nonzero, so there are four simple roots, the curve has genus 1, and Siegel
    applies. Correct.
* **§5, (7).**
  * (8) is correct for both choices of `s` (if `s=a`, then `U<V≤Ha²`), with the `1/d` kept, so the bound is `LB`
    rather than `L²`.
  * `v≤2px/L+2p^{2m}/(Bx)`, so `Bxv≤4p^{2m}` for `L>4p`, and m=0 is excluded by `B≥4√2`.
  * (9) and (10) hold. `(1+t)²≤16t/3` holds exactly on `[1/3,3]`.
  * The lower bound `δ≥m(λ−3)−2λ` holds, including the case `s=a` (`a>b√h/√j≥z₀/√H`). We have `3m=O(λ)` from
    `λ>6` and `δ<λ²`. Completing the square gives `λ+u≤4√δ+O(1)`.
  * The constants are absolute for `p≥17` (via `log_p 2`, `log_p 4`). The upper bound is **correct**.
* **§5 sharpness.** The family has `j=1`, `h=C`, `s=b`, and `e²=pη/(4Dρ)`. Then `δ=i²/4+O_p(i)`, so `4√δ=2i+O_p(1)`, and
  `log_p(R/s²)=2i+O_p(1)`. Correct, and replayed below. It is sharp at **every** fixed `p≡1 (8)`, since a prime
  `q≡3 (4)` with `(q/p)=−1` always exists.
* **§6, (11).**
  * (12): checked all four identities. With `C,e,r` expressed through `(D,f,t,u,p,s)`, the relation
    `u=4Dest−pr` is automatic.
  * (13) and the divisibility hold.
  * Both edge cases hold, with the brackets as positive integers. In the second edge, `Df²u³≤(Dfu)³≤p³/8` absorbs the
    `u` term.
  * The main branch: `Dest<pr` and `fru<4pes²` give `T<4p²s`. Also `k≤T³`, `D²ft³≤T³`, and
    `ks≤kC²+16pT³`. Correct.
* **§6 sharpness.**
  * The family is valid: `u` is an integer, `s|u²+p` via `16(u²+p)≡1+16p`, `C=1`, and `R∼p⁶s⁴/16`.
  * The BV step: the moduli are `840l≤X^{α+o(1)}` with `α<1/2`. The Λ main term is
    `Σ_l X/φ(840l) ≍ X/(α log X)`, the BV error is `O_A(X/log^A X)`, and the prime-power cost is
    `X^{1/2+α+o(1)}=o(X/log X)`.
  * In the case `δ>1/2`, `s=(16p+1)/l≡3 (4)` holds automatically. Correct.

## 2. Independent replays

These were run in scratch `mktemp -d` (`/tmp/tmp.EVHblnIP9q`) with uv, `ulimit -v 1e6`, timeout 45 s, one process, exact
`Fraction`/integer arithmetic. Each script finished in a few seconds.

1. **All identities of §§1, 5, 6 on every (1)-launch** for `p∈{17,41,73}`, `R<1500`.
   * Coverage: 834 launches, including **non-coprime** `U,V` and every d; 556 of them have `L>4p`.
   * Checked:
     * (2) at all `n≤m`;
     * (5), together with `X=2Sd²R−2pab>0`;
     * the inequality and bracket identity of (4), and the bracket ≥3;
     * when `L>4p`: `Bxv≤4p^{2m}`, `m≥1`, `SH≤p^{2m+1}` and `3d≤2p²v²`;
     * (8);
     * all of (12);
     * the exact (13) identity multiplied by k, and the divisibility.
   * Result: zero failures. Max `R/min(p⁶s⁴,p⁷s³)=1327/24137569`, which is not informative about the constant.
2. **§3 ordering.** Over 1894 launches for `p∈{17,41,73,89,97}`, `R<3000`, `pX/(2S)>d²` never fails. 551 coprime
   `(E,d)` classes; only 3 contain more than one R, and in all of them the later launch has `ab>S` (for example
   `p=41, E=432`: R=7 pays and R=1159 has `ab=330>12`). The coverage is weak, but there are no counterexamples.
3. **§4 minimality, independently via Pell.** For `p=17, i=3`, `q∈{351,91,63,27,7,3}`, and for `p=41, i=3, q=7`:
   * Built the launch by the note's backward steps, asserting the integrality, `p∤r`, `U<V` and coprimality claims.
   * Computed the minimal solution of `x²−(H₀D)y²=1` by continued fraction, with H₀ the squarefree part of C. The
     cases include non-squarefree C (54, 702, 1638).
   * In all 7 cases, `ε = H₀X₀²+DY² + 2X₀Y√(H₀D)` exactly, so the supplied launch is `√ε`. This confirms the §2
     reduction and the §4 minimality independently of the `m₁` argument.
   * Not replayed for `i≥5`: the Pell periods there are too large.
4. **§5 sharpness.** Families `(p,q)=(17,3)` and `(41,7)`, `i≡1 (4)` up to 137. `log_p(R/s²)−4√δ` converges to 2.613
   (p=17) and to 2.476 (p=41); `log_p(R/s²)=2i+1.232` (p=17) exactly as i grows. The leading constant 4 is attained,
   and the excess is `O_p(1)`.
5. **§6 sharpness.** For the first four primes `p≡1 (840)`, `p≡2 (11)` (2521, 21001, 30241, 76441), both `s=11`
   (δ=0) and `s=(16p+1)/11` (δ=1) give valid launches, `pR+1=4N`, `R≡3 (4)`, with `R/(p⁶s⁴/16)=1+O(10⁻⁷)`.

**Not checked:**
* the BV/Dirichlet steps beyond the hand-check;
* the intermediate-δ family numerically;
* the §3 class count `2·2^{ω(n)}` and the window reduction for d>1, numerically;
* the effectivity of Siegel (not claimed);
* PORCH (not in this commit; see C4) and BILATERAL's overlap claim;
* `i≥5` Pell minimality;
* any statement about other primes or the hard-class screens beyond F1.

## 3. Critique and required fixes (by location)

* **C1 (§0 Result, §4 "Field variation", substance of framing).** The fact that least launches in distinct fields are
  unbounded is, once one knows infinitely many distinct fields carry launches, a pigeonhole triviality. At fixed p only
  finitely many (1) have `R≤B`, so only finitely many fields have a launch below B. The real content is:
  * the infinitude of the supplied fields (Siegel);
  * the §4 exact minimality at fixed E, together with the no-payment-at-same-L statement.

  Say this explicitly in §0 and at the end of §4, so that the headline is not read as a structural obstruction
  stronger than "a stay-in-the-input-field strategy has no p-only bound". The scope sentence already present is
  correct. Make it the lead.
* **C2 (§0 Result, scope of (11)).** "First exponent profile attained through `s=p^{1+o(1)}`" holds only **along
  sequences of primes** (Dirichlet at δ=0,1; BV for 0<δ<1; a diagonal sequence at δ=1/2), not at a prescribed p. By
  contrast, (7)'s constant 4 is sharp at **every** fixed p≡1 (8). Write both qualifiers in §0.
* **C3 (§3).**
  1. The "at most one paid pair, the least R" ordering argument does not use coprimality: `HX₁X₂≡d² mod D` holds for
     any two launches at fixed (E,d). Either drop "coprime" there, or say that it is only needed for the class
     reduction.
  2. "Independently, at any paid label `R≤p²+1`" (§4) is prior art: LADDER §6's `O(p²)` ceiling, and VEER. Cite it
     rather than present it as new.
* **C4 (form, links and provenance).**
  1. `PORCH.md` does not exist at `8aab7c44c`. It is only on `side-agent/z136-porch`. `BILATERAL.md` is also absent
     in this commit. Both links dangle unless the branches land together; fix the ordering or note the dependency.
  2. "the director's elementary two-arm argument (communicated during z136)" is not a replayable source. Either cite a
     note, or state that §6 is self-contained (it is).
* **C5 (§1, form).** "In particular there is a minimum `w_m`, `m≥0`, with `w₋₁>w₀`" is garbled. It should say that
  since `w₋₁=√V>√U=w₀`, the convex sequence attains its minimum over `n≥−1` at some `m≥0`.
* **C6 (§6, minor).**
  1. "fixed-progression prime number theorem" is superfluous for 0<δ<1. The main term is trivially `X/φ(q)`; what is
     needed is `Σ_l 1/l≍1/(α log X)`, so state that computation.
  2. Note that (11)'s `≪` is absolute, and that the §6 examples force its implied constant to be ≥1/16.
* **C7 (§5, minor).** State `p≥17`, or "absolute for p≡1 (8)", for the O(log p). The symbol `u` is reused in §§2, 3, 5
  and 6 with different meanings; rename it in §5, for example to `β`.
* **C8 (§0 Review line).** Update it to cite this review and its sibling.

## 4. Labels, scope and falsifiers

* The label (PROVED rel. Pell, Dirichlet, Siegel, BV) is accurate. Siegel is used only for distinctness of fields, and
  BV only for intermediate-δ sharpness.
* The scope line correctly disclaims ES and prescribed-prime payment.
* Falsifier screens F1–F4: F1 is proved as stated. F2–F4 are disclaimers and appropriate, since the note makes no
  prediction at 131, 241, 4545, 409, 2521 or 3361.
* The examples at p=2521 (a restricted prime) are only sharpness examples, and nothing about ES at 2521 is claimed.
* Triage BARRIER-SCOPED is correct: these are sharp height bounds for one-root Y launches, not a statement about ES.
  STATUS delta none: agreed.
