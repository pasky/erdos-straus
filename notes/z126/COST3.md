# COST3 — the two labels a twelve-switch descent must be able to change

## §0

Result: For any fixed multiplicity one can prescribe non-padded threes of **all** switch allocations (using tape exchange) at fixed prime diagonals, including both symmetric and asymmetric covers at the **same** diagonal, at infinitely many soluble hard primes where every ordinary payment needs a label of superpolylogarithmic signed rational height. Corollary: even pooling every three whose turns on one tape have height `≤exp((log p)^α)`, `0<α<κ<1/4`, cannot pay by bounded-depth factor-free Euclidean gates.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8–10, [MINWIND](../z115/MINWIND.md) §1, [SWITCH](../z121/SWITCH.md) §§1–2, [SPLICE](../z120/SPLICE.md) §§1–2 and [COST](../z123/COST.md) (4) for the graph dictionary; ET as in [z78 WILD_ES](../z78/WILD_ES.md) §§6–6.2, [BLIND](../z111/BLIND.md) §§1–3, [STEER](../z111/STEER.md) §§2–4 including its z78–79, local lemma, digit energy, Bertrand, clean-scale and log-free density inputs, quadratic reciprocity, Dirichlet, Siegel–Walfisz, fixed-progression PNT and Mertens. Ineffective. §7 finite checks: illustrative EVIDENCE, inline replay. No priority claim.

Scope: Counterexamples to descent rules, not to ES. **Not** the implication “a three implies ES”, nor an obstruction to using all threes of unrestricted height. On the examples the unrestricted odd minimum is one. No assertion that a particular symmetric return minimizes through its center or among symmetric returns. Access to all divisors of `p+1` already defeats the depth obstruction.

Review: cross-model, three Opus reviews of `95a256832`, all ACCEPT-WITH-FIXES. [A](../../data/z126/xreview/REVIEW_COST3_OPUS.md) (`9266bfba2`): §§1,3,7 and interfaces; bounded (2) comparisons at 5,13 (not exhaustive for `(1,5)`), two toy (6) checks including nonempty branches, both prime examples with portal checks, 4545 and 3361. [B](../../data/z126/xreview/REVIEW_COST3_OPUSB.md) (`b8fa004c1`): §§2–5 including the compressed potential and STEER interface, §6 height argument (preprocessing in outline); §2 bookkeeping at 745 tuple/split instances, not the size threshold; two prime examples, 40 additional plantings, toy (6) through cofactor 48 with no compatible atom, 4545 snippet. [C](../../data/z126/xreview/REVIEW_COST3_OPUSC.md) (`4f5cbffda`): §6 and theorem assembly with §§2–5 as inputs; both prime examples including run and digit recovery, marker checks on the `w=38` pair, 4545 snippet. Upstream geometry and STEER internals not re-audited. A R1–6, B F1–5 and C fixes 1–6 addressed below; changes including the new inline replay not independently reviewed.

Triage: BARRIER-SCOPED / METHOD-CX (joint height and supply theorem)

STATUS delta: none

| Screen | Use |
|---|---|
| F1 odd squares | The odd sheet uses EISEN (5); the new imposed digit is nonsquare (§3). Unit squares start the avoidance proof, not a payment. |
| F2 C-even / 8 | No numerator-eight transport. The two shears produce 4; no even multiplier follows, in particular not at 241. No claim at 131 or on the C-even zeros. |
| F3 composites | Even a three with an all-unit positive rectangle need not shorten to a formal one: 4545, §7 and EISEN §§6,9. Prime factor allocation in §6 and prime transfer in §5 are essential. |
| F4 restricted | Both types, all seven periods; no necessity of ★, López or `II₁`. At 3361 the non-symmetric `(1,290,29),(841,10,29)` is allowed. The selected primes have ★ elsewhere. |

I tried to shorten at the common diagonal, then across different diagonals by changing both exterior labels. The obstruction below applies even if the two new labels are **not** turns of any input. The averages select soluble counterexamples to a method; they do not prove any existence statement at a prescribed prime. No finite-menu, character-to-class, signed-reflection or local-global sufficiency principle is assumed.

## 1. Statement and the three shapes

For a unit `x mod p` write `h(x)` for the least `max(|A|,B)` over **signed** rational lifts `A/B` with `B>0`, `p∤B`. Put `h(0)=1`. We use the normalized positive tapes of SPLICE, starting and ending in A, with

    A=[1,0;2,1],   B=[1,−2;0,1],   H=[0,1;p,0],    H F = G H.

A diagonal of a pair is `|F₂₂|` or `|F₁₁|`; both can be read as `|F₂₂|` by reversal. A turn is the projected label at a change of letter: for bottom row `[c:d]` of the preceding prefix take `c/(2d)`; its other coordinate is `d/(2c)`. Both are units at actual turns, and along an A-run the former increases by one, along B the latter decreases by one. Use the same convention on both normalized tapes. Reversing the path negates the corresponding turn coordinates. All of this uses SWITCH §§1–2; in particular each run has length `<p`.

**Theorem.** Fix any `0<α<κ<1/4` and positive integer J. There is a constant `Q=Q(J)` such that infinitely many primes `p≡1 (840)` have all the following properties:

