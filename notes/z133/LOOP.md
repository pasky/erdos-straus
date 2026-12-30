# LOOP — two-sided errors at the same p-slot

## §0

Result: On a set of **positive lower relative density among primes `1 mod 840`**, after deleting slots shared by distinct ordinary Type II solutions, the marked relaxed graph with **all** errors `|d|≤min(b(n),b(m))` at the two endpoint labels, `b(n)=n^(1/2−ε)`, consists solely of stars and parallel bundles. For each fixed M, on a subset still of positive lower relative density, at least M components of each kind have at least M edges of each error sign and no ordinary payment on any incident slot. At unit error, at **every** prime `p≡1 mod 4`, a marked slot with both errors `+1,−1` already pays, but only on the two classical `p+4,4p+1` tests.

**Pointwise loop threshold (§7).** Even without the deletions, at **every** prime `p≡1 mod 4` the simple marked graph has no cycles up to `d≤5n/8` at each endpoint. Thus §5 adds the no-turn conclusion, not just absence of simple cycles. At every sufficiently large prescribed prime `p≡1 mod 4`, raising `5/8` by any fixed `η>0` gives `≫_η p` components carrying a genuine four-cycle with both signs **but no possible payment anywhere in the component even without an error bound**. A vanishing increment suffices too (§7).

Label: PROVED elementary, §§5–6 also relative to PNT in fixed progressions, Brun–Titchmarsh and the standard bound `n/φ(n)≪log log(3n)`; §7 supply uses the classical Weil and Salié sum bounds and the divisor bound.

Scope: `0<ε<1/2` fixed. Positive integral x and p-multiples `pA,pB`, inverse labels mod p retained, error `d=x(4AB−A−B)/p−AB` integral. Mark by the quadratic sign necessary for an ordinary triple. No assertion for other relaxations, Type I, retaining x alone, or moves outside the graph. The density result allows ordinary triples elsewhere and does **not** prove or refute ES. No numerical onset or external priority claim.

Review: Two independent cross-lab Opus audits, both **ACCEPT-WITH-FIXES** (scope and presentation). Subsequent edits not separately audited. No priority audit, formalization or numerical verification of asymptotic ranges.

* [A](../../data/z133/xreview/REVIEW_LOOP_OPUS.md) `8f2b014b7` on `e7124b2b0`: §§1–6 line by line, including descent, turn counting and both density arguments. Replays included 2521, the unit-error test for primes `1 mod 4` below 1600 at `A<700`, 743 turns, 1349 abstract inverse chains and §6 slot and component examples. No §5 turn-free prime exhibited; §7 not yet present.
* [B](../../data/z133/xreview/REVIEW_LOOP_OPUSB.md) `8bc25f6cf` on `ae39db81a`: all of §7, related §0 claims and §1 foundations, §3 examples at 2521 numerically only; no re-audit of §§2–6 proofs or proof of the cited Weil and Salié bounds. Replays included exclusion at four primes through `A,B≤3p`, seven bounded first-cycle searches and the §7 construction at five `(p,C)` pairs (§2 of the report).

Triage: BARRIER-SCOPED

STATUS delta: none

**Prior comparison and aim.** [SIGNED_REFACTOR](../../SIGNED_REFACTOR.md) §2 separates the signed Type II sectors by the Jacobi sign. In particular starting with signed solutions and retaining p-slots cannot reach positivity. [WINDMILL](../../WINDMILL.md) §§1–3 explains why coordinate and complementary-divisor involutions, or the bare handshake at all signed buckets, do not give an odd positive count. [z114 WINDMILL](../z114/WINDMILL.md) §9 and [z115 CRTWIND](../z115/CRTWIND.md) §§7–8 separate odd sources from payment on allowed components. Here the two signed errors live on **positive** tuples, and there is no predetermined list of moves except to keep an actual p-slot. We take the entire resulting graph. Ordinary collisions are already in [z116 WINDSEMI](../z116/WINDSEMI.md) §§11–13, especially (16); compare the direct descent and privacy argument in [z133 CRUX](CRUX.md) §§1–3 (separate branch, `git show 32eb76094:notes/z133/CRUX.md`). The new step is a **two-error** descent, including errors of opposite signs, with a bound on the number of possible turns *before* imposing the congruence on p. It is not a degree bound on ordinary solutions. Unlike [z132 HINGE](../z132/HINGE.md) §6 there is no quotient, credit, or predecessor constraint for an exit retaining `pA`.

