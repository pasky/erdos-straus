## §0
Result: At every sufficiently large hard prime separately, at each scale `p^.95 ≤ H ≤ p^.9999`, a balanced opposite-sign pair can realize a prescribed factor D (any even `D≤p^.001`) of the second simultaneous label, with the whole first label met and at most four distinct rough primes left to test; for `D≤exp(.001√log p)` their separate quadratic tests can all be met. Label: PROVED rel. Dirichlet GRH as in STATUS §1B (Lean checks reported, unrefereed), Weil–Estermann, Mertens and the dimension-one linear sieve; §4 also Shiu. EVIDENCE (finite tests).
Scope: Partial determinant-one labels, not a payment, not a bound for the least ES witness, not ES at arbitrary primes. No sign distribution conjecture for the carry.
Result (R1b): From two actual unpaid primes on balanced rows (relaxed to ≤9 primes), one can build a new unbalanced row with three remaining primes and pay the two old places successively on that row, with the same y and separate quadratic signs; almost all constructed y have no final determinant-one repair even by unrestricted refactorization. Label: PROVED rel. same inputs (§8 elementary); EVIDENCE (finite tests).
Review: cross-model §§1–4 at `54485b049` (`data/z106/xreview/REVIEW_PACKET_OPUS.md`, `d120ebec3`, accepts with required finite filter fix F1; corrected `y≡2 mod 16` run below also replayed by reviewer). §§5–8 at `daeecb3ca` accepted by Opus (`data/z106/xreview/REVIEW_PACKET_R1B_OPUS.md`, `3e15e1a4e`, F1 verified).
Triage: BARRIER-SCOPED
STATUS delta: none

# Carrying the smaller packet into the larger one

## 1. Target and screens

Fix a prime p in the six Mordell classes; write χ for its Legendre symbol. Reverse the order of the endpoints from `notes/z102/RECORD.md` §18, retaining its condition (B). For `1<y<x<p` first ask for

    kx=py+1,       k≡−p mod 4,       k>0.                       (1)

Thus `p(x+y)+1=(p+k)x`. The remaining test is exactly `y|(p+k)/4`. If it passes, `d=(p+k)/(4y)` gives the actual three denominators `dx,dy,pdxy` by `4dxy=p(x+y)+1`. The signs must be opposite (`notes/z99/RECORDS.md` §1). For `x<1.3y` this even forces a paid fresh maximum by z102 §18. We seek the hit itself, not just a fresh maximum or distribution over inputs. A hit or an ordinary ES exit for each such p would suffice by Mordell and scaling; eventual forcing would leave the finite check.

This orientation also encounters the static test on the very same labels: for `4y|k+1`, the factorization `py+1=kx` gives the López line (use `k=4yA−1`, `x=yB−1`, hence `p=4yAB−4A−B`; `Z60_LOPEZ.md` Lemma L(iii), `T=y`). Compare `notes/z90/JOINT.md` §1 with d=1 there, whose a is our y. No independence of moving and static tests. In the construction below `D|y` and `4D|p+k`; the static test then needs `4D|p−1`.

B1–6 / `FRONTIER.md` §§2–4: both endpoints grow, and prescribing D allows any earlier vertices whose lcm with 2 fits the bound. There is still a tied class modulo the **unpaid** part of y. A count of partial hits, not actual solutions, can have a power-size main term. No pooling of prime factors of different shifts, no transparent cover argument, reflection, BM inference, relaxation transport or averaging in p. In particular the independence comparison of z102 §20 neither proves nor refutes a hit here. The first aim is to leave few actual untested *places*, not few possible residues at those places.

|`data/z58/screens`|Check|
|---|---|
|F1 odd squares|No negative unit character; the two prime multipliers of §2 cannot be supplied.|
|F2 numerator|The precision `4D` and `4y` in (1) is for 4. No numerator-uniform payment inference: partial supply alone could also work for 8 with changed precision, not a solution at 131, 241 or on the C-even line.|
|F3 composite zeros|Uses p prime, notably for inverse counting; no transfer to 4545.|
|F4 line zeros|The moving test need not use (★) or b=1. The static test uses the López union, not one universal branch. Even the moving test can fail everywhere in this orientation (§3).|