1. At each of J distinct fixed prime diagonals `q≤Q`, there is a `(1,5)` based winding-three return, a symmetric `(3,3)` and at least J asymmetric `(3,3)` returns. At each of J further fixed prime diagonals `q≤Q`, there are at least J `(2,4)` returns. The allocations count B-runs on the two tapes; symmetric means `G=rev F`. None of these returns visits either portal internally, even after retiming. Exchanging `(F,G)` to `(G,F)` gives `(5,1)` and `(4,2)` as well: `H²=pI`, the diagonal set is unchanged and the portal exclusion below still applies.
2. There is a winding-one return, but in **every** representation of either ET type, writing

       ce=a+b,     4abd=pe+1 (I)    or    4abd=p+e (II),

   for **every** `k|d` one has

       max(h(ka), h(kb)) > exp((log p)^κ).                          (1)

   In II the two arguments are the two exterior A powers on one tape of an output (EISEN (7), with the usual coprime split). In I they are the two opposite starts of the signed axis test (SWITCH §2). The bound does **not** require private gaps, or any of the four gap lengths to be below p in I.
3. Set `R=exp((log p)^α)`. Take **all** based winding-three pairs at p with every turn on **one** tape of height `≤R` in its first coordinate. This includes all pairs having a diagonal `≤R/2`. Give a procedure their complete lists of powers on **both** tapes, p and every integer of magnitude `≤R`. With arbitrary selection and binary `+,−,×`, floor division, gcd and normalized Bézout, forming an ES triple from this pool requires depth `Ω_{α,κ}(√(log log p))`. More precisely no gate values at smaller depth (with sufficiently small constant) give such a triple. There is no bound on width or adaptive choice. This is a **factor-free corollary** of item 2: the depth bound already holds with p and constants of magnitude `≤R^{O(1)}` alone, and the specified lists reduce to these at bounded extra depth. Item 1 ensures the pool is populated in every shape. The gates do **not** give all divisors of variable integers, irrational floors, or arbitrary new integer parameters. One call listing the divisors of `p+1` would allow the ★ payment of §5 in depth O(1). See §6 for the exact convention and a simpler label-only obstruction.

Thus selecting a minimum **smaller diagonal at cost three**, even pooling all ties and all replacements through any fixed power of that minimum, cannot be enough for a bounded-depth descent of this kind. Nor would any finite upper bound for the seven-chart minimum as a function solely of that cost-three minimum diagonal be true. Compare [COST §3](../z123/COST.md) (obstructing rational *supply*), [CORNERS §2](../z125/CORNERS.md) (padding at symmetric minimum plus two), [FREE §§1,6](../z110/FREE.md) (positive rational slopes for short negative HJ words), [z83 ES_JUGULAR §7](../z83/ES_JUGULAR.md) (fixed programs, additional gates) and SPLICE (a selected supply at subpower cost with deleted markers). Here the low-height inputs are actual threes in the undeleted cone and the obstruction concerns **ordinary ES**.

**Full enumeration coordinates.** Use doubled digits and the negative continuant K (`K(∅)=1`). At a diagonal q take lists X,Y of lengths `2i,2j`, with `i+j=6, i,j≥1`, both of K-value q. Write `a,b` for their K-values after deleting the first digit, `a′,b′` after deleting the last. Then exactly the condition and completion are

    q | pa+b,    F=(X,(p b′+a′)/q),    G=((p a+b)/q,Y).              (2)

These are the endpoint coordinates of EISEN §9 / COST (4): `aa′≡bb′≡1 mod q`, q odd, both completed digits even and positive. The two even lengths give matching continuant signs since `i+j` is even. The diagonal equality, the two off-diagonals and determinant give the matrix identity, and reading the same entries backwards proves necessity. The bound `q≤(2p)^10` follows from no-wrap, so (2) also parametrizes the unrestricted finite problem. Conversely, for a small q prime to p, (2) specifies a whole progression in p. The temptation is to extract an ET period from the fact that **several** such progressions meet. Sections 3–5 explain why this fails even with every period through a growing bound.

For `q<p`, none of the proper nonempty letter prefixes on F can be at a projected portal. Through X the changed bottom entries have magnitudes the positive continuants of the prefixes (including partial digits), at most q; the unchanged entries are nonzero too from the first A on. During the final A-run the changing entry lands on zero mod p with nonzero step and the length is `<p`. The same reasoning applies to reversed G. An internal actual portal visit would have a nonempty proper prefix in each projection by [MINWIND §1](../z115/MINWIND.md). Moreover all turns of F and reversed G have first-coordinate height `≤2q`. At a B **letter** (not just a turn) the preceding marker `d/c` has height `≤q` on those tapes; reversal replaces it by `2−d/c`, of height `≤3q`.

## 2. Two signed labels versus seven periods: a pointwise elimination

Use `H_ES(p)` of z78 WILD_ES §6, the minimum of the actual seven search periods displayed there, in either orientation, over all solutions. For convenience the unit residue atoms used for period n are:

| row | n | restrictions on the tested variable P |
|---|---|---|
| I1 | `4ad` | `P≡−f (n)`, `f ∣ 4a²d+1` |
| I2 | `4acf` | `P≡−f (4ac)`, `aP≡−c (f)` |
| I3 | `4cdf` | `P≡−f (4cd)`, `P²≡−4c²d (f)` |
| I4 | `4ab` | `Pe≡−1 (n)`, `e ∣ a+b` |
| II1 | `4ab` | `P≡−e (n)`, `e ∣ a+b` |
| II2 | `4acd−1` | `P≡−4a²d (n)` |
| II3 | `4ade` | `P≡−4a²d−e (n)` |

Use the coprimalities in z78 and split I3 into its unit residues. On actual tuples `f=4acd−p` in I. We only need periods smaller than p.

**Lemma.** Let `H₀≥2`, `p>H₀^100`. If `h(ka),h(kb)≤H₀` for one tuple and one `k|d`, then `H_ES(p)≤H₀^40`. Conversely a period `n<p` supplies a tuple with `h(a),h(b)≤n`.

For the converse, I1 uses `b≡1/(4ad) mod p`, I2–I3 use `bf=pa+c`, I3 also `4acd≡f mod p`. In II2 use `b(4acd−1)=pc+a`, in II3 use `4adb=p+e`; I4 and II1 are immediate. For the forward direction put `D=H₀`, `d=km`, `u=ka,w=kb,s=mb,z=ma`. A positive integer of height at most L mod p is either `≤L` or `≥p/(2L)` for `p>2L`, by clearing the denominator.

**II.** Here `us=wz=abd≤p/2` since `e≤a+b≤2ab`. If u,w are both small, II1 works. If both large, s,z are `≤D`, so again II1 works. Otherwise exchange so `u≥p/(2D), w≤D`. Then `k,m,b≤D` since `s≤D`. Now `e=4us−p` has height `≤4D²`. If `e≤4D²`, use II3 with b first; otherwise `c=(a+b)/e≤8D²` and use II2 with b first.

**I.** Order `a≤b`. We have `4us=4wz=pe+1`, so z has height `≤4D` by inversion from w. Also

    f=4umc−p=4zkc−p=(pa+c)/b,    0<f≤p+2.

If u,z are both `≤4D`, then `ad=um≤16D²` and I1 works. Otherwise one is at least `p/(8D)`. Thus c times the factor multiplying this large coordinate in `um=zk` (m or k) is `≤6D`. In particular `h(f)≤96D²`. If `f≤96D²`, use I2 if either of u,z is small (`a≤4D`), and I3 if both are large (`d≤36D²`). If `f≥p/(192D²)` and one of u,z is small, then `b=(pa+c)/f≤1000D³` and I4 works.

The remaining case, both large and `f≥p/(192D²)`, is impossible. Indeed `k,m,c≤6D`, `a≤p`, `b≤200D²p`. Both a,b have signed heights `≤6D²` by dividing u,w by k. Thus write them as `a=A(p), b=B(p)` with affine rational polynomials whose common denominator **per polynomial** is at most `6D²`, whose two numerators are at most `2000D⁴` in magnitude, and with strictly positive slopes. This follows by writing `a=(i p+j)/l` from its height and similarly for b. Then

    4dc A(T)B(T) − T(A(T)+B(T)) − c = 0                              (3)

holds identically: clear both denominators; all coefficients are smaller in magnitude than `D^60<p`, so a zero at p forces each to vanish, starting at the constant term. But `4d A(0)B(0)=1`, and the positive slopes λ,μ satisfy `4dc λμ=λ+μ`. Thus the linear coefficient `(4dc μ−1)A(0)+(4dc λ−1)B(0)` has two nonzero terms of the same sign. This contradiction proves the lemma.

This explains why the change of type cannot by itself evade the height test. In I a pair of private gaps `(u,v),(w,t)` from SWITCH with `uv=wt` has `u=ka,w=kb` by taking `k=(u,w)` and `d=uv/(ab)` a multiple of k. Conversely ordinary I tuples have the product and divisibility identities for these gaps (`v=mb,t=ma`) without necessarily being private. In particular no restriction on the unknown continuation of a bounded-height end **pair** was made.

## 3. Planting a three: all seven tests with one small cofactor

Let `X₀` be a large real scale, `Λ=log X₀`, `Z=Λ^B` for a large fixed B to be chosen. Use either row of

    L=37:   s≡−13 mod 37,                 T=38^J,   C=4(sT)²;
    L= 7:   s≡−3 mod 7,   r≡−2 mod 7,    T=8^J,    C=4rsT.

Take the indicated s (and r when needed) prime in `[Z,2Z]` by fixed-progression PNT. Choose q among primes in `[X₀,2X₀]` satisfying

    q≡−L mod C.                                                      (4)

These are reduced classes. There are `≫_J X₀/(Z² Λ)` choices by Siegel–Walfisz. Impose **one digit** `P≡−C mod q` on the future input. This is far thinner than the positive-density choices in STEER.

The point of 37 and 7 is to give overlaps of *different lengths*. Use these fixed lists of doubled digits, displaying the full and first-deleted continuants `(L,h)`:

    U = (2,2,4,4)          (37,26),      V = (2,2,2,2,2,2,4,2)  (37,32),
    S = (2,4)               (7,4),       W₀= (2,2,2,2,2,2)       (7,6).

For such a list M of row L, use

    D(M,x) = ((q+L)/(2x), (2x+h)/L, M),   D₀=((q+1)/2,2) at L=37.   (5)