|Screen|Check|
|---|---|
|F1 odd squares|The marking `χ_p(n)=−1` uses a negative unit, absent with Jacobi at an odd square. No assertion about scaled triples.|
|F2 numerator eight|The orientation test and `4A−1≡3 (4)` use four. In particular the sign exclusion when the common factor is 2 in §3 uses `4A−1≡3 (8)` for A odd; `8A−1` has the opposite supplement. No 8 implication at 131,241.|
|F3 composites|Prime-level marking, inversion and classification, prime density only. No Type II assertion at 4545.|
|F4 restricted|All Type II slots, not ★, the López line or `II₁`. The unit-error overlap fails already at 2521, despite both signs and actual ordinary solutions. No universal existence prediction at 409, 3361 or near squares.|

**Interface.** Prescribe p, release previous slots and minima, and consider a candidate slot `pA`. The two sides can vary independently except for the same A and p. The exact test (1)–(2) returns an integral Type II triple at `d=0`, with direct level `k=4x−p`. In z132 notation one may write `E=Gz²` with G squarefree; at payment `E|A²` implies `Gz|A`, hence `Gz|x`, giving credit `Gz`, debt one and `k|p+4Gz²`. There is no claim of an unconditionally supplied ordinary label at this p. Only the obstructions in §§5–6 vary p. In particular the counting bound is on *changes* at one p-slot, not on all solutions or on all occupied slots.

## 1. The error and the two axes

Fix a prime `p≡1 mod 4`. A packet is a positive integer triple `x,A,B` (A,B unordered), with

    n=4A−1,   m=4B−1,   k=4x−p,
    F=(4AB−A−B)/p ∈ ℕ,    d=xF−AB,    E=kA−x=nx−pA.             (1)

Require `E>0` and its B-analogue positive. Thus `k>0`. Mark a packet if `χ_p(n)=(n/p)=−1`; this is symmetric since `nm=1+4pF`. In particular a marked packet cannot have `A=B`. The error is symmetric and signed:

    4/p − 1/x − 1/(pA) − 1/(pB) = d/(xAB).

At the slot `pA` the chart is

    EF=A²+n d,     n|p+4E,    n|1+4pF,
    x=(pA+E)/n,    B=(A+pF)/n,   EB=xA+p d.                     (2)

These follow by multiplication. Conversely positive E,F with the product and **either** congruence give both congruences by `16EF≡1 mod n` and the integral entries of (2). The B-analogue `E_B` satisfies `E_B F=B²+m d`, so it is positive if `B²+m d>0`. Slot comparisons can even ignore this last test. At `d=0` all such entries pay and conversely every ordinary Type II solution is included (multiply by p and use `p∤x`, since all denominators divisible by p is impossible). Here `p/4<x<p/2` since `4=p/x+1/A+1/B`, and the B-analogue is automatic. **All** these solutions are marked: for any prime `ℓ|A`, `(ℓ/n)=1` by reciprocity and the supplement at two; now `E|A²`, `p≡−4E mod n` give `(n/p)=(p/n)=−1`.

At one slot, the E's and separately the F's are fixed modulo n. An **axis** is fixed E (same x) or fixed F (same B). A **turn** consists of two packets at the slot with both coordinates changing, one E smaller but the corresponding F larger. When both errors have magnitude `≤H<n/2`, any two packets with both coordinates changing make a turn: increases of both E and F by at least n increase d by more than n. At one slot with no turns in this range, **all** packets lie on one axis: two distinct packets determine it, and any third must be on that axis to share a coordinate with both.

