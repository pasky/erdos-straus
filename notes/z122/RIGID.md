# RIGID — programming the prime support of a bank of descents

## §0

Result: At almost every hard prime, one can pool both diagonals from `p^{.4+o(1)}` signed chains of `Θ(log log p)` strict PIVOT drops and still miss **every** three-slot payment on **every** level supported on the pool, even with unlimited powers. On the same prime, selected small primes can instead be included, with exact control of the intersection with the prime support of all paying levels.

Label: PROVED rel. Linnik, Siegel–Walfisz, PNT, Mertens, elementary Bonferroni, second derivative and Erdős–Turán estimates, Elsholtz–Tao (ET) Thm 1.1 and §2, and the activation input of [z121 REM §4](../z121/REM.md); §6 also Brun–Titchmarsh. The prescribed-prime programming lemma has a version rel. Dirichlet GRH (Lean-checked, unrefereed; [z84 LIT_SCOUT §2](../z84/LIT_SCOUT.md)).

Scope: Chosen large banks of the diagonals `q_i,Q_i` only, **not all possible starts**. No obstruction to other slots, using factors of the defects, or taking other programs on the same input. The all-sign chains at almost every hard prime need no GRH, unlike the pointwise version. The Siegel–Walfisz route is ineffective; even `N≥1` in §2 needs `log log X≥100 log D` (over 2000 for `C=5`). No finite instance of §§2–5 is claimed. The averages select soluble counterexamples to a forcing step; they give no existence inference for ES at a prescribed prime. No proof or disproof of ordinary ES.

Separate profile obstruction (§7): CONDITIONAL on Hu Thm 1.1 via rational truncated Vojta, rel. z111 BLIND. One can miss all seven ET charts through any fixed polynomial period bound with the actual signs of certain prescribed primes and at most `p^η` prime coordinates changed for any fixed `0<η<1`. All the small primes through `p^{η/2}` are resampled, not retained. Not a prime or an assertion about the banks of §§1–5.

Round two (§§8–9): PROVED, elementary. For every prime `p≡1 (8)` and every `0<u<p/4` with `χ_p(u)=−1` and `w=p−u`, a signed Pell reduction gives (9), (10) and a prime of negative character dividing one of two opposite shifts; a reduced denominator of absolute value one forces ★ (the sign law and unit exit only need `p≡1 (4)`). Only the bounds in terms of Γ in (6), (8) use a bound on the joint gaps; smallness of the reduced shift is relative to Γ. This is not a reduction to a smaller ES input or a general payment.

Review: §§8–9 cross-model [Opus 5.5 round C](../../data/z122/xreview/REVIEW_RIGID_OPUSC.md) `cddbbe7b1` ACCEPT-WITH-FIXES on `3d0b8e824` (hand checks and exact replay through 40000 and samples; no audit of MINIMUM; wording and scope fixes applied); §§0–7 cross-model [Opus 5.5](../../data/z122/xreview/REVIEW_RIGID_OPUS.md) at `d14773e86`, ACCEPT-WITH-FIXES on `5f744709b` §§0–7 (hand analytic checks, symbolic identities, §6 example and supplementary census; dependencies taken as cited). Fixes incorporated including §5's separation bound and §7's scope; [recheck](../../data/z122/xreview/REVIEW_RIGID_OPUS.md) `0c5f45fed` S1 ACCEPT on `899722b1e`.

Triage: BARRIER-SCOPED (§§1–7); NULL (§§8–9, sufficient criterion, WAVES only)

STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | Both the signed chains and §8's initial negative symbol need a negative unit sign, unavailable at a square. |
| F2 numerator 8 | No inference from launches to payment even at 4. We test actual 4-slots on both sheets; §9 uses a 3 mod 4 prime, not necessarily 7 mod 8. No even-multiplier conclusion or inference at 8/131, 8/241 or the C-even zeros. |
| F3 composite zeros | The prime mean and sign supply are used at primes. The round-two coprime columns use prime p as well. No claim for 4545, 105 or the composite ★ panel. |
| F4 restricted zeros | The blacklist comes from **all** solutions, not the ★, one-field, prime-diagonal or López lines. In particular no forced prime-diagonal conclusion at 3361 or single-line conclusion at 2521 or 409; §9's special hypothesis requires an actual factor of `p+1` in the indicated class as a consequence, so it cannot hold at a ★ zero. |