When `4x|C` and `2x≡−h mod L`, D has positive even digits, K-value q and first-deleted value `2x` by the continuant recurrence. The same holds for `D₀` at `x=1` since `q≡−1 mod 4`. In (2) use as X the **reverse** of the first list below, and as Y the second list, writing `w=38^i` or `8^i` respectively with `0≤i≤J`:

    L=37:    D₀,             D(V,(sT)²);                       (1,5)
             D(U,sTw),       D(U,sT/w);                       (3,3)
    L=7:     D(S,rw),        D(W₀,sT/w).                      (2,4)

Indeed `T,w≡1 mod L`; also `2·13²+32≡0 mod 37`. In every case the two arguments x,y have `4xy=C`. Thus `a≡1/(2x)`, `b=2y` in (2), and the imposed digit gives the pair at every sufficiently large prime in that class. Changing w changes the first-deleted continuant of the first list before reversal. Symmetry holds exactly on the second line with `w=1`, since the two lists must agree before reversal. The digit is a nonsquare modulo q. At `L=37`, `−C=−(2sT)²` and `q≡3 mod 4`. At `L=7`, `q≡1 mod 8` and `(r/q)=(−7/r)=(r/7)=−1`, `(s/q)=(−7/s)=(s/7)=1` by reciprocity, while `(−4T/q)=1`.

**Small-cofactor elimination.** At any compatible ET atom with modulus `q n`, `n≤X₀^(1/10)`, one of these holds:

    s | n;        L n≡1 mod s;       n=4 b² t with L t≡1 mod s.        (6)

Here s is the auxiliary prime in the chosen row, not a residue variable. The harmonic sum of **all** n in this range satisfying (6) is `O(Λ/Z)`, since the least positive t with `L t≡1` is at least `s/L` (`L>1`) and `Σ 1/b²` is bounded. In fact `n≥s/L`, so any fixed cofactor, e.g. a fixed product of earlier pinned primes, is excluded for large enough `X₀`. We prove (6) before fixing any of the other local coordinates.

* I1: `ef=4a²d+1`, `f≡C mod q`, `Ce≡1 mod q`. Since P is odd and the period contains 4, f is odd and `f=C+qj₀`, `Ce=1+qk₀` with **both** indices positive. If `q|d` this is impossible by size (`ef≪q n²`). Otherwise `a=qA`. Multiplication gives `j₀+Ck₀=q(4CA²d−j₀k₀)`. Both indices are positive, so each is `≤4CA²d`; with `A²d≤n²/4` the left side is strictly positive and `O(C²n²)=o(q)`, impossible.
* I2, I3: if `q∤f`, then `f≡C mod q`, impossible since `f≤n` and f is odd. If `q|f`, then in I2 we need `c=Ca` by size, hence `s|n`. I3 would need `q|C²+4c²d`, impossible by size.
* II3: if `q∤e` then `e≡C mod q`, impossible since e is odd and `e≤n`. If `q|e`, then `4a²d=C` by size, so `s|ad`.
* I4, II1: precisely one of a,b contains q since `4ab=qn` and `n<q`. Swap if needed to take `a=qA`, `q∤b`, and write `ce=qA+b`. In II1, `e≡C mod q`, e odd, so `e≥q` and `c≪n`; thus `b=Cc` by reduction and size. In I4, `Ce≡1 mod q`, so `e≥q/C`, `c≪Cn`, and `c=Cb`. Hence `b|A`; for `t=A/b`, `qt+1=Ce`, giving the third alternative of (6).
* II2: `4acd=qn+1`, `a≡Cc mod q`. If `a=Cc` then `s|qn+1`, the second alternative. If `a>Cc`, then `a≥q` and `cd≪n`, but `4Cc²d≡1 mod q` is impossible by size. Otherwise `c≥q/C`, `ad≪Cn` and `4a²d≡C mod q` forces equality, again `s|qn+1`.

## 4. One more prescribed prime on a safe profile

The point of the cofactor estimate is to avoid **every** bounded-period payment, not just collisions between the chosen q's. This section treats all periods on profiles; §5 returns to primes.

Call a law on the profinite units safe if it satisfies `1 mod 840`, avoids every atom in §2 almost surely, and for every simultaneous unit prescription on d has probability at most

    C₀ 8^{ω(d)} / φ(d).                                               (7)

The constant may depend on the law. Such a law exists by BLIND §§1–3 or STEER §2 (use the constant-density case, continuing the choices forever). Recall also their moment input: for `N_m` indexed unit atoms of modulus m counted with repetitions and split roots, for every fixed positive integer j

    Σ_{m≤H} (1+N_m)^j τ(m)^j /m ≪_j (log(3H))^{O_j(1)}.              (8)

Indeed combine BLIND §2 with the ordinary divisor moments by Cauchy.

**Extension lemma.** Given a safe law and a finite list of its almost-sure residue conditions, one can retain these conditions and impose the digit of §3 at a new arbitrarily large prime q, obtaining a new safe law. No uniformity of `C₀` under iteration is needed.