## 2. A two-error descent

For a turn write the two points in the order

    (e, f+u n) at error δ,       (e+v n, f) at error γ,       u,v≥1.

In particular `e,f≥1`, `n|16ef−1`. Forget p now. Admit the auxiliary sign `σ=±1`, starting with `σ=−1`, and keep the system

    n=4A+σ,      D=(16ef−1)/n=4r−σ,
    Q=(A²−ef)/n=(A−r)/4,          ef=DQ+r²,
    Q+δ=ue,      Q+γ=vf.                                        (3)

Here `A,n,D,e,f,u,v` are positive integers and `r≥0`; Q is integral since `16A²≡1 mod n`. The other identities follow from the product equations and expansion. In particular `e|r²−δD`, `f|r²−γD`. Where both new entries are positive and `r≥1`, descend by

    A′=r,  σ′=−σ,  n′=D,    (δ′,γ′)=(−δ,−γ),
    e′=(r²−δD)/e,     f′=(r²−γD)/f.                              (4)

The new product satisfies `16e′f′≡1 mod D` since `16ef≡16r²≡1 mod D`. The new parameters obey

    Q′=(r²−e′f′)/D=Q+δ+γ−DL,    L=uv=(Q+δ)(Q+γ)/(ef),
    Q′−δ=v e′,      Q′−γ=u f′.                                  (5)

Indeed `e′=f−Du`, `f′=e−Dv` by (3), giving the formulas directly. Thus **u and v interchange**, L is invariant, and the step is injective: the old `D=n′`, errors, u and v are known, then (5) determines Q, (3) determines A,e,f. In reverse `Q_next=Q+δ+γ+nL`, where the right side is at the current, smaller state.

For `|δ|,|γ|≤H`, `H≥1`, a starting `A>H` has `Q>0`: if `Q≤0` then `A²≤ef≤(Q+H)²≤H²`. As long as `Q>0` and `r>20H`, (4) applies and `A′<A/4`. Indeed `Q+H≥√(ef)≥r`, `3r≤D≤5r`, and `e,f≥DQ/(Q+H)>2.8r`. Both new entries are positive and `<r/2`; in particular `Q′>0`. Also `A=r+4Q>4r`. This gives a finite descent to `r≤20H`, allowing the later A's to be small. For zero errors the two-axis descent is the ordinary one; with nonzero errors the terminal data change.

## 3. Exact unit-error test

**Theorem.** A marked slot with an error +1 and an error −1 has `n|p+4` or `n|4p+1`. In particular the slot itself pays. Conversely either divisibility at `A≥4` gives both signs in the marked slot equations (2); to keep the B-end positive at error −1 require also `B≥4` there.

**Proof.** There is **no turn** with these errors, even without the mark. Name the positive error δ by exchanging E,F roles if necessary. In (3), `Q≥2`. At `r=0`, `D=1` forces `e|1,f|1`, so `Q=1`, impossible. At `r≥1`, `e=(DQ+r²)/f>D` since `f≤Q−1`. Then `e|r²−D` forces `r²>D`: equality is impossible since `(D,r)=1`, `D≥3`. Thus (4) always applies. By (5) the new Q is again at least two, and `r=A−4Q<A`; exchanging roles as needed gives infinite strict descent, impossible.

The two points must therefore share E or share F. The shared entry divides 2 by (2). If 2, A is odd since `A²±n` is even. But `n≡3 mod 8`, and either congruence gives `(p/n)=(−2/n)=+1`, against the mark. If 1 the stated divisibility follows, and taking the other entry `A²` pays. Conversely take the other entry `A²±n>0` when `A≥4`. At `d=−1`, for `E=1` we have `B=(A+p(A²−n))/n` and for `F=1` we have `B=(A+p)/n`. The B-end positivity test is then `B²>4B−1`, exactly `B≥4`. The mark follows from the ordinary completion. ∎