**Screen.** I tried to use the common arithmetic of the misses rather than the last sign of one chain. The issue is global: even the actual tied divisor tests across all recombinations of many *different* products can be simultaneously empty. Unlike [z111 BLIND](../z111/BLIND.md) this is at the same integer in every local coordinate. Unlike [z121 REM §7](../z121/REM.md) it is a joint obstruction across a power-sized set, but it does not follow a single start through nonterminal moves that insert fresh factors. Unlike [z121 FREE](../z121/FREE.md) we impose no particular short charges. No BM sufficiency, character-to-class step, signed reflection, auxiliary asymptotic for the number of winners or relaxation transport is used.

## 1. Quantifiers

Use the notation of [z121 PIVOT §7](../z121/PIVOT.md):

    q=4st−1,   Q=4uv−1,   w=qu−pt,   r=4vw−q=qQ−4vtp.

A bank consists of positive-integer chains of sites `i=0,…,N−1`, with `t_i=4^{i+1}`. Here `χ_p` is the Legendre symbol. All sites satisfy `χ_p(q_i)=−1`, `w_i` odd, `1<r_i<4w_i`, `p>16 max(w_i,r_i)²`; so `v_i` is least and the prefixes are active by REM §4 (itself using z120 UNWIND §9). Since `w_i` is odd and `t_i` dyadic they are at the fixed-product floor of REM (3). The steps are PIVOT (7), with the indicated divisibility, dyadic correction and strict defect drop:

    v_i δ_i | q_i,   q_{i+1}=δ_i Q_i ≡−1 mod 16t_i,
    u_{i+1}=q_i/(v_i δ_i),    w_{i+1}=4w_i−q_i/v_i=r_i/v_i.           (1)

Write `S` for the union of prime supports of **both** `q_i,Q_i` over every site of every chain. This contains the support of the `v_i,δ_i` on retained transitions and `u_i` for `i≥1` by (1), **not** necessarily the support of `u_0`, `s_i`, `w_i`, `r_i` or the extra `w_N` in the construction. Only levels supported on S and the three slots below are covered. A level `m>0`, `m≡3 mod 4`, pays if one of

    (p+m)/4,          p(1+m)/4,          p(pm+1)/4                     (2)

is a denominator of any actual ES solution. These are [z121 ESCAPE (3)](../z121/ESCAPE.md)'s three tests for `p∤m`; (2) also defines the convention without that guard. In particular every Type II terminal diagonal pays (the middle slot), and the ordinary and inverse shifts of the two ET types pay (first and third slots). Let `Π_p` be the set of prime divisors of **all** paying levels.

**Theorem.** For a relative density-one set of primes in the six Mordell classes, the following holds, with `N≍log log p`. For **any**

    A ⊆ Π_p ∩ [1,p^.01]

there is a bank of `p^{.4+o(1)}` distinct starts with `S ∩ Π_p = A` exactly. Its final defects are `p^{.4+o(1)}`. Thus the levels paying among arbitrary products of primes in `S` (unlimited reuse) are exactly the paying levels supported on `A`. In particular `A=∅` excludes *every* (2) in the pool. At almost all these primes one can instead include a paying level.

**Programming lemma.** Replace `Π_p` in the support assertion by *any* set `Π` of at most `(log p)^10` odd primes, possibly chosen after seeing p. The support assertion holds simultaneously for all these choices at almost every hard p, and at **every sufficiently large** hard p relative to Dirichlet GRH. One may require `ℓ | q_0` at `p^{.4+o(1)}/ℓ` starts for each `ℓ∈A`, each such collection avoiding every other prime of `Π`. In the GRH version no pointwise size bound for `Π_p` is assumed or proved.

*Deduction.* The number of ordered solutions at almost every prime is at most `(log p)^6`, by ET Thm 1.1, Markov and PNT in the fixed progressions. Sorting the denominators gives `x≤3p/4`, `y≤2px`, `z≤pxy` by positivity and integrality. Each denominator determines at most three candidate levels in (2), each of polynomial size; hence `|Π_p|≤(log p)^10` eventually there. For the last sentence of the theorem, take any fixed prime `f≡3 (4)`, `f>7`. If `p≡−1 mod f`, level f pays since the residual at the middle slot is `f/[p(f+1)/4]` and 1 and p are opposite divisors. Almost all hard primes admit such an f below `p^.01`: apply the fixed-AP PNT to finite sets and use divergence of the sum of prime reciprocals in that class. This comparison does not imply a solution at a given p.