**Compressed moduli.** At a candidate q delete every incompatible atom, and on compatible atoms with q in the period remove the imposed first q-digit. For the remaining tests in that coordinate use the tail variable `y∈ℤ_q` in `P=−C+qy`; a residue on `q^a` of the tail costs `1/q^a≤1/φ(q^a)`. All other coordinates are unit variables. At effective modulus n the new multiplicity is at most `M_n=N_n+N_{qn}`; in particular at n=1 there is no atom by (6). Draw q uniformly from (4). For every fixed j, uniformly in `H≥1`,

    𝔼_q Σ_{n≤H} (1+M_n)^j τ(n)^j /n ≪ Λ^{2B+1}(Λ+log(3H))^{O_j(1)}.   (9)

Indeed set `m=qn`, pay `q≤2X₀`, and count q dividing m at most `O(log(3m))` times. Now use (8) and the population in §3. The exponent in `O_j(1)` is independent of B (likewise below); onset and implied constants need not be.

We record two details of the smooth restriction of (9). With `P⁺(1)=1`, for `V≥3` the same bound holds summing instead over `P⁺(n)≤V`, with `log(3H)` replaced by `log V` and possibly larger absolute moment exponents. Indeed split at `log n=(log V)^3` and then double the cutoff; on `t<log n≤2t` use Cauchy in q and n with harmonic weight, (9) at double the moment and

    Σ_{P⁺(n)≤V, log n>t} 1/n ≪ exp(−t/log V)(log V)^{O(1)}           (10)

by Rankin's trick at `1/log V` and Mertens, as in BLIND §2. Moreover for `V=Y=Λ^D` with fixed D, the part `n>X₀^(1/10)` is smaller than every inverse power of Λ by this same argument starting at `t=Λ/10`. The estimates allow any fixed extra divisor powers by raising j.

**Initial primes.** Draw the old law's marginal on primes `≤Y`, independently of q; its prescription probabilities obey (7). Take `X₀` large enough that `Y<X₀` and this marginal retains the finite list. Atoms from `N_n` supported through Y are already false. The probability of any true new atom entirely supported through Y is at most the sum, over compatible choices, of `C₀ 8^{ω(n)}/φ(n)`. In expectation the part `n>X₀^(1/10)` is negligible by (10) as just explained. Below that cutoff restrict n to the q-independent list (6). Hölder with fourth moment, using `8^{ω(n)}n/φ(n)≤τ(n)^4`, (9) and the harmonic cost of (6), bounds this expected probability by

    ≪ C₀ (Λ/Z)^{3/4} (Λ^{2B+O(1)})^{1/4} = o(1)                     (11)

on choosing B sufficiently large. This choice precedes D.

**Extending the tail.** For clarity here is the potential check, since the *unconditional* safe-profile lemma cannot simply be conditioned on a prescribed digit. Use the ordered-pair potential of BLIND §3 with constant factor 8. For two remaining atoms of moduli `l₀^a u, l₀^b v` ending at the same largest prime `l₀>Y`, discard conflicting prescriptions away from `l₀`, and put `d=[u,v]` (lcm). Give them weight

    8²/(φ(l₀^a)φ(l₀^b)) · ∏_{t^j∥d, t unrevealed} 8/φ(t^j),         (12)

zero if already contradicted. By (7), expectation over the old initial choices costs at most `C₀` times the empty-history bound. For fixed u,

    Σ_{P⁺(v)<l₀} 8^{ω([u,v])}/φ([u,v])
        ≪ (log(3l₀))^{O(1)} 8^{ω(u)} τ(u)^2 / φ(u)

by summing local exponents as in BLIND (at an old prime the ratio is `v_t(u)+1+1/(t−1)`). Use `2M_m M_n≤M_m²+M_n²` and `Σ_{b≥1}1/φ(l₀^b)≪1/l₀`. For `V<l₀≤2V`, summing first over the second modulus and using the uniqueness of the largest prime of the first, we obtain an expected upper bound

    ≪ C₀ V^{−1} (log V)^{O(1)} 𝔼_q Σ_{P⁺(n)≤2V} M_n² τ(n)^{O(1)}/n
    ≪ C₀ V^{−1} Λ^{2B+1}(Λ+log V)^{O(1)}.

Choose D large enough that the dyadic sum from Y is `o(1)`. With (11) this gives a fixed q for which a subset of old initial choices of measure at least 1/2 has no forced atom and future potential at most one. Condition the initial draw on that subset.

Reveal each remaining coordinate in order. With potential at most one, the upper bound on the measure excluded by current atoms is `w=Σ 1/φ(l₀^a)≤1/8` over those with old prescriptions satisfied: their part of (12) is `64 w²`. Future terms involving this coordinate in d have expected new contribution at most 1/8 of their previous one, others are unchanged. Discard values increasing the former total (measure at most 1/8), and the current exclusions. Sample uniformly on the remaining set. At the additive q-tail the actual Haar cost is `1/q^j≤1/φ(q^j)` on `ℤ_q`, so `w≤1/8` still bounds current exclusions and revealing removes the weight `8/φ(q^j)` with the same factor-of-eight saving in expectation. No joint compatibility at the last prime was used. By induction the potential stays at most one and every test eventually fails. A simultaneous prescription still costs at most (7) with a new constant: conditioning the initial history costs two, each subsequent coordinate has density at most two, and putting the fixed q-digit back costs at most q once. This proves the extension lemma.

## 5. Transfer, and why allowing all short periods is not enough