**A genuine nonzero supply and its loss.** For every `p≡1 mod 24`, `p≥73`, put `n=(p+8)/3`, `A=(n+1)/4`, `E=2`, `F=(A²±n)/2`. Here `n≡3 mod 8`, `A≥7`, `k=3`, and both B's exceed 4 by (2). There really are both signs at this slot, but the mark kills it. Conversely at 2521, marked examples `(x,A,B;F)` are `(688,3,917;4)` at +1 and `(632,95,1743;262)` at −1, with ordinary `(644,12,483;9)` elsewhere. No marked slot can support both signs: `p+4=5²·101`, `4p+1=5·2017` have only prime divisors `1 mod 4` (primality by trial division through 44). Mark checks at the examples: `(2521/11)=(2/11)=−1`, `(2521/379)=(−33/379)=−1`. The missing overlap cannot be inferred by counting the two signs separately.

## 4. Counting turns without counting solutions

**Proposition.** Let `T` be large, `1≤H≤√T`. Over `T≤n<2T` consider marked or unmarked turns of §§1–2, `|δ|,|γ|≤H`, at least one error nonzero. **Omit** slots admitting two different ordinary Type II triples. All possible turns together impose at most

    O( H² log³(2H) + H T^(1/3) log(2H) )                          (6)

classes `p≡−4e mod n`, before p is given. Indeed the slot congruences and the deletion test via (2) at zero depend only on this residue; we need only necessary conditions, not positivity or a budget at the other end. This counts possible states `(n,e,f,δ,γ)` even with multiplicity of the resulting classes. Moreover `n<p/2` for every actual such turn.

**Proof.** At the original state `A>H`, `0<Q≤A/4`, `e≤Q+H`. Thus `3n≤kn=p+4e≤p+A+4H<p+n`, proving the size claim. Apply (4) until `r≤20H`. Each terminal state has at most one ancestor in the dyad since the steps are injective and shrink A by more than four.

**Terminal `r≥1`.** Here `3r≤D≤5r`. Neither `r²−δD` nor `r²−γD` vanishes. Use the integral signed companions

    e*=(r²−δD)/e,          f*=(r²−γD)/f

without assuming they give a positive next step. Choose a from `e,e*` with smaller absolute value, b from `f,f*` likewise (break ties by first position). Then

    1≤|a|,|b|≤5√(rH),        |ee*|,|ff*|≤25rH.

For fixed `r,σ,a,b` and choices of positions, the unchosen partner of a has one residue modulo D, since `ee*≡r² mod D`; it costs `O(H/|a|)` possibilities by the size bound and `|a|≪H`. Similarly for b. All four entries determine δ,γ, then `Q=(ef−r²)/D`, A and u,v. Thus it suffices to bound the sum of `1/|ab|` over admissible `r,a,b` by `O(log³(2H))`.

* With one original and one companion, `a≡b mod D`, from `ef≡ee*≡ff*≡r² mod D`. **Equality is impossible**: `e=f*` gives `Q=−γ`, `f=e*` gives `Q=−δ`, contrary to (3). One absolute value is therefore at least `D/2`. For each fixed other value, the harmonic sum over that residue with this lower bound is `O(log(2H)/D)`. Sum over the other value and r.
* With both original or both companions, `16ab=1+jD` with `0<|j|≪H`. At fixed r,j the harmonic cost is `O(τ(|1+jD|)/(r|j|))`. On a dyad `r≍R, |j|≍J`, the sum of the divisor counts is `O(RJ log(2H))`: count divisors `d≤C√(RJ)` and double. With `R≥J`, fix j; `d|1+j(4r−σ)` requires `(j,d)=1` and allows at most four residues for r modulo d, hence `O(R/d+1)=O(R/d)` choices. With `J>R`, fix r and use the single progression for j if permissible. This proves the claimed total over the dyads.

The harmonic estimate, rather than a separate divisor bound for every error pair and r, gives the square-root range in §5.