Even an arbitrarily high *fixed* lower bound on all seven ET periods is compatible with the barren bank: for any fixed `B′≥7` take `p≡1 mod lcm(840,1,…,B′)` and `p≡−1 mod f` at one prime `f>B′`, `f≡3 mod 4`. Use ET's unit-square exclusion as in [z78 WILD_ES §6](../z78/WILD_ES.md). The theorem applies to almost all primes in this positive-relative-density progression; the payment elsewhere is explicit.

## 2. A flexible set of auxiliary primes

We prove the programming lemma. The modulus on the first rounding variable will contain at most one large prescribed prime. The rest of the construction uses `p^{o(1)}` moduli, including a small-prime condition that makes **all** the diagonal forms simultaneously nonvanishing. Constants below need not be optimized.

Work on `X<p≤2X`, `H=log X`, `l=log H`. Take a fixed integer `C≥2` such that Linnik supplies a prime in every reduced class mod `m` below `m^C` for sufficiently large m. Put

    D=10^6(C+2)^4,    N=⌊l/(100 log D)⌋,    E_i=10^5 C·D^i,
    M=100N,     P=∏_{3≤ℓ≤M, ℓ prime} ℓ,    L=4t_N.

For X large `P,L≤H` by PNT and the choice of N, `Σ_{i<N} E_i≪_C H^.01`. We will use auxiliary primes **outside Π**:

* distinct `b_i≤H^{42 C}`, `b_i≡5 mod 8`, `b_i≡1 mod P`, `0≤i<N`;
* distinct `h_i≤H^{42 C}`, `h_i≡1 mod L`, `χ_p(h_i)=−1`, `0≤i≤N`;
* `H^{E_i}<v_i≤H^{2 C E_i}`, `v_i≡1 mod 4`, `v_i≡(−1/4)^i mod P`, `0≤i<N`.

All are larger than M and mutually distinct. Here `v_i` denotes the unscaled choice, until the sign repair below. To make candidate pools of size `⌈H^20⌉` for each of b and h, combine 1 mod P with distinct allowed odd residues in `[H^30,2H^30]` modulo the next dyadic power above `H^40`; then use Linnik. The h and b pools are disjoint by their mod-8 conditions. For each v use the stated class mod P and distinct residues 1 mod 4 in `(H^{E_i},2H^{E_i}]` modulo the next dyadic power above `2H^{E_i}`. The bounds follow from the modulus sizes and the v ranges are disjoint.

For almost every prime in the interval a quarter or more of the h pool has negative sign. Indeed the mean square of the sum of the signs divided by the pool size squared is `o(1)`; the diagonal is immediate, and off the diagonal the average of each sign product is `o(1)` uniformly by reciprocity and Siegel–Walfisz at modulus `h h'≤H^{84 C}` (take the log saving larger than `84 C+10` before summing classes). Restriction to hard primes loses only a fixed factor. For the prescribed-p version, instead take h from `(H^60,2H^60]` with `h≡1 mod L`: the standard Dirichlet GRH prime-sum estimate gives log-weighted negative mass `H^60/(2φ(L))+O(H^30 log²(p L H^60))` by projection to 1 mod L and weighting with `(1−χ_p)/2`, as in PIVOT §7. Here the range lies below `H^{42 C}` and the b pool is selected avoiding the chosen h's. In either version removing the entire `Π` still leaves the required supply.

## 3. Congruences and the rounding strip

Use N iterations of (1) but retain only the first N sites; iteration N supplies the small last error. Initially let `x=q_0≡−1, y=u_0≡1 mod L`. Take `δ_i=b_i^a`, `0≤a<t_{i+1}`, congruent to `(1−4u_i v_i)^{-1} mod 4t_{i+1}`. Compute successively modulo L, where all divisions are by odd numbers. This works since 5 mod 8 generates the units 1 mod 4 at each dyadic precision by successive squaring. We have `δ_i≤H^{E_i/10}`. Impose

    h_0 | y,    v_i δ_i h_{i+1} | q_i     (0≤i<N).

These are single progression conditions on x and y separately, as in PIVOT: the q's alternate between affine functions of x and of y, with

    q_1=δ_0(4v_0 y−1),    q_{i+2}=δ_{i+1}(4v_{i+1}q_i/(v_iδ_i)−1).

Their slopes are units at the fresh imposed primes; division is integral by induction. All `h_i|u_i`. The slopes of every `q_i,Q_i` have only 2 and auxiliary primes in their numerators and denominators. In particular they are units at every prime of `Π`.