## 2. A simultaneous four-prime remainder at arbitrary p

**Proposition.** For every sufficiently large hard p, every real `H=p^α`, `.95≤α≤.9999`, and every even `2≤D≤p^.001`, there are `≫ H/(p^.006 D⁴ log p)` different pairs (1) satisfying

    H ≤ x ≤ 1.05H,      y<x<1.3y,       χ(xy)=−1,
    k≡−p mod 4D,        y=Dt,           t≡1 mod 4D,
    t squarefree,       Ω(t)≤4,         every prime of t ≥ H^.101.

Thus every old modulus dividing D gets both `k≡−p` and `x≡−1/p` at once. To solve (B) only `k≡−p mod ℓ` at each prime `ℓ|t` remains. There is no claim of satisfying these last labels. D may be chosen after examining smaller-scale failures; e.g., twice the lcm through `.0008 log p` fits for large p by PNT. All the upper scales are beyond the range of programming the whole table by a CRT modulus of polynomial size in p.

**Sign twins.** Take primes a,b in `[p^.003,1.01p^.003]`, both 1 mod `4D`, of opposite character at p. As in `notes/z97/RECIPROCITY.md` §6, expand by Dirichlet characters in the progression and by `(1±χ)/2`. The twisted characters are nonprincipal since `p∤4D`. The GRH prime number theorem for characters costs `O(p^.0015 log²p)` in log weight, including prime powers, against main term `≫p^.003/φ(4D)` on either sign. Keep a,b fixed. Pair the two realizations

    (k,x)=(aK,bX) or (bK,aX),        y=(abKX−1)/p,
    .82p^.997 ≤ K ≤ .86p^.997,       H/p^.003 ≤ X ≤ 1.03 H/p^.003.

Impose `K≡−p mod M`, `abKX≡1+pD mod M`, `M=4D²`. These specify one unit progression each, since D is even. Also require `abKX≡1 mod p`. Then y is integral, `y≡D mod M`, both k are `−p mod 4D`, and both pairs are in the asserted size ranges (`.82p≤k<.87p`). Precisely one of the pairs has opposite signs, since y is common and the x's differ by the nonsquare ratio. In particular we need no character sum twisted by the carry `(abKX−1)/p`. Each chosen pair can come from at most two `(K,X)` by (1).

**Level of distribution of the actual remainder.** Write `N=(#K)(#X) φ(p)/p² ≍ H/(p^.006 D⁴)` counting the two progressions before the mod-p restriction. For squarefree `m≤L=H^.303`, count the entries with `m|t`. If m meets `Dab`, there are none. Otherwise this adds exactly the requirement `abKX≡1 mod pm` in place of the mod-p test. Uniformly the count is

    N g(m) + O((pm)^(1/2+o(1))),        g(m)=φ(m)/m² for (m,Dab)=1, else 0.

Indeed complete the two progression indices modulo pm; M is a unit. The zero frequencies give the stated term. By Weil–Estermann on the inverse graph every other frequency pair h,j costs `≤τ(pm)√(pm)√gcd(h,j,pm)` before weighting. The normalized interval coefficients are `≪1/(1+|h|)` for centered h, likewise j. For each divisor r of pm the weight with both frequencies multiples of r other than the zero pair is `O(log²(pm)/r)`; summing against `√r` suffices. The sum of absolute errors to L is `≤p^(.5+o(1)) H^.4545`, power-saving compared to `N≫H p^(−.010)` even at α=.95.

**Weights.** Put `z=H^.101`, `Y=H^.300`, `V(z)=∏_{ℓ<z}(1−g(ℓ))` over primes. Use the standard dimension-one linear sieve at level L (lower) and `L/ℓ` for entries divisible by a specified prime `z≤ℓ<Y` (upper). The product hypothesis holds uniformly by Mertens, since `g(ℓ)≤1/ℓ`; `V(z)≫1/log H`. The lower sifted count in units `N V(z)` is at least

    f(3)−o(1)=(2 exp(γ)/3) log 2 − o(1).