**Terminal `r=0`.** Now `σ=−1`, `D=1`, `Q=ef=t`, `A=4t`, `e|δ, f|γ`. If both errors are nonzero this costs `O(H² log²(2H))` states by summing divisors. If just one is zero take `δ=0`. The terminal itself **cannot be the original**: `e,f|A`, and `n=16ef−1`, so both `(E,F)=(e,A²/e)` and `(A²/f,f)` would pay at this p-slot by (2); they differ since `A²>ef`. These are precisely the ordinary repetitions we project away here, not a discarded estimate for them.

There must then be at least two inverse steps since both signs σ are −1. Here `L=t+γ≥1`. At the first inverse step (5) gives `Q₁=16tL`, `A₁=4t+4Q₁`. At the second, `Q₂=Q₁−γ+(4A₁+1)L≥4A₁L`. Thus the original A is at least `A₂≥1024 t L²`, so `t≪H+T^(1/3)` by separating `t≤2H`. Count γ, then `f|γ`, then e via `t=ef`; this costs `O(H(H+T^(1/3)) log(2H))`, as required. ∎

## 5. What can coexist at actual primes

Call a slot **deleted** if at least two ordinary Type II solutions use it. Give A a budget `b(n)`; keep a marked edge `{A,B}` labelled x for every packet with `|d|≤min(b(n),b(m))` at its two ends, deleting the slots just specified and all edges touching them. At sign-negative labels no other type of ordinary solution can use `pA`: Type I forces `4A−1≡0 mod p` on reduction of the identity multiplied by p.

**Theorem.** Fix `0<ε<1/2`.

1. With `b(n)=√n/(log n)^(2+ε)`, the upper relative density in the primes `1 mod 840` allowing even one turn at a nondeleted marked slot `n≥Y` tends to zero as `Y→∞`. Here impose the budget only at that slot and allow the other endpoint to be deleted.
2. With `b(n)=n^(1/2−ε)`, a set of **positive lower relative density** in those primes admits **no turn at any nondeleted marked slot n** with both errors of magnitude `≤b(n)` at that slot alone, regardless of the budget or deletion at either other endpoint. The resulting graph with the two-ended budget and deletions is a disjoint union of stars and parallel bundles (a single edge allowed, isolated unused vertices ignored).

**Onset control (EVIDENCE, [Opus A](../../data/z133/xreview/REVIEW_LOOP_OPUS.md) §2).** At `ε=0.1`, each of the first eight primes `1 mod 840` from 100801 onward had 2–7 nondeleted marked slots with turns, many near `n=p/3`. For instance at `p=110881, n=37235` the packets have `(E,F,d)=(206,410726,−55),(74676,1141,−39)`. Part 2 is asymptotic, not a prediction of turn-free behavior at these sizes.

**Density proof.** Use prime dyads `X<p≤2X`, n dyads `[T,2T)`, and `H` the maximum budget on the latter. For large T this is `≤√T`. Count using (6); denote its right-hand order by `N(T,H)`. With both errors zero a turn would be deleted, so the proposition covers everything. Each class costs at most

    O( X log log(3T) / (T log(2X/T)) )

primes for `T≤X/2` by Brun–Titchmarsh (only units occur). For `X/2<T≤X` use the trivial `O(1)` bound. There are no larger labels by §4. Dividing by the count of primes `1 mod 840` via fixed-AP PNT, the dyadic cost for `T≤√X` is `O((N/T) log log(3T))`. In part 1, `N/T≪(log T)^(−1−2ε)`, so the tail from Y is summable. For `√X<T≤X`, summing the extra factors `log X/log(2X/T)` costs `O(log X log log X)` in total, so this part is `o(1)` even with the `log log(3T)` loss. This proves part 1.