For the blank collection impose `x≡−1/2, y≡1/8 mod P`. Then every `q_i,Q_i` is `−1/2 mod P`: `δ_i≡1`, `v_0≡1` and the two-step affine recursion becomes `q_{i+2}=−q_i−1`. This handles even the small primes where a union bound over the forms would fail. For a collection marking a single `ℓ∈A`, impose `x≡0 mod ℓ` instead at ℓ if `ℓ|P`, or add it if `ℓ∤P`. Write `e=1` in the blank case and `e=ℓ` otherwise. The final progression steps `a_x,a_y` have sizes `e p^{o(1)},p^{o(1)}` respectively, by the sum of the `E_i` and `P,L≤H` (an omitted duplicate factor `ℓ|P` costs at most H). They are units at primes of `Π` above M other than the mark.

Exactly as in PIVOT, expansion of `w_{i+1}=4w_i−q_i/v_i` gives

    w_N=4^N[(x−γ)y−pt_0−αx−β],    F(x)=(pt_0+αx+β)/(x−γ)

with rational coefficients `|α|,|β|,|γ|≤p^{o(1)}` by the affine recursions. Use the strip

    √p≤x≤2√p,    Δ< y−F(x) <2Δ,     Δ=p^{−.1}/4^N.                  (3)

We count pairs in these progressions with nominal mass `Z=√p Δ/(a_x a_y)=p^{.4+o(1)}/e`. The following sieve changes the count by at most a subpower factor. No dependence between choices for different marks is needed.

## 4. Keeping all unmarked factors out

First impose avoidance only at primes `s∈Π`, `M<s≤Y₀`, other than the mark, where

    R=2⌈10^5 l²⌉+1,    Y₀=p^{.01/R}.

For each s the vanishing of one of the `2N` affine forms `q_i,Q_i` cuts out a fraction `g(s)≤2N/s` of residue pairs. For squarefree d composed of these primes extend g multiplicatively. The exact number of bad residue pairs mod d (bad at each prime) is `g(d)d²≤(2N)^{ω(d)}d`.

Here are the discrepancy details. In any further pair of progressions with steps `a_x d_x, a_y d_y` we count (3) by the fractional part of `(y_*−F(x))/(a_y d_y)` with `y_*` the prescribed y residue. The interval length is `Δ/(a_y d_y)`. In x-progression indices the second derivative has absolute value `p^{−.5+o(1)} e² d_x²/d_y`, since `|F''(x)|≍p^{−.5}`. The number of indices is `p^{.5+o(1)}/(e d_x)`. Thus through frequencies `p^.13`, the classical second derivative estimate and Erdős–Turán give normalized discrepancy at most

    p^{o(1)}[p^{−.13}+p^{−.185} e d_x/√d_y+p^{−.25}√d_y].          (4)

This applies for the step sizes used below (`e d_x≤p^.21`, `d_y≤p^.2`). The main count is `Z/(d_x d_y)` with endpoint rounding error `O(1)` in addition to the discrepancy error. For `d_x=d_y=d≤p^.01`, summing over the bad pairs gives count

    Z g(d) + O((2N)^{ω(d)} p^{o(1)}[p^.37/e + p^.315√d + d]).       (5)

For example the second term of (4) costs `p^.315/√d` per pair, not per input. The third term is smaller here since `e≤p^.01`.

Bonferroni to odd depth R gives a lower bound. All d are `≤p^.01`, `(2N)^R=p^{o(1)}`, so the total error in (5) is `≤p^{.38+o(1)}`. By Mertens `Λ=Σ g(s)≤4l²` eventually. The full product is `≥exp(−2Λ)`, since each `g(s)≤1/2`; the omitted elementary symmetric tail is `≤Σ_{j>R}Λ^j/j!=o(exp(−8l²))`. Hence at least `Z exp(−8l²)/2` pairs survive, since `Z≥p^{.39−o(1)}`.

For each remaining `s∈Π`, `Y₀<s≤p^.2`, other than the mark, one form vanishing imposes just one residue in one coordinate. By (4) with `(d_x,d_y)=(s,1)` or `(1,s)` it costs `Z/s+O(p^{.37+o(1)})`. For larger s use `O(1+√p/s)` possible integers in the constrained coordinate. Each gives `O(1)` pairs by (3), since `|F'|≍1`. Thus removing all remaining conflicts costs at most

    2N (log p)^10 [ Z/Y₀ + O(p^{.37+o(1)}) ] = o(Z exp(−8l²)).

This count is for actual x,y at the given p. The blank collection has `p^{.4+o(1)}` starts, and the collection for ℓ has `p^{.4+o(1)}/ℓ`; the upper bounds follow already from (4) without extra restrictions.

## 5. Site checks, signs, and the escape