The upper counts in the same units have main terms `g(ℓ)(F(3−u)+o(1))`, `u=log ℓ/log z`, with `F(s)=2 exp(γ)/s` for `0<s≤2`. For `s<1` one can instead stop the upper sieve at `z^s` with parameter one and use `V(z^s)/V(z)≤(1+o(1))/s`; s is bounded away from zero. The remainder sums are negligible even after summing over ℓ: a squarefree modulus ≤L arises at most once in this sum since the other primes are <z.

Use a linear Richert weight (compare the different sieve population in `notes/z83/G11_OMEGA2.md` §2). Give each sifted entry cost `∑_{z≤ℓ<Y, ℓ|t}(1−log ℓ/log Y)`. Its total cost in the same units is at most

    ∫₁³ (1−u/3) (2 exp(γ)/(3−u)) du/u + o(1) = (2 exp(γ)/3) log 3 + o(1)

by enlarging the weight to the displayed one before integrating by Mertens. Repeated primes ≥z may be discarded: `t≤H/D` since `y≤.87x<H`, so `≪H/z` possible such integers by summing over squares, each giving at most `τ(pDt+1)=p^o(1)` pairs. On the surviving squarefree entries, five or more prime factors cost at least `5−log H/log Y=5/3`. As `(5/3) log 2 > log 3`, a positive proportion in units `N V(z)` remain with at most four. This proves the proposition. ∎

**What the sign buys.** Since `t≡1 mod 4` and `k≡3 mod 4`, Jacobi reciprocity gives

    (−p/k)=(y/k)=(D/k)(t/k)=χ(D)(k/t).

Indeed `k≡−p mod 4D` gives `(D/k)=χ(D)` by reciprocity on the odd part and `k≡7 mod 8` on the even part. Thus `χ(xy)=−1` is exactly `(k/t)=(−p/t)` here: `χ(x)=χ(k)=−(−p/k)`. No separate quadratic equality at each ℓ follows when t is composite. At an individual ℓ the two twins cannot both have the required **full** class: ℓ is larger than a,b and cannot divide K by (1). Even allowing an independent choice at each ℓ would not usually permit combining the answers into one pair.

## 3. Adverse tests and the cost of prescribing D

**Finite check (EVIDENCE, single Python engine).** Column B allows all positive `x>y` including `x≥p`. Necessarily `0<k=(py+1)/x<p`, `4y|p+k`, so loop `y<p/2` then k in that class. The partial column instead uses `x<p`, `10x<13y`, opposite signs, `D=2`, `4D|p+k`, `y≡D mod 4D²`, without the scale or roughness cuts of §2. For every such row set `z=x+y` (3 mod 4) and test **all** `uv|(pz+1)/4` (I) or `uv|(p+z)/4` (II) for `z|u+v`, not just the supplied pair (`notes/z80/ES_JUGULAR.md` §11). The last two columns count partial rows permitting these exits.

|p|B|B with `10x<13y`|partial|I at z|II at z|
|---:|---:|---:|---:|---:|---:|
|1129|4|0|2|0|0|
|1801|6|0|1|0|0|
|2521|0|0|0|0|0|
|29761|18|0|31|1|0|
|3361|8|0|2|0|0|
|409 (non-hard)|7|0|1|0|0|
|577 (non-hard)|7|0|1|0|0|
|5569|11|0|3|0|0|
|9601|8|0|7|0|0|
|83449|12|0|92|0|0|
|102001|12|0|92|2|0|

**F1 replay correction.** The original script erroneously used `y≡2 mod 8`; this table and §4 use the stated `y≡2 mod 16`. At 2521 the former row `(989,938,2391)` has `t=469≡5 mod 8` and is excluded; the paid charge-two record in `notes/z99/RECORDS.md` §2 is not a (B) hit. At 1801 the partial row is `(357,290,1463)`, with `t=5·29`. Neither this row nor its sum forces a hit. At 29761 this is a different screen from the inverse band of z102 §17. These examples alone do not concern large-p forcing. Replay, including additional line-zero controls:

```
(ulimit -v 500000; timeout 12 uv run --offline --no-project python -B scripts/z106_packet.py)
```