For part 2 fix a large Y and condition additionally on `(q/p)=+1` at each prime `q≤Y`. By reciprocity and CRT this describes a nonempty union of fixed reduced classes modulo `M=lcm(840,∏_{q≤Y} q)`, of fixed positive density. It rules out all marked labels `n≤Y`. For `T≤√X` the preceding relative bound **within this union** increases by at most `O(2^ω(n))` per class, with an absolute constant for X sufficiently large depending on Y. Indeed apply Brun–Titchmarsh at `lcm(M,n)≤2M√X` to all compatible classes, divide by the fixed-AP PNT count, and use the uniform-unit conditional measure: imposing one residue at n costs at most `φ(840)·2^ω(n)/φ(n)` by independence on prime powers. Only primes dividing n affect that ratio. For the larger T one can divide the unconditional `o(1)` by the fixed density. Since now `N/T≪T^(−η)` for some `η(ε)>0` and `2^ω(n)≪_η n^(η/2)`, the small-T sum from Y is less than `1/2` for large enough fixed Y. Taking X large afterwards proves the positive lower density (the dyadic lower bound suffices). No uniform PNT in a growing modulus is being used.

**Graph proof.** Take Y also large in terms of ε. By §1 the packets at any undeleted marked slot lie on one axis. If two edges have the same endpoints they have distinct x, so both endpoints are confined to this pair. Otherwise if A has two distinct neighbours B they have the same x. The F's differ by a nonzero multiple of n, hence `E≤2b(n)` by (2). Every such B satisfies

    B=(xA+p d)/E ≥ p(A/4−b(n))/(2b(n)) > p

for Y large. At that end `E_B=(k m−p)/4>m/2`, so the same-x axis there cannot have two edges by the very same difference bound. A parallel bundle there would contradict the common x at A. Thus every neighbour is a leaf. ∎

## 6. Rich components with no payment on any of their slots

For any fixed M, on a subset still of positive lower relative density in §5 part 2 one has at least M stars and M bundles, each with at least M edges of **each error sign**, with no ordinary solution at any incident p-slot, even allowing the other endpoint to move arbitrarily. One may simultaneously require at least M ordinary Type II solutions elsewhere.

**Proof.** First a useful empty-slot check. Let `n=4A−1>575`, `n≡3 mod 8`, and either `n|p+16` or `n|16p+1`. At a hypothetical ordinary payment at least one of E,F is `≤A`. In the first case the small E would have to be 4, impossible as A odd. A small `F=f` would give `D=(64f−1)/n≡1 mod 4`, `D≤16`, and (3) at `e=4` gives `f|r²`, `r=(D−1)/4≤3` (use `f|A²` and `4Q=A−r`, `f|Q`; no turn assumption needed). If `r>0`, `n≤64·9−1`. If `r=0`, `n=64f−1≡7 mod 8`. Both are impossible. The other divisibility simply exchanges E,F by (2).

Choose primes `n≡3 mod 8` as large as needed in terms of M,Y,ε, independent of p. Use M positive and M negative integers d in `1 mod 4` within the n-budget, with `A²+n d>0`.

* At `n|p+16` set `E=4`, `F=(A²+n d)/4`. These give the same x and distinct B by (2); the slot is marked since `(p/n)=(−16/n)=−1`. For n sufficiently large, `F>2n` uniformly for `|d|≤n^(1/2−ε)`, since `A=(n+1)/4`. Then `B=(A+pF)/n>2p` and, for `p>n`, `F<B<m=4B−1`. The B-end is positive and passes the budget. It admits no ordinary solution: for one we would have `4E_B≥3m−p>m+1`, hence its F would be `<B` and so equal to the displayed F by the inverse congruence at m. Then `F|B²` forces `F|d` by `E_B F=B²+m d` and `(F,m)=1`, impossible. No endpoint is deleted. This gives a star; the same reasoning excludes ordinary solutions on **all** its leaves: the common x fixes `E=4`, and every allowed d gives `F>2n` and `F>|d|` once n is large.
* At `n|16p+1` set `F=4`, `E=(A²+n d)/4`. Then `m=(16p+1)/n≡3 mod 8`; for p large it exceeds n. The slot is marked as above. These packets are positive at both ends, with the same B and distinct x. Neither endpoint admits an ordinary solution by the empty-slot check. This gives a parallel bundle.
* Primes `n≡3 mod 8` dividing `p+4` give ordinary solutions by `E=1`. At least `2M` such labels yield at least M distinct unordered solutions.