By (3), `w_N≍p^.4`, `y≍√p`. The unscaled `q_i,u_i` lie between `√p H^{−E_i/4}` and `√p H^{E_i/4}` for `i≤N`, using `E_N=10^5 C D^N`: the cost per recurrence step in either direction is at most `H^{(2C+2) E_i}`, absorbed by the growth factor D. Backwards `w_i=(q_i/v_i+w_{i+1})/4>0` and `w_i∼q_i/(4v_i)` for `i<N`. Indeed `√p H^{−(2C+1) E_i}≤q_i/v_i≤√p H^{−3 E_i/4}`; backwards induction gives `w_j≤√p H^{−E_j/2}` through `j=N` since `H^{O(E_N)}=p^{o(1)}` and `w_N≍p^.4`.

Choose `λ_i=1` or `h_i` to sign `λ_i q_i` negatively and replace `(q_i,u_i,v_i)` by `(λ_i q_i,u_i/λ_i,λ_i v_i)` (at N just the first two). All `Q_i,w_i` are unchanged, (1) holds with `δ_i` replaced by `λ_{i+1}δ_i`, and the prime support **inside Π** does not change. At the retained sites the new defects `λ_i v_i w_{i+1}` lie strictly between 1 and `4w_i` since

    λ_i v_i w_{i+1} ≤ √p H^{42 C+2 C E_i−D E_i/2} < √p H^{−(2C+1)E_i} ≤ q_i/v_i < 4w_i.

This also applies at `i=N−1`, where the upper bound follows directly with room from `w_N≍p^.4`. In succession they strictly decrease because each `v_i>4`. Also `p>16 max(w_i,r_i)²`. This verifies the asserted sites; the last defect is `p^{.4+o(1)}`. Different x give distinct signed first diagonals since the two possible size intervals are disjoint. Pool the blank collection and the requested marked collections. This proves both results. ∎

**What the construction leaves open.** The proof is adversarial: to make the bank barren we blacklisted the actual paying prime support, not all nonresidues. Conversely, exposing a chosen prime of that support need not expose the other prime factors of a paying level. Even a bank that exposes *every* prime up to `p^.01` by taking additional starts would still need a payment with that smooth support. A sign on each start and the number and order of defect drops do not make that inference.

## 6. The square-root cutoff for an alternative pool

A concrete seam for a different selection rule is visible without averaging (motivation: Assessment; identities: PROVED, elementary). In (1), `v_i|r_i` and `q_i/v_i<4w_i<√p`. Thus both factors `v_i,q_i/v_i` are below `√p` at an outgoing signed step in this regime. On the terminal side take a Type II tuple `4abd=p+e`, `ce=a+b`, `a≤b`. Then **both** `e` and `f=4acd−1` pay (2), and

    ef=p+4a²d ≤ 2p+e.

If a pool exposing every prime below `p^{1/2−ε}` misses, an existing Type II tuple must have a prime at least that large in **each** of e and f. For fixed `0<ε<1/6` the two cofactors together are then `O(p^{2ε})` and each large prime is unique, counting multiplicity. Indeed `e≤a+b≤2ab` gives `e≤p`, and three large prime occurrences exceed `3p` eventually. At the exact cutoff `√p`, both e and f are themselves primes: a nontrivial extra factor would be odd and at least three, giving `ef>3p`. Moreover

    |e−f| < (ef−p)/√p = (f+1)²/(4c²d√p) ≪ √p/(c²d).

The strict inequality follows by subtracting `√p |e−f|` from `ef−p`. At `p=141649≡529 mod 840`, the tuple `(a,b,c,d)=(111,320,1,1)` indeed has `e=431, f=443`, and even `4bcd−1=1279`, all prime and above `√p` (direct substitution and trial division up to the square roots; largest required divisor 376). This is not a failure of a pool through `√p` across *other* solutions: `m=23` pays in the middle slot, with the opposite divisors `3p` and 1 of `6p` (`3p+1=23·18476`).

**Rarity of even one such Type II tuple.** In `X<p≤2X`, at most `O(X/log² X)` inputs have any tuple with e,f prime and both above `√p`. Put `H=log X`. Since `f,e≤3√p`, `cd≪√X`. For `cd>H^4` count the `O(√X/(cd))` possible a and then `O(1+√X/(c²d))` possible e by the inequality. The sum is `≪√X log² X+X/H²` since `1_{cd>H^4}≤(cd)^{1/2}/H²` and `Σ c^{−5/2} d^{−3/2}<∞`. For `cd≤H^4`, Brun–Titchmarsh gives `≪√X/(φ(4cd) H)` possible primes `f≡−1 mod 4cd`. At each f the interval for e has upper length `C√X/(c²d)` with log comparable to H, so the prime count costs `≪√X/(c²d H)` by Brun–Titchmarsh again. The product sums to `O(X/H²)` since `φ(n)≫√n`. Each tuple fixes p. This rarity is **not** a pointwise exclusion.