**Uniform obstruction (elementary).** At a fixed p and `H=p^.9999`, for **all but `p^(.0001+o(1))`** even D up to `p^.001` there is no way to finish any of the §2 rows by any of these means:

* (B), or even any I exit at `z=x+y` with endpoints within factor 2;
* **any** II exit at z, or `4y|k+1`;
* II at the first slot `(p+k)/4`.

This applies even before choosing the prime multipliers, and allows all x in `[H,1.05H]` with `y<x<1.3y`, (1), `D|y, 4D|p+k`. A restriction to **one** earlier D (even a highly composite one) is not refuted by this assertion. The obstruction is to automatic repayment for arbitrary inherited residues, not to choosing the right D.

Indeed `z≍H`. At an I exit write `4duv=pz+1`, `u+v=nz`, `u≤v≤2u`. Then `dn²≪p/H` and

    (4dnu−p)(4dnv−p)=p²+4dn².

Both factors are positive by the two equalities. There are `O(p/H)` pairs d,n, each giving at most `p^o(1)` solutions by the elementary divisor bound. At II write `4duv=p+z`, `u+v=nz`, `u≤v` arbitrary. Then `dun≤(p+z)/(2z)≪p/H` and `z(4dun−1)=p+4du²`. This yields at most `(p/H)p^o(1)` different sums. Given any such sum, `x|(pz+1)/4` by (1), `y=z−x`, and `D|y`, giving at most `p^o(1)` choices of D. The static label implies `4D|p−1`. Finally `k>p/1.3` so `k>(p+k)/4+1` for large p, precluding even a sum of two positive factors with product dividing `(p+k)/4`. This proves the claimed obstruction. ∎

## 4. Pay the quadratic test separately at every remaining prime

**Proposition (same p and H, smaller `D≤exp(.001√log p)`, still even).** In §2 one may obtain `≫H/(p^.010 D⁴ log p)` pairs with **all** the properties there and also

    (k/ℓ)=(−p/ℓ)    for every prime ℓ|t.

This controls each quadratic sign rather than just their product, for the same actual k. It does not assert `k≡−p mod ℓ`.

Put `w=√log p`, `r=⌊.05w⌋`, `Q=exp(.10w)`. In `[Q,(1+1/(100r))Q]` take 2r distinct primes in pairs `a_i,b_i`, each prime 1 mod `4D` and each pair of opposite signs at p. The same GRH estimate applies since `Q/(rφ(4D))≫√Q log² p`. Write `A=∏ a_i b_i`, so `Q^(2r)≤A≤1.03 Q^(2r)≤1.03 p^.010`. Form k by multiplying K by one member of each pair, x by multiplying X by all the other members. Always `y=(AKX−1)/p`. In the K,X intervals of §2 replace `p^.003` by `Q^r` (in particular use `.82p/Q^r≤K≤.86p/Q^r`); keep the same progression rules with A instead of ab. All pairs still satisfy the same size and inherited label requirements, before testing signs.

The §2 sieve applies verbatim with `N≍H/(A D⁴)` and `g(m)=0` on `(m,AD)>1`; indeed `N≫H p^(−.011)` for large p, still enough for the level L, and the same large-square discard works. Take the resulting `≫H/(A D⁴ log p)` indices `(K,X)` with squarefree t, `Ω(t)≤4`, all its primes ≥z (here z denotes `H^.101`). These t are coprime to A by (1).

**A single sign matrix.** For each index take the columns `((a_i b_i/ℓ))_{ℓ|t}` as vectors of signs, using multiplication for addition. Switching the ith choice multiplies the vector of k by exactly that column. Lack of full row rank over the two-element field therefore requires a divisor `s>1` of t with

    (a_i b_i / s)=+1    for all i.                                  (2)

It cannot be `s=t`: for each prime a in A,

    (a/t)=(t/a)=(−pD/a)=χ(a)

by `pDt≡−1 mod A`, reciprocity, and `a≡1 mod 4D` (so `a≡1 mod 8`). Hence every column product is −1. A bad s must have `z≤s≤H/(Dz)`.