Apply §4 a fixed `2J` times, keeping the previous digits each time. Use (4) for the two choices of L, J times each. We obtain distinct fixed q's (their maximum is Q) and a safe law satisfying all pins. In particular **no finite set of ET classes covers this progression of threes**: for any finite list, take a safe profile matching the pins, and impose it modulo the listed periods by CRT, followed by Dirichlet. By compactness one can even take a single profinite unit avoiding all seven rows and satisfying infinitely many prescribed digits of both kinds with J tending to infinity: add the conditions successively by §4, then intersect the nested nonempty closed sets of profiles (avoidance is closed since each atom is clopen). This refers only to the congruences giving (2) when specialized at an ordinary prime. Neither argument by itself gives the quantitative claim.

Here are the interfaces for the stronger conclusion. In STEER §§2–4 take its *constant-density* version, `0<ε<1` so small that `κ<1/(4+ε)`, terminal prime `f≡3 mod 4`, `L₀=log f`, `B₀=L₀^(4+ε)`, `Y₀=L₀^K` with K sufficiently large. Use **our** safe law restricted to the primes through `Y₀` instead of its random path, and the original seven-row atoms with absolute periods `<f` (not compressed moduli). The hypotheses at the end of STEER §2 hold verbatim: no true atom supported through `Y₀`, and the bound there (3) by (7), with a new **fixed** constant. All pins are in the first digits through `B₀` eventually. In particular no application of STEER's *conclusion* to a singleton thin digit has been made.

More explicitly, STEER §3 (4)–(5) use the old path only via (7) for one simultaneous prescription or the compatible lcm of two prescriptions. Markov's inequality and the digit selection there therefore give a fixed fibre with these first digits (at least three at 2), no forced atom, log modulus `O(B₀)`, total β-weighted mass `O(L₀^(3+ε/4))` and each free prime load `≤(3/4)log β`, `β=1+1/log L₀`. Here the probabilities are now uniform on the fibre. Hence its §4 local lemma and ordered square minorant apply with log level `O(L₀^(4+ε/4))`. The extra primes there, including `p≡−1 mod f`, are disjoint from all these coordinates. Choose the constant in its clean-scale subsequence small enough for the new implied constants. The character coefficient bound and prime transfer are unchanged. This gives infinitely many `p≡1 mod 840` matching all pins, `log p≍B₀` and `H_ES(p)=f`. The upper equality is the actual ★ witness `p=4·1·((p+1)/f)·((f+1)/4)−1−(p+1)/f`.

Now `f>exp(40(log p)^κ)` eventually; §2 proves (1), and (2)–(5) prove the first part of the theorem. Small q here need not mean small other diagonal, run lengths, or trace. In particular the input class is **not** a fixed finite set of words as p grows.

## 6. Cross-word operations, including changes in both end labels

**Label version.** Look at every B marker of every based return with a diagonal `≤R/2`, on either tape, closed under reversal. Even unlimited access to all these markers cannot supply the first and last B markers on just **one** tape of any directed one-turn pair: the two exterior A powers are obtained by `t↦1/(2t)` at the first and `t↦1/(2(2−t))` at the last, contradicting (1). The same exclusion applies to the f tape `A^u B^(v+s) A^r` of a paying **signed** I walk in SWITCH §2 (3): `4uv≡4rs≡1 mod p` gives the same marker conversions modulo p, with exterior powers `u=ka,r=kb`, `k=gcd(u,r)∣d=uv/(ab)` as in §2. Thus all A slits may be free, and the other tape entirely free. This works also after making **new** labels: allow arbitrary binary `+,−,×,/` in the prime field with defined divisions, starting with this pool and all residues of signed height `≤R`. If a layer uses the preceding layers, its maximum height satisfies `H_{i+1}≤2H_i²` by clearing denominators. Even after adjoining the two exterior conversions, reaching (1), including the I alternative, therefore requires at least `(κ−α)log₂(log p)−O(1)` layers. Here log₂ is base two. Ordinary splices, reinterleavings or eliminating a backtrack without adding markers need no arithmetic charge at all (SPLICE §1).

**Integer version.** One can go beyond a modular height argument. In particular a formal step like dividing by p *after* a cancellation might otherwise be mistaken for an escape. Use integer registers, arbitrary selections of previously available values, and the binary gates in §1. A normalized Bézout gate on x,y with `y≠0` returns `a,b` with `ax+by=g=gcd(x,y)>0`, `0≤a<|y|/g`; at `y=0` use the sign row. Undefined gates are not used. No restriction is placed on branching to select a value; the selection does not itself produce a new integer. Comparisons, repetitions and unlimited parallel search with these gates are allowed with the stated depth accounting.

The depth bound holds already from p and all constants of absolute value `≤R^{O(1)}`, without any threes. Their supplied data cost only O(1) initial depth from these constants. The joint point is that §1 item 1 populates this pool despite the factor-free obstruction from item 2. Indeed take a tape all of whose turn labels have first-coordinate height `≤R`. The two coordinate differences between turns (including the relevant zero at each exterior portal) give every run length modulo p, using one coordinate on A's and the other with opposite sign on B's. Since `h(1/(4x))≤4h(x)`, these lengths have height `≤32R²`. Each lies in `(0,p)`, so has an expression `(i p+j)/l` with `|i|,|j|,l≤64R²`, `l>0`. From these lengths form the matrix and recover the other tape's matrix by `H F H⁻¹=G`, which works in both directions. Its positive powers are recovered by at most eleven elementary division steps: on the absolute bottom row the larger (newly changed) entry divided by the smaller has ceiling the last doubled digit, since the preceding continuant was strictly smaller than the divisor, or zero in the initial step. Undo the digit by the recurrence and repeat until the initial row. Thus both **whole** power lists are available at bounded extra depth. Arbitrary partially traversed runs on this larger pool are not additional free integer inputs.