This is a restriction on a *supplied* solution, not a way of producing one. A remaining test is to exploit the matching `ef−p=4a²d` and `f+1=4acd` near this seam, or to force a slot using new factors introduced in a reset rather than a divisor of the old pooled diagonals. No exclusion here of fresh diagonals or of the union over **all** programs.

## 7. A separate limit of square-mimicry arguments

**Conditional profile lemma.** Fix `K≥1, 0<η<1`. For every sufficiently large prime p that is a square unit at every prime through a sufficiently large absolute B, there is a profinite unit missing **all** reduced ET classes at periods `m≤T=p^K`, with the quadratic signs of p at every odd prime other than p and equal to p as a full local integer at all but `≤p^η` primes. Use the seven indexed rows of [z78 WILD_ES §6](../z78/WILD_ES.md), splitting roots. This includes every search on those seven rows through that bound, **not** unrestricted periods in the same profile. This is stronger agreement in *number of coordinates* than just the signs in BLIND, but a single changed coordinate can destroy an actual payment. Every prime through `p^{η/2}` is resampled and almost surely differs as a full local integer. There is no promise of agreement modulo any given small modulus; agreement there could only be incidental. Even above that threshold some edits are allowed. The obstruction is to forcing from the signs and exact large-prime data **tolerating these exceptions**, not to arguments requiring all those data without exception. Here alone assume [Hu Thm 1.1](../z108/HU.md) (conditional on rational truncated Vojta, unrefereed), plus [z111 BLIND §§1–3](../z111/BLIND.md).

**Deleting digits.** For any fixed `D≤T` the number of indexed classes at all `m≤T` with `D|m`, `(D,m/D)=1`, that contain p modulo `m/D` is `p^{o(1)}`, uniformly in D. In fact reconstruct the positive ET parameters over the rationals using the same table. In I1 set `c=(p+f)/(4ad)`; in I2 and I3 set `d=(p+f)/(4ac)` and `a=(p+f)/(4cd)` respectively. In all three take `e=(4a²d+1)/f`, `b=(pe+1)/(4ad)=ce−a`; in I2 use `e=(ap+af+c)/(cf)`, in I3 `e=((p+f)²+4c²d)/(4c²df)`. The undeleted congruences clear all denominator primes outside D, including in e (in I2,I3 use `b=ce−a`). In I4 and II1 take `c=(a+b)/e` and `d=(pe+1)/(4ab)` or `(p+e)/(4ab)` respectively. In II2 take `e=(p+4a²d)/f`, `b=(pc+a)/f`; in II3 `c=(p+4a²d+e)/(4ade)`, `b=(p+e)/(4ad)`. Thus in each row all denominators divide a fixed power of D: each displayed denominator before cancellation divides a fixed power of the period, except quotients already integral by the row's divisor tests or dealt with by the alternative formulas. All heights are polynomial in p for fixed K.

Consequently multiplying the three rational denominators of the ES expansion (I: `acd,bcd,pabd`; II: `abd,pacd,pbcd`) by a common `D^C` for a sufficiently large absolute C gives positive integer denominators at `4/(pD^C)`. Hu bounds these triples by `p^{o(1)}`. Each triple fixes the ratios `a:b:c`, hence a primitive positive integer vector of polynomial height. Writing `(a,b,c)` as λ times this vector leaves `λ²d=d₀` fixed of polynomial height. The reduced denominator of λ divides `D^C` by primitivity, and its squared numerator divides `D^C` times the numerator of `d₀`. This costs only divisor-many choices; the root splitting in I3 costs at most `2^{ω(m)}`. This proves the deletion bound.

**Sparse correction.** Through `Y=p^{η/2}` draw a safe BLIND path with the required signs: use Haar squares through B conditioned on good potential (probability ≥1/2), then draw uniformly from the allowed branches of the required sign (ambient measure ≥1/4). At each next prime `q≤T` examine classes E whose period `m=q^a u` ends at q and whose old part on u holds, and put `w_q=Σ_E 1/φ(q^a)` over these. Stop on `w_q>1/4`. Otherwise keep p at q if possible, and if not, sample uniformly on the required sign avoiding all active classes (at q=p always replace and use either sign). This fresh set also has measure ≥1/4. Leave primes beyond T unchanged.