Each of the three requirements on p occurs often enough simultaneously: for each use a disjoint collection of finitely many prime labels beyond the stated cutoffs. The divisibility is one reduced residue at each prime, of probability `1/(n−1)` under uniform unit measure independently across labels, also conditional on `1 mod 840`. Their expectations can be made arbitrarily large by the divergent reciprocal sum of the primes `3 mod 8` (fixed-AP PNT); each variance is at most its expectation. Thus the union of the three shortfalls has arbitrarily small upper relative density by Chebyshev and fixed-AP PNT, less than the positive lower density in §5. For these fixed labels, take p large after their selection. The distinct chosen small centers give distinct components since the other endpoints exceed the whole finite list. ∎

## 7. Sharp loop threshold at a prescribed prime

Here **do not** count parallel edges as a cycle: collapse to the simple graph on the actual p-slots. Keep the mark but **do not delete any slots**. The threshold is for the upper budget on d at **both** endpoints; the supply below even respects the same budget on `|d|`.

**Theorem.** For any prime `p≡1 mod 4`, at `d≤(5/8) min(n,m)` every simple component is a star or two stars joined at their centers. No deletion assumption is needed. Conversely, for any fixed `η>0` and all sufficiently large such primes, at `|d|≤(5/8+η) min(n,m)` at least `≫_η p` different components have a simple four-cycle whose four packets include both error signs. These components are in **different inverse-label classes mod p**, each containing **no ordinary solution**, even allowing arbitrarily large errors and arbitrary moves retaining one p-slot. In particular, applying the §5 deletion afterwards leaves these components intact. More precisely for an absolute K and `C₀≤C≤p^(1/5)/log p` there are `≫p/C²` such components at `η=K/C`.

**Lower exclusion.** Any A has at most one neighbour `B<p`, since `nB≡A mod p`. For `A≥p`, one has `p≤(n+1)/4`, `k≥3`, so `E=(kn−p)/4≥(11n−1)/16`. If `F≥n+1`, then

    d=(EF−A²)/n ≥ (10n−2)(n+1)/(16n) > 5n/8.

But `F=n` is impossible, and there is at most one F in `[1,n)` by (2). Thus every incident `A≥p` is a leaf in the simple graph; below p there is just a matching and isolated vertices. The mark excludes self-loops such as `A=B=p`; no deletion was used. This proves the claimed structure.

**Supply.** For C in the stated range take

    I={ n≡3 mod 4 : C≤p/n≤2C },
    J={ n∈I : 1/3≤k_n−p/n≤12/5 for some integer k_n≡3 mod 4 }.

Then `|I|≍p/C` and `|J|/|I|=31/60+O(1/C+C²/p)`. Indeed in `t=p/n` a fraction `(12/5−1/3)/4=31/60` of each period four qualifies. In the length integral with weight `p/t²` there is relative variation `O(1/C)` within each period, and the endpoints cost `O(p/C²)`. Counting one class mod 4 in each interval adds `O(C)` to the count error.

For `U=I` or J count ordered pairs `n∈U, m∈I` with `nm≡1 mod p` and `χ_p(n)=−1`. The count is

    (p−1)|U| |I|/(2p²) + O(√(pC) log²p).                         (7)