**Count the exceptional t, not all their factorizations at once.** Among units modulo A, condition (2) cuts out exactly a `2^(−r)` fraction, since the prime pairs are disjoint and each factor is 1 mod 4. For each such s the complementary factor `t/s≤H/(Ds)` is in one residue modulo A, so there are at most `2H/(DsA)` choices (`z>A`). By summing `1/s` over the indicated union of classes in blocks of length A starting above z (or by partial summation), its mass is `≪2^(−r) log H + A/z`. Consequently the number of bad t is

    ≪ H/(DA) · 2^(−r) log p.

This is not yet a bound for the indices. Their multiplicity at t is at most `τ((pDt+1)/A)`. For `n=(pDt+1)/A` we have `An≡1 mod pD`, a reduced progression, and `n≍pH/A` by the size cuts. By Shiu for the fixed function `τ²` on these dyadic intervals (`pD<(pH/A)^.6`),

    ∑ τ(n)² ≪ H/(AD) · log^C p

for an absolute C, summing over that progression in the indicated range (use `pD/φ(pD)≪log p` and Mertens). Cauchy thus bounds the bad indices by `≪H/(AD) · 2^(−r/2) log^(C+1) p`, negligible since `D³≤exp(.003w)` whereas `2^(r/2)≫exp(.017w)`.

Each remaining index has the requested choice by full rank; the product of those quadratic equalities gives `χ(xy)=−1` by §2. To avoid a multiplicity loss from switches, for each index retain **all** good choices: there are `2^(r−Ω(t))≥2^(r−4)`. A given `(x,y)` determines k by (1), and each of the `2^r` orientations determines K,X uniquely. This proves the claimed supply. ∎

**Pivot test (EVIDENCE, same replay as §3).** For `ℓ|t` take `j_ℓ=−p mod 4Dℓ` in `(0,4Dℓ)`. The smaller candidate `(p+j_ℓ)/4` has `Dℓ` built in as a divisor. Test **all** II exits there. Of the §3 partial rows at 9601, five have `t>1` squarefree with at most four primes and the separate quadratic signs, but none gives such an exit for **any** of its primes. At 3361 and 5569 there are no signed rows; at 29761 there are 15 signed, three with exits. No scale cut in these tests. Thus the least lift alone cannot be a threshold-free completion principle even after filtering the partial rows for signs. A concrete next test is to allow all positive lifts `j_ℓ+4Dℓ i<p` with `ℓ` a **proper** prime divisor of t, asking whether this extension can force an exit from some signed row or whether it merely samples isolated factors of `(p+j)/4`.

**Checkpoint.** The dependency across scales comes from the same bounded input: nearby divisors of `py+1` preserve all old labels in D while the small-residue classes of their complementary factors are forced as well. Unlike z102 §§18–21 the unsampled label is now supported on at most four actual rough primes, even with separate quadratic compatibility in §4. This is not a small modulus or a small numerical error: the t product still has size `≍H/D`. No estimate here forces its full individual labels, and balanced (B) alone cannot cover even the small controls. The `2^r` switches give a vector space for signs only, **not** unrestricted powers for other characters. To continue, test whether the same inverse-edge construction can force exits at smaller levels extracted from t or across many different inherited D, allowing unbalanced exits rather than asserting repayment of every partial packet. The decisive step is to remove a rough place without copying any factors or paying again in an equally large new modulus.

## 5. All higher lifts and all new factorizations at the same y

Take an actual prime ℓ properly dividing t. Put `E=Dℓ`. For `j=−p mod 4E`, testing **every** positive lift for II is exactly asking for a successful p-free II slot `X` divisible by E: `j=4X−p`, `uv|X`, `j|u+v`. No need to search beyond p since `j≤X+1=(p+j)/4+1`. The denominators are `X, pX(u+v)/(ju), pX(u+v)/(jv)`. In contrast, to carry ℓ in the determinant test **retaining y** one must find

    k′|py+1,          k′≡−p mod 4E,         x′=(py+1)/k′.             (3)

The full label is now met at ℓ, with the other primes of t still to test. These are different searches. No restriction `k′<p` is inherent in (3); that restriction selects `x′>y` for y>1 (except the impossible `k′=p`).