**Height calculation.** At the single tested integer p, represent each value as `A(p)/d` with integer polynomial A of degree `≤n`, `d≥1` constant, and coefficient and denominator magnitudes `≤exp(M)`, taking `M≥n+1, n≥1`. For inputs with these common bounds, a new gate admits such a description with

    n′≤C₁ n,                M′≤C₁(n+1)^C₁ M                           (13)

for an absolute integer `C₁`. The single-p condition is `8(n′+1)exp(M′)<p` with `n′,M′` taken at the **upper bounds** in (13), enlarging `C₁` to dominate intermediate degrees and log heights as well. No common neighbourhood for different p's is required. Here are details, using the elementary polynomial semantics of [z83 ES_JUGULAR §7](../z83/ES_JUGULAR.md) with quantitative height control.

* Ring operations use common denominators and convolution. For a floor quotient put the rational function over integer polynomials and do polynomial division. Multiplying by the leading coefficient of the divisor at each subtraction, at most `n+1` times, gives quotient and proper remainder with common denominator and logarithmic heights `O((n+1)^2 M)`. At p a nonzero leading term dominates by a factor at least two over the sum of all lower terms at these heights. In `A₁/B₁=Q/d₁+S/(d₁B₁)` after pseudo-division (`d₁>0, deg S<deg B₁`), we have `|S(p)|<|B₁(p)|` by the same bound, so the proper fraction has magnitude less than `1/d₁`. Its sign and the actual fractional part of the polynomial evaluation decide the floor by changing the constant coefficient only, by a rational with that denominator and magnitude at most two.
* Put two integer values over one positive denominator d as `A(p)/d,B(p)/d`. Handle zeros directly. Strip a primitive integer polynomial gcd G, `A=G U, B=G V`, with U,V relatively prime over the rationals. Coefficient log heights of the factors are `O((n+1)M)` by Gauss's lemma, the elementary root bound and expansion from the roots. There are integer polynomials P,S of degree `O(n)` and a positive integer D of log heights `O((n+1)^3 M)` with `PU+SV=D`: use the Sylvester determinant and its cofactors, or a constant input directly. Thus `g₀=gcd(U(p),V(p))` divides D. The gcd register is `|G(p)|g₀/d`, within (13).
* For the normalized row first take inputs `U(p),V(p)`. A solution is `(g₀P(p),g₀S(p))/D` over the rationals. An integral solution exists; after multiplying by D its difference from the displayed numerators is an integer times `(V(p)/g₀,−U(p)/g₀)`. Reduce that multiplier mod D, since subtracting D times the vector retains integrality after dividing back. This gives an integral row described within (13). Multiply both coefficients by the sign of `G(p)` for the original inputs. Normalize by ordinary floor division modulo `|V(p)|/g₀` and adjust the other entry by the corresponding multiple of `U(p)/g₀` with the appropriate sign. A bounded number of these operations still obeys (13) with an enlarged absolute constant.

Consequently after depth j, including bounded preprocessing, we may take `n≤exp(O(j+1))`, `M≤exp(O((j+1)²)) log(2R)`. For `j≤c√(log log p)` with c small enough in terms of `κ−α`, even with bounded extra gates this is `o((log p)^κ)`. This verifies the dominance condition inductively. Modulo p the value is represented by its constant coefficient over d, so its signed height is at most `exp(M)`.

An ES triple itself yields two ET labels at bounded extra depth. In I write the two p-units as `g a,g b` with g their gcd, and the multiple as `pZ`; in II write the two multiples as `pg a,pg b` and the unit as Z. There is at least one of each by clearing denominators and by `4>3`. In either case `ab|Z` since `(ab,a+b)=1` and in I also `p∤ab`. Put `Z=abd`. After clearing, respectively

    4abgd=p(a+b)d+g,          4abgd=(a+b)d+pg.

Thus `d|g` (in II `p∤d`), `c=g/d`, and `c|a+b` (in I `p∤c`; in II no such restriction on c is needed). These are exactly the §1 tuples. In particular a,b, the split `k=1`, would contradict (1). This proves the final assertion. The `√(log log p)` scale reflects the loss in degree and coefficient heights in (13); no optimality or lower bound for Boolean decision is claimed.

The integer assertion only concerns the stated **factor-free** gates. On these very primes one call listing the divisors of `p+1` suffices to make the ★ solution available at bounded depth: select `f≡3 mod 4` from §5 and use `b=(p+1)/f`, `D=(f+1)/4`, giving denominators `bD,pbD,pD`. This is not a claim that every response from an oracle supplying a single arbitrary divisor works.

## 7. Hostile checks and remaining problem