Indeed expand both indicators in additive Fourier series modulo p with coefficients normalized by `1/p`. For I the ℓ¹ norm is `O(log p)` by the geometric series and invertibility of 4. For J it is `O(√C log p)`: on the frequency block `L≤|4h|_p<2L` (dyadic L, absolute centered residues) translate by `4r` with `r=max(1,⌊p/(4L)⌋)`. The multiplier `exp(2πi·4hr/p)−1` is bounded away from zero there: the absolute centered frequency times `r/p` lies in `[1/8,1/2]`. The translate differs on `O(Cr)` positions since J is a union of `O(C)` step-four intervals. Thus Parseval bounds the block sum of squared Fourier coefficients by `O(Cr/p)=O(C/L)`. Apply Cauchy and sum blocks. In the complete sum over nonzero t put `n=t`, `m=t⁻¹`, and weight by `(1−χ_p(t))/2`. The zero mode gives the displayed main term. For each other mode the untwisted and quadratic-twisted Kloosterman sums are bounded by `2√p` (Weil and the Salié formula; a single nonzero frequency gives a Ramanujan or Gauss sum). This is an auxiliary average at the prescribed p, not an average of solution counts.

The error is `o(p/C²)` uniformly. By symmetry the count with **both** entries in J is at least twice the `J×I` count minus the `I×I` count. Since `31/60>1/2`, for C₀ sufficiently large this gives `≫p/C²` distinct unordered inverse classes `{n,m}` since each occurs at most twice. The main-term margin is only `2·31/60−1=1/30`; the lower bound is asymptotic, not a claim that the inclusion–exclusion test succeeds at small p.

From this **count of candidate classes**, not from the graph, remove all classes supporting an ordinary Type II solution. This costs only `O_ρ(p^(1/2+ρ))` classes for any fixed `ρ>0`: in any ordinary solution write `A≤B`; then `kA=x(1+A/B)≤2x<p`. Either `A≤√p` (at most `√p` classes, since A fixes the class) or `k≤√p` (x fixed, `E E_B=x²` by (1) at zero, test divisors); use the divisor bound. This leaves `≫p/C²` classes, taking `ρ<1/10`. No Type I p-slot can have a nonzero label.

For each survivor set `a=(n+1)/4`, `b=(m+1)/4`. Use all four pairs

    (A,B)=(a+i p, b+j p),     i,j∈{0,1}.

They have four distinct slot vertices since n,m are distinct and in `[1,p)`. At each pair put `x=(p+k)/4`, with the following k's in order:

    k₀₀=max(k_n,k_m),    k₀₁=k_n,    k₁₀=k_m,    k₁₁=3.

Writing `N=n+4ip`, `M=m+4jp`, the relation `NM≡1 mod 4p` gives F integral, and `k>max(p/N,p/M)` gives both E's positive. To check the sizes use the exact identity

    16p d = k N M − p(N+M) − 2p − k.                              (8)

At 00 the bracket `k−p/N−p/M−(2p+k)/(NM)` is negative with magnitude `≤2C+2` for large p. Since `max(N,M)≤p/C`, this gives `|d|/min(N,M)<1/4` for large C. At 01 the bracket is positive and `≤12/5`, since `1/3≤k−p/N≤12/5`, `M>4p` and `(2p+k)/(NM)=o(1)`; thus `d/min(N,M)≤3(4+1/C)/20`. Likewise at 10. Finally at 11 we have `4p<N,M≤(4+1/C)p` and k=3, giving a positive error with

    d/min(N,M) = 5/8 + O(1/C)

by (8), absolute constant. These are the required cycles, choosing C first large enough for fixed η, or using the increasing C with K large enough. A p-slot path cannot leave its inverse class by (1), regardless of error; the removal above therefore certifies barrenness on the **whole** unbounded component. ∎

**Gap.** These examples do not eliminate a global weighted identity. They do show that even an arbitrarily large supply surviving the Jacobi mark and deletion, on both sides of zero, can be exhausted by one-axis components without payment on any slot of those components. At unit error the only useful common slot is already an elementary divisor test. For a proof one would have to force a payable axis (at fixed E this needs `E|A²`, similarly for F), use very different edges, or evaluate an invariant that cannot be supported on the barren components. I have no such evaluation at a prescribed prime; the tied divisor has not been forced.