**Controls (EVIDENCE, same replay as §3).** Use §3 partial rows at D with the separate signs, squarefree t and `2≤Ω(t)≤4`, without a lower bound for its prime factors. Count distinct lifts j from these primes. For every `(row,ℓ)` unpaid at ℓ, count all (3), and also the moves retaining `k′<p`, every separate sign and every already-paid prime of t. These numbers count choices, not distinct outputs.

|p|D|rows|primes|lifts|II-hit lifts|unpaid|all (3)|retained moves|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|29761|2|8|15|2151|5|12|2|2|
|29761|4|1|2|70|0|2|0|0|
|66529|6|1|2|556|0|2|0|0|
|83449|2|22|33|7399|5|39|16|7|
|102001|2|21|32|8817|9|35|4|0|

At `29761,D=4` the row is `(24667,23684,28575)` with t=`31·191`; even **without** restrictions on k′ there is no (3) at either prime. At `66529,D=6` the row `(35609,33270,62159)` has `t=5·1109`. Thus higher lifts plus an unlimited same-y move cannot be a threshold-free implication from this restricted signed supply. Neither prime fails ES. Switching the inherited D matters.

## 6. Loading the higher-lift search from balanced rows

**Lemma (relative to §4 inputs).** For fixed sufficiently large hard p and each even `2≤D≤exp(.001√log p)`, take `H₀=p^.95`, `R=p^.096`. All but `o(R/log p)` primes in `[R,2R]` actually occur as **unpaid** proper factors of t in balanced §4 rows at scale H₀, with the following change: allow `Ω(t)≤9` instead of 4. In particular these are separately sign-compatible primes of actual remainders, not chosen from an independent supply. This lemma makes no assertion about their occurrence in the four-factor subset.

Use the §4 indices, `z=H₀^.101=p^.09595`, and instead of Richert weights sieve the indices with `ℓ|t` for each `R≤ℓ≤2R` prime. Increase the level L to `H₀^.307=p^.29165`. The §2 sum of errors is still `≤p^(.937475+o(1))=o(N/log^C p)` for every fixed C since `N≫p^(.94−o(1))`. All ℓ are coprime to AD. The lower sieve at level `L/ℓ` has parameter `≥(.29165−.096−o(1))/.09595>2.03`. Its main lower bound is `≫N/(R log p)` per prime. In the total errors each squarefree modulus is used only once, since the accompanying primes are <z. Remove repeated large factors and deficient sign matrices as in §§2,4, paying at most ten times for each index since `t≤H₀`. Both discards cost `o(N/log^C p)` for every fixed C. Thus outside `o(R/log p)` primes, at least one such index remains; all its t factors are ≥z, hence `Ω(t)≤9` and ℓ is proper since `t≍H₀/D`. In fact there are `≫N/(R log p)` such indices per surviving prime after shrinking the constant.

For one such index at least `2^(r−9)` switches achieve all prescribed signs. At most one orientation can pay ℓ: two different products choosing one member of each distinct prime pair are distinct positive integers smaller than ℓ, and K is a unit at ℓ. Thus we can take the row **missing the full class at ℓ**. ∎

In particular, if every higher II lift at the displayed proper primes fails, **every** successful II slot divisible by D avoids all but an exceptional subset of primes in that band as factors. This is a joint restriction at a single input, not a proof that such a slot exists.

## 7. Two exact removals on a new common row

**Theorem.** Take any two distinct primes `ℓ₁,ℓ₂` supplied in §6; the balanced rows need not be the same. Put

    L=ℓ₁ℓ₂,    E=DL,    H=p^.9999.

For **every** positive lift `K≡−p mod 4E`, `4E≤K≤8E p^.015`, one can build at least `p^.408` different rows `y=Eu` in `[H,1.01H]`, u prime. There is a three-step choice of divisors `k_i|py+1`, `i=0,1,2`, ending at `k₂=K`. For `x_i=(py+1)/k_i` all satisfy

    x_i>p,    k_i≡−p mod 4D,    χ(x_i y)=−1,
    (k_i/r)=(−p/r)   for every r in {ℓ₁,ℓ₂,u}.