On histories reaching q any simultaneous compatible prescription on old primes has probability bounded by twice the product, over the maximal prescribed powers `s^j`, of `1_{p matches}+4/φ(s^j)`. This follows by conditioning one step at a time; the factor two covers the initial conditioning. In the expansion for a pair of active classes let U be the product of those maximal powers charged to the second summands. The two deleted old parts `U₁,U₂` divide U. For fixed `q^a,q^b,U,U₁,U₂`, the deletion bound at `q^a U₁,q^b U₂` costs at most `p^{o(1)}` pairs. Hence

    E[1_{reach q} w_q²] ≤ p^{o(1)} (Σ_{a≥1} 1/φ(q^a))²
                           · Σ_{U≤T²} τ(U)² 4^{ω(U)}/φ(U) ≤ p^{o(1)}/q².

The last sum is subpower by the divisor bound and harmonic summation. Thus stopping has probability `o(1)`. For edits above Y other than q=p an active class must also match p at q. Now delete just the old part U: for fixed U the count is `p^{o(1)}` **already summed over q**, since each class determines its last prime. The same harmonic estimate gives expected edits above Y at most `1+p^{o(1)}`. Markov proves the assertion. This argument cannot set the number of edits to zero; its use of a subpower upper bound does not supply a lower bound.

## 8. Round two: reducing the large entries of the joint Farey extremum

The balanced pair of displaced centers in the director's ORDER lead is not the whole simultaneous minimum. [MINIMUM §§7–10](MINIMUM.md) at `3c564d073` treats that pair and the equal-defect argument. Here I take the **unbalanced** branch of its §9. The reduction and signs below are at the actual p. I use no assertion that a particular branch is supplied. Notation in §§8–9 is local: S here is a ceiling, not the set of §1; C and `h_i` in §9 are not §2's Linnik constant and auxiliary primes.

Take `p≡1 (8)` prime, `u+w=p`, `χ_p(u)=−1`, `S=⌈p/(4u)⌉≥2`. Thus `u<p/4`, `w>3p/4`, `χ_p(w)=−1`. Use the extended labels

    E=4Su−p,  K=[−1/p]_{4u},   R=(pK+1)/(4u),  F=SK−R,
    W=4w−p,   H=[−1/p]_{4w},   V=(pH+1)/(4w),  G=H−V.

Brackets are positive residues. `R,V` are the positive inverses of `4u,4w mod p` below p, hence `V=p−R`. By `pF=ER−S` and its mate the cleared primary gap is `FW+GE−EW=1−3S`. Write `B=FH+GK−KH=SKH−RH−VK` and suppose both gaps have absolute value at most Γ. Put

    t=2u−p,  z=2R−p,  j=(tz−1)/p,     Q(P,T)=(S−1)P²−S T².

Here j is integral, `K=p+t+z+j`, `H=p−t−z+j`. Define `ν=Q(p,t)`, `ν′=Q(z,j)`, `b=(S−1)pz−Stj`. Then

    ν=4Suw−p²≡−1 mod 8,   ν−ν′=B+2S−1=:D,   νν′−b²=−S(S−1).

Here uw is even. Expand `KH=(p+j)²−(t+z)²` and `RH+VK=p(p+j)−z(t+z)`, using `pj=tz−1`. The norm determinant uses `pj−tz=−1`. Consequently `2ν−D±2b` are signed factors of the nonzero integer `D²−4S(S−1)`; `4S(S−1)` lies strictly between consecutive squares. As `max(|D|,2S)≤5Γ/3`, adding the two factors gives

    0<|ν|≤(5Γ/3+1)²/4.                                               (6)

**Actual reduction.** Act on `(p,t)` by powers of

    L=[2S−1, 2S; 2(S−1), 2S−1],      (P_i,T_i)=L^i (p,t),
    x_i=(P_i+T_i)/2,    x_{−1}=w,   x_0=u.

Columns are understood. This integral determinant-one matrix preserves Q, so `P_i,T_i` are coprime odd integers. We have

    P_i=x_{i−1}+x_i,    T_i=x_i−x_{i−1},   P_{i+1}=4S x_i−P_i,
    x_{i+1}=(4S−2)x_i−x_{i−1},       P_i≡(−1)^i mod 4.                 (7)