* **Finite algebra check (illustrative, not a prime transfer).** For `J=1,L=37`, take `(s,q,p)=(61,193432427,14485939529)`. For `L=7`, take `(r,s,q,p)=(19,11,73561,1538093)`. The example primes p are respectively `89,53 mod 840`, both **outside** the theorem's class `1 mod 840`. They illustrate (4)–(5), (2) and the portal criterion `q<p`, not the size hypothesis of (6), (1) or the absence of other words. In the first example, e.g., the two different `(3,3)` first tapes in doubled digits are `(4,4,2,2,126,41724,3915203242)` and `(4,4,2,2,4762,1098,3918327906)`; the latter's partner is `(3915121014,1585512,4,2,2,4,4)`, not the reverse. All arithmetic assertions in the proof are independent of these examples.
* On formal unit rectangles the composite control supplied in the z126 MIN lane is especially sharp. At `n=4545` take **undoubled** `F=(1,3,7,1,1,10,1241)` and `G=rev F`. The following command replays all five prime-example pairs (including primality and `q<p`, using §1 for the portal deduction) and checks the 4545 rectangle using [TILT §1](../z124/TILT.md) directly; `EISEN` §§6,9 exclude a formal one. So a shortening to one, unlike the mere algebra of (2), needs more than the unit condition.

```sh
(ulimit -v 680000; timeout 12 uv run --offline --no-project python -B - <<'PY'
from math import gcd,isqrt
def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def cont(z):
    a,b=0,1
    for w in z:a,b=b,w*b-a
    return b
def tape(z):  # doubled digits
    a,b,c,d=1,0,0,1
    for i,w in enumerate(z):
        assert 0<w<2*p and w%2==0
        if i%2:b,d=b-w*a,d-w*c
        else:a,c=a+w*b,c+w*d
    return a,b,c,d
for L,r,s,q,p in [(37,61,61,193432427,14485939529),(7,19,11,73561,1538093)]:
    assert all(map(prime,(r,s,q,p))) and q<p
    assert p%840==(89 if L==37 else 53)
    T=38 if L==37 else 8
    C=4*(s*T)**2 if L==37 else 4*r*s*T
    assert (q+L)%C==0 and (p+C)%q==0
    assert pow(-C,(q-1)//2,q)==q-1
    def D(M,x):
        assert cont(M)==L
        return [(q+L)//(2*x),(2*x+cont(M[1:]))//L]+M
    pairs=[]
    if L==37:
        pairs.append(([(q+1)//2,2],D([2]*6+[4,2],(s*T)**2),False))
        for w in (1,T):
            U=[2,2,4,4]
            pairs.append((D(U,s*T*w),D(U,s*T//w),w==1))
    else:
        for w in (1,T):pairs.append((D([2,4],r*w),D([2]*6,s*T//w),False))
    for Xrev,Y,symmetric in pairs:
        X=Xrev[::-1]
        assert len(X)+len(Y)==12 and cont(X)==cont(Y)==q
        i,j=p*cont(Y[:-1])+cont(X[:-1]),p*cont(X[1:])+cont(Y[1:])
        assert i%q==j%q==0
        F,G=X+[i//q],[j//q]+Y
        a,b,c,d=tape(F)
        assert abs(d)==q and c%p==0 and tape(G)==(d,c//p,p*b,a)
        assert (F==G[::-1])==symmetric
        print(L,F,G)
def K(z):return cont([2*w for w in z])  # now undoubled powers
F=(1,3,7,1,1,10,1241); G=F[::-1]; n=4545
for i in range(7):
    for j in range(7):
        d=K(F[:i])*K(G[:j])-n*(K(F[1:i]) if i else 0)*(K(G[1:j]) if j else 0)
        assert d>0 and gcd(n,d)==1
        if (i,j)==(6,6):assert d==1
        if (i,j)==(5,6):assert d==2*F[-1]
        if (i,j)==(6,5):assert d==2*G[-1]
PY
)
```

* The argument does not infer a shortage of one-turn exits from the presence of threes; the primes here have actual payers. In §4 charging the **uncompressed** multiplicity only at the newly pinned prime without removing its first digit would not control the old-coordinate overlaps. Using the full `N_{qn}` even on tiny n would also fail: (6) is the arithmetic saving there. In §6 the heights are signed; proximity to a huge multiple of p is included.
* **Gap and next test.** At a prime with a three but no one, the unrestricted odd minimum would be three. All its threes, not just the short-diagonal ones, are then available without padding at O. For a test with no reference to a one-turn witness, take the threes with no interior visit to O and maximize, over them, the **smaller** of the two per-tape maxima of h at turns. Can one show that, whenever this family is nonempty at a large prime, either that maximum exceeds `exp((log p)^α)` or one can pay I or II? In the bounded-diagonal case this asks for a specifically different word or an exit, not more copies of the minimizing shape. To target an exit, look for a pair of labels giving opposite starts of I with the *same* inverse index `e=(4uv−1)/p=(4wt−1)/p`, `e∣u+w`, `u,v,w,t>0`, or one of the II alignments in SPLICE §2. Merely requiring more small-diagonal threes of any of the four kinds cannot force those matches inside their bounded-arithmetic closure. Nor does an arbitrary supply of high turns give the equality of indices or this actual divisor class. I have no proof of the required supply at a prescribed prime, or of ordinary ES from an unrestricted three.