Among these three primes the exact label `k_i≡−p mod r` holds **precisely** at the first i primes in the displayed order. Thus on the **new** y we can pay two places without changing the product, changing the sign requirement or introducing a new unpaid prime at either step. This does **not** operate on an arbitrary initial y: it transfers the two actual primes and the inherited D, not the other factors of the balanced rows. It is now essential to allow unbalanced pairs. They remain valid determinant-one candidates: the identity of §1 does not require `x<p` to give the three positive integral denominators.

**Proof.** The estimates here use only that the two primes are distinct in `[R,2R]`; §6 separately ensures they can be taken from actual unpaid rows. Put `c=1+4D`, `b=1+4Dℓ₁ m` with `m∈{1,2,3}` chosen so that `b mod ℓ₂` is neither 0 nor ±1. The three values are distinct and none is 1. Define

    k₀=c²K,      k₁=b²K,      k₂=K,      Q=c² b² K.

Then `gcd(Q,4E)=1`, `p^.384 ≪ Q ≤ p^(.399+o(1))`. All three labels divide Q, have the same square class modulo p, and pay the indicated ℓ's (`1<c²<ℓ₁,ℓ₂`). Request

    u≡−1/(pE) mod Q,       u≡1/L mod 4D,       χ(u)=−χ(KE).

In `[H/E,1.01H/E]` the log-weighted prime count has main term `.01 H/(2E φ(4DQ)) ≥ p^(.4089−o(1))`, error `≪p^(.40395+o(1))`, by the same Dirichlet GRH argument as §2. Here `E=p^(.192+o(1))`; Q needs no primality or squarefreeness. Drop the O(1) primes u dividing one of the `p+k_i`, leaving at least the claimed supply. Now `Q|py+1`, and `x_i>p` since `y>Q`. We have `t=Lu≡1 mod 4D`, `χ(x_i)=χ(k_i)=χ(K)` so the opposite signs hold. Each ℓ already has the correct quadratic test because the multipliers are squares. The product identity in §2 then enforces the remaining test at u. ∎

Thus if no II exit occurs at **any** of the §6 higher lifts, all II exits at slots divisible by `Dℓ₁` or `Dℓ₂`, including those at `k₁,k₂`, are excluded. This does not by itself exclude an exit at `k₀` or a higher lift of u. The next comparison treats even that option.

## 8. The last class: a smaller exact test and a loss at fixed p

**Elementary bound at one input.** For any `1≤Q<p` coprime to p, the number of different `H≤y≤1.01H` with `Q|py+1` admitting **any** positive `x` and d with `4dxy=p(x+y)+1` is at most

    p^o(1) · (1+p/H+√(p/Q)).                                        (4)

Here H is as above. If `x≥y` then `d≪p/H`, and for each d the equation `(4dx−p)(4dy−p)=p²+4d` leaves `p^o(1)` options. If `x<y`, multiply the original equation by p and use `py≡−1 mod Q` to obtain

    Q|x(p²+4d).

On `T≤x<2T` separate `m=gcd(Q,x)`. There are `O(T/m)` choices of x, each leaving only `p^o(1)` divisors `y|px+1`. Alternatively `d≪p/T` and `Q/m | p²+4d`, so `O(1+pm/(TQ))` choices for d (at most four classes), each again with `p^o(1)` factorizations. Take the smaller estimate, using `min(a,1+b)≤1+√(ab)`. Summing the `p^o(1)` dyads and divisors proves (4). This counts the entire same-y search, not just the three special moves.

**The last prime rarely supports even one slot.** For the Q of §7, (4) is `≤p^(.308+o(1))`. Separately, for *any* prime `u≥H/E`, consider **all** slots `p/4<X<p/2` divisible by u, not necessarily even or divisible by D. Put `j=4X−p`. By `notes/z102/RECORD.md` §5 an exit at X requires `s|X²` with

    j | 4s + p^b,      b=2 (I),  b=1 (II).