The first step `P_1=E` is positive below p. Take the first m minimizing `|P_i|` over `i≥0`. It exists and `m≥1`; up to but not including m the `P_i` are positive and strictly decreasing. Indeed the recurrence of x holds for P as well. Once two successive positive entries stop decreasing, all subsequent entries increase strictly after them; after a first negative entry all subsequent entries are negative with strictly increasing magnitude. In particular `x_0,…,x_{m−1}` are positive: `x_{m−1}=(P_{m−1}+P_m)/(4S)>0` even if `P_m<0`. The first-minimizer convention handles a possible tie `P_{m+1}=−P_m` (e.g. `p=41,u=6` gives `41,7,1,−1,−7`).

At m both neighboring absolute values are at least `|P_m|`. Since the neighbors are `(2S−1)P_m±2S T_m`, either `|T_m|≥|P_m|` or `|T_m|≤(1−1/S)|P_m|`. In the first case `|ν|≥P_m²`; in the second `ν≥(1−1/S)P_m²`. This yields a reduced **integer shift**

    0<|P_m|≤√(2|ν|)≤(5Γ/3+1)/√2.                                  (8)

In particular `|ν|<9(1−1/S)` forces `|P_m|=1` by oddness, hence ★ by §9. This includes the `ν=−1` exit of MINIMUM §9.

## 9. Sign propagation, the unit exit, and forced private factors

**Exact sign.** While `i≤m` and `P_i>0`,

    (x_i | P_i) = −(−1)^{i(i+1)/2}                                 (9)

with Jacobi symbol. In fact (7) gives `(x_i | P_{i+1})=(x_i | P_i)` at a positive next denominator: the quadratic character with positive numerator `x_i` is even and periodic modulo `4x_i`, and the two arguments are opposite there. Replacing `x_i` by `x_{i+1}` costs `(-1 | P_{i+1})=(−1)^{i+1}`. Start at the prescribed sign. If `P_m<0`, the very last comparison is instead `(x_{m−1} | |P_m|)=(x_{m−1} | P_{m−1})` by congruence without negation.

Define `f_0=0,f_1=1` by the recurrence in (7), `h_i=f_{i+1}−f_i`, `c_i=f_{i+1}+f_i`, `a_i=f_{i+1}−(2S−1)f_i`. Then `L^i` has diagonal `a_i`, off-diagonals `2S f_i,2(S−1)f_i`. Halfway along the descent the following **ordinary products** hold:

    p+P_{2i}   = 2 a_i P_i,             p−P_{2i}   = −4S f_i T_i,
    p+P_{2i+1} = 4 S h_i x_i,           p−P_{2i+1} = c_i(P_i−P_{i+1}).  (10)

Indeed take the first rows of `L^{−i}±L^i` and `L^{−i}±L^{i+1}` at the middle column, using `L^{−i}+L^{i+1}=h_i(I+L)` and `L^{−i}−L^{i+1}=c_i(I−L)`.

**Unit exit (PROVED).** If `P_m=1` then m is even, and (9) at denominator 1 forces `m≡2 mod 4`. Hence `P_{m/2}≡3 mod 4` is a positive divisor of `p+1` by (10). If `P_m=−1`, m is odd and the last sign comparison forces `m≡3 mod 4`. Thus `c_{(m−1)/2}≡3 mod 4` is a positive divisor of `p+1` by (10), since `c_i≡(−1)^i mod 4` by the recurrence. In either case write `p+1=(4C−1)z₀` using a prime divisor `3 mod 4`; `Cz₀,pCz₀,pC` are a genuine ★ solution.

**Paired supply away from the unit.** At any `1≤j≤m`, in particular at the reduced shift, the two distinct integers `p+P_j,p−P_j` together contain a negative prime. For `j=2i` the two indicated factors are `a_i,−T_i`; for `j=2i+1` they are `x_i,c_i`. They are positive, smaller than p and have opposite signs at p. Indeed use (10) and the decreasing magnitudes for positivity and bounds (at odd j, `c_i<p` follows from the even positive difference `P_i−P_{i+1}≥2` in (10)). Reduce the recurrence modulo p: `T_i≡a_i t`, `x_i≡c_i u` because `x_{−1}≡−u`. Both `t` and u are negative in character since `t≡2u mod p`, `p≡1 (8)`. The negative factor therefore contains a negative prime, necessarily private to that shift since the two shifts have gcd 2. At `j=1` this is just `u|p+E`. The two whole shifts have **equal** sign `χ_p(P_j)`; (10) selects opposite signs only on cofactors of **different** integers. One cannot pool those primes into a single paid ratio. The unresolved step even at a reduced shift below the least nonresidue is to exploit the Jacobi law (9) at the moving denominator, not to read it as a negative Legendre sign at p.