In fact the test is exact since `4X≡p mod j`; for II it comes from splitting `j/X` into two unit fractions, for I from splitting `j/(pX)` with one p-free denominator. Write `X=uv`, so `v≤p^(.1921+o(1))<u`, `s=s₀ u^a`, `s₀|v²`, `0≤a≤2`. Since `4vu≡p mod j`, necessarily

    j | 4s₀ p^a + p^b (4v)^a.

For fixed v, enumerate `p^o(1)` choices of `a,b,s₀` and divisors of this **positive** integer; j determines u. Thus across the entire range there are at most `p^(.1921+o(1))` successful such primes u for either type combined, without invoking an average over p.

With no II exits at the old primes, at least `p^.408−p^(.308+o(1))` rows per K carry both exact transfers yet admit **neither** a higher II lift at any of their three primes **nor** any (B) at that y. Even a Type I exit at a slot divisible by u in this range is excluded on the retained rows: subtract the additional `p^(.1921+o(1))` exceptional primes u for either slot test, absorbed by `p^(.308+o(1))` above. This is an implication under the stated old-prime misses, not an assertion that those misses hold at any given large p. It does not exclude all charges >1, another y, or an exit at unrelated slots.

**Residual test.** At the terminal K allow u to vary, without requiring primality or the three-move construction. Put `C=(p+K)/(4E)`. There is a (B) hit with `y=Eu`, `kx=py+1` at `k=K` iff

    d | C,            4d≡−p² mod K,            u=C/d.                (5)

Indeed `K|pEu+1` and `du=C` give the congruence after multiplying by `4d`; conversely `gcd(K,C)=1` by reduction, so the same multiplication is reversible. For the height in §7 impose `H≤EC/d≤1.01H`. The modulus has decreased from the size of u to K, but now `d≪p^.0001` and `K≫p^.192`. At most one positive representative fits. Even across the `≫p^.015` K lifts in §7 for a fixed E, at most `p^(.0001+o(1))` can work at this height: each d has only `p^o(1)` divisors K of `p²+4d`. This is a stronger obstruction to automatic activation than merely counting prime u in one lift.

**Release the charge too.** For a lift `0<K<p`, write `X=(p+K)/4=EC`. Allow `Kx−py=n` with `n|d` in place of charge one, `y=Eu`, `du=C`. Then (5) becomes `d|C`, `n|d`, `4dn≡−p² mod K` by the same multiplication. This gives `(dx,dy,pdxy/n)`. Without a y bound it is exactly `s|C²`, `K|p²+4s`: take `s=dn` or conversely `d=gcd(C,s)`, `n=s/d`. At the §7 height the exceptional K count above remains `p^(.0001+o(1))`, since d has only `p^o(1)` choices of n. Dropping even the requirement `E|y` gives the full Type I test at X, replacing `C²` by `X²` (equivalently apply this argument at `E=1`).

**Additional finite attack (EVIDENCE, §3 replay).** In the two no-move examples of §5, take `E=Dℓ` for either proper prime separately, allow *every* lift `0<K<p`, and release height, primality, charge and even the strip `s|C²`. At 29761 there are **no Type I hits either**. At 66529 the only pairs `(K,s)` are `(191,44480),(6551,812)` at ℓ=5, neither satisfying `s|C²`. This is not an exclusion of other slots, for instance K above p.

**Checkpoint.** Any (5) hit solves ES by §1. The real cost of removing two places was a new common row whose last prime is extremely large. It is possible to pay those places even when their full II lift tests are assumed empty; the assumption has not supplied the final divisibility. A falsifiable next test would need to **change the last prime** while preserving actual factors, not just reverse the order of the two removals (which leaves (5) unchanged). For instance, for a given terminal K replace u by a divisor of C, also allowing a charge as above, and test the union of such transitions over **different** D: at a single D even the complete split fails in the 29761 example. A proof must find a d for some such K or a different exit, not just count many K with a valid quadratic shadow. The comparison (4) prevents inferring it for every common row even without the final-prime condition. F1–4 and B1–6 as in §1: the supply uses prime-specific sign variation, the tests use the actual factor 4, and the negative conclusion concerns transfers at the same y, not a uniform assertion about other numerators, the two López branches, or composites.
